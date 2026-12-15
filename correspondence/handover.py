"""P01: local, single-supervisor handover receipt. Not a security sandbox."""
import hashlib
import json
import os
import stat
import re
from pathlib import Path
import tempfile

LIMIT = 1024 * 1024

def read_local(root, name):
    # P01 deliberately allows only named, top-level regular files.
    if not isinstance(name, str) or name in ("", ".", "..") or Path(name).name != name:
        raise ValueError("unsafe path")
    dir_fd = os.open(root, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        fd = os.open(name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=dir_fd)
        with os.fdopen(fd, "rb") as f:
            info = os.fstat(f.fileno())
            if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
                raise ValueError("unsafe deliverable")
            data = f.read(LIMIT + 1)
    finally:
        os.close(dir_fd)
    if len(data) > LIMIT:
        raise ValueError("file exceeds prototype limit")
    return data

def receive(root, receipt_dir, job, attempt, expected, exit_code):
    """Called after the launcher's own process exits, or on explicit recovery.
    A valid receipt means ready for examination, NOT an assessed result.
    """
    if type(exit_code) is not int or exit_code != 0:
        return "BLOCKED", "worker exit not successful or unknown"
    if not isinstance(job, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9-]{0,63}", job) or type(attempt) is not int or not 1 <= attempt <= 999999:
        return "BLOCKED", "invalid supervisor identity"
    if not isinstance(expected, (tuple, list)) or not expected or any(not isinstance(name, str) or name in ("", ".", "..", "handover.json") or Path(name).name != name or "\x00" in name for name in expected) or len(set(expected)) != len(expected):
        return "BLOCKED", "invalid expected deliverables"
    try:
        root, receipt_dir = Path(root), Path(receipt_dir)
        worker = root.resolve(strict=True)
        target = receipt_dir.resolve()
        if target == worker or worker in target.parents or target in worker.parents:
            raise ValueError("receipt directory must be separate from worker root")
        receipt_dir.mkdir(mode=0o700, exist_ok=True)
        info = receipt_dir.lstat()
        if not stat.S_ISDIR(info.st_mode) or info.st_uid != os.getuid() or info.st_mode & 0o077:
            raise ValueError("private supervisor receipt directory required")
        raw = read_local(root, "handover.json")
        packet = json.loads(raw)
        if not isinstance(packet, dict) or type(packet.get("version")) is not int or packet["version"] != 1:
            raise ValueError("unsupported handover")
        if packet.get("id") != job or type(packet.get("attempt")) is not int or packet["attempt"] != attempt:
            raise ValueError("wrong assignment or attempt")
        if packet.get("status") != "complete" or packet.get("deliverables") != list(expected):
            raise ValueError("incomplete or unexpected deliverables")
        artifacts = {}
        for name in expected:
            data = read_local(root, name)
            if not data.strip():
                raise ValueError("empty deliverable")
            artifacts[name] = hashlib.sha256(data).hexdigest()
        evidence = {"id": job, "attempt": attempt, "handover_sha256": hashlib.sha256(raw).hexdigest(), "artifacts": artifacts, "assessment": "pending", "delivery": "pending"}
        receipt = receipt_dir / f"{job}-{attempt}.json"
        # Publish a complete receipt without replacing a previous receipt.
        with tempfile.NamedTemporaryFile(dir=receipt_dir, delete=False) as f:
            temp = Path(f.name)
            try:
                f.write(json.dumps(evidence, sort_keys=True).encode())
                f.flush()
                os.fsync(f.fileno())
                try:
                    os.link(temp, receipt)
                except FileExistsError:
                    prior = json.loads(read_local(receipt_dir, receipt.name))
                    if prior == evidence:
                        return "DUPLICATE", str(receipt)
                    return "BLOCKED", "conflicting evidence; retain prior receipt"
            finally:
                temp.unlink(missing_ok=True)
        return "READY_FOR_EXAMINATION", str(receipt)
    except (OSError, ValueError, TypeError) as exc:
        return "BLOCKED", str(exc)
