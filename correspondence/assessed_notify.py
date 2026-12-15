"""Supervisor-side completion hook; unattended transport is experimental, opt-in, and requires independently verified isolation."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import stat
import re
import sys
import tempfile

from notification import CHANNELS, message_for, notify, smtp_transport, desktop_transport

def private_root(path):
    root = Path(path)
    info = root.lstat()
    if not stat.S_ISDIR(info.st_mode) or info.st_uid != os.getuid() or info.st_mode & 0o077:
        raise ValueError("private sender directory required")
    return root

def read_private(root, name, limit=65536):
    fd = os.open(root / name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    with os.fdopen(fd, "rb") as stream:
        info = os.fstat(stream.fileno())
        if not stat.S_ISREG(info.st_mode) or info.st_uid != os.getuid() or info.st_mode & 0o077 or info.st_nlink != 1:
            raise ValueError("private regular file required")
        data = stream.read(limit + 1)
        if len(data) > limit:
            raise ValueError("private record too large")
        return data

def assignment_names(job, attempt):
    message_for(job, attempt, "BLOCKED")
    return f"assessment-{job}-{attempt}.json", f"receipt-{job}-{attempt}.json"

def record_assessment(root, job, attempt, outcome):
    """Called only by an authorised reviewer AFTER actual examination."""
    root = private_root(root)
    message_for(job, attempt, outcome)
    name, receipt_name = assignment_names(job, attempt)
    digest = None
    if outcome != "BLOCKED":
        raw = read_private(root, receipt_name)
        packet = json.loads(raw)
        if not isinstance(packet, dict) or set(packet) != {"id", "attempt", "handover_sha256", "artifacts", "assessment", "delivery"} or packet["id"] != job or type(packet["attempt"]) is not int or packet["attempt"] != attempt or packet["assessment"] != "pending" or packet["delivery"] != "pending":
            raise ValueError("matching validated receipt required")
        artifacts = packet["artifacts"]
        def digest_ok(value):
            return isinstance(value, str) and re.fullmatch(r"[0-9a-f]{64}", value) is not None
        if not digest_ok(packet["handover_sha256"]) or not isinstance(artifacts, dict) or not artifacts or any(name in ("", ".", "..", "handover.json") or Path(name).name != name or "\x00" in name or not digest_ok(value) for name, value in artifacts.items()):
            raise ValueError("invalid receipt evidence")
        digest = hashlib.sha256(raw).hexdigest()
    record = dict(version=1, id=job, attempt=attempt, outcome=outcome, receipt_sha256=digest)
    data = json.dumps(record, sort_keys=True).encode()
    with tempfile.NamedTemporaryFile(dir=root, delete=False) as f:
        temp = Path(f.name)
        try:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
            try:
                os.link(temp, root / name)
            except FileExistsError:
                if read_private(root, name) != data:
                    raise ValueError("conflicting assessment; operator reconciliation required")
        finally:
            temp.unlink(missing_ok=True)
    return record

def dispatch(root, job, attempt, *, send=False):
    """Use only a supervisor-owned assessed result, never a worker handover."""
    root = private_root(root)
    name, receipt_name = assignment_names(job, attempt)
    assessment = json.loads(read_private(root, name))
    if not isinstance(assessment, dict) or set(assessment) != {"version", "id", "attempt", "outcome", "receipt_sha256"} or type(assessment["version"]) is not int or assessment["version"] != 1 or assessment["id"] != job or type(assessment["attempt"]) is not int or assessment["attempt"] != attempt:
        raise ValueError("invalid assessment identity")
    outcome = assessment["outcome"]
    message_for(job, attempt, outcome)
    if outcome == "BLOCKED":
        if assessment["receipt_sha256"] is not None:
            raise ValueError("invalid blocker record")
    elif hashlib.sha256(read_private(root, receipt_name)).hexdigest() != assessment["receipt_sha256"]:
        raise ValueError("receipt changed after assessment")
    if not send:
        return {"state": "DRY_RUN", "outcome": outcome}
    config = json.loads(read_private(root, "sender.json"))
    if not isinstance(config, dict) or config.get("enabled") is not True or config.get("isolation_verified") is not True:
        raise ValueError("unattended sender not authorised")
    workers = config.get("worker_uids")
    if not isinstance(workers, list) or not workers or any(type(uid) is not int or uid <= 0 or uid == os.getuid() for uid in workers) or os.getuid() == 0:
        raise ValueError("separate non-root sender and worker identities required")
    channels = config.get("channels")
    if not isinstance(channels, list) or not channels or any(c not in CHANNELS for c in channels) or len(set(channels)) != len(channels):
        raise ValueError("invalid channel policy")
    # Validate all selected transports before making any external request.
    transports = {}
    if "email" in channels:
        mail = config.get("smtp")
        keys = {"host", "port", "mode", "username", "sender", "recipient"}
        if not isinstance(mail, dict) or set(mail) != keys:
            raise ValueError("invalid SMTP policy")
        password = read_private(root, "smtp-password", 4096).decode().rstrip("\r\n")
        transports["email"] = smtp_transport(**mail, password=password)
    if "desktop" in channels:
        transports["desktop"] = desktop_transport
    return {channel: notify(root, job, attempt, outcome, channel, transports[channel]) for channel in channels}

def main():
    parser = argparse.ArgumentParser(description="Dispatch a supervisor-owned assessment; dry run unless explicitly enabled.")
    parser.add_argument("--state-dir", type=Path, required=True)
    parser.add_argument("--job", required=True)
    parser.add_argument("--attempt", type=int, required=True)
    parser.add_argument("--record", choices=("ACCEPT", "REVISE", "BLOCKED"), help="Record a verdict already reached by the authorised reviewer.")
    parser.add_argument("--send", action="store_true")
    args = parser.parse_args()
    if args.record:
        record_assessment(args.state_dir, args.job, args.attempt, args.record)
    result = dispatch(args.state_dir, args.job, args.attempt, send=args.send)
    print(json.dumps(result, sort_keys=True))
    return 1 if any(v in ("UNKNOWN", "ALREADY_CLAIMED") for v in result.values()) else 0

if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, TypeError, KeyError) as exc:
        print("Assessment notification unavailable: " + type(exc).__name__, file=sys.stderr)
        sys.exit(1)
