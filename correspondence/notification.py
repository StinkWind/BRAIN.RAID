"""Optional, operator-invoked notification transport. No worker-controlled routing."""
import argparse
from email.message import EmailMessage
from email.headerregistry import Address
import getpass
import json
import os
from pathlib import Path
import re
import smtplib
import ssl
import stat
import subprocess
import sys
import tempfile
import warnings

OUTCOMES = {
    "ACCEPT": "Assessment complete: accepted for operator review.",
    "REVISE": "Assessment complete: revision required.",
    "BLOCKED": "Assignment blocked: operator attention required.",
}
CHANNELS = ("email", "desktop")

def message_for(job, attempt, outcome):
    if not isinstance(job, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9-]{0,63}", job):
        raise ValueError("invalid opaque assignment ID")
    if type(attempt) is not int or not 1 <= attempt <= 999999:
        raise ValueError("invalid attempt")
    if outcome not in OUTCOMES:
        raise ValueError("invalid supervisor outcome")
    return "Agent supervision", f"Assignment {job}, attempt {attempt}. {OUTCOMES[outcome]} Check your local record."

def address(value):
    # Single mailbox, no display names, lists or control characters.
    if not isinstance(value, str) or not value.isascii() or not re.fullmatch(r"[^\s<>,;:@]+@[^\s<>,;:@]+", value):
        raise ValueError("expected one ASCII mailbox")
    parsed = Address(addr_spec=value)
    if parsed.addr_spec != value or not parsed.username or not parsed.domain:
        raise ValueError("invalid mailbox")
    return value

def smtp_transport(host, port, mode, username, password, sender, recipient):
    if not isinstance(host, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9.-]{0,252}", host):
        raise ValueError("invalid SMTP hostname")
    if type(port) is not int or not 1 <= port <= 65535 or mode not in ("ssl", "starttls"):
        raise ValueError("invalid TLS configuration")
    sender, recipient = address(sender), address(recipient)
    if not username or not password:
        raise ValueError("SMTP credentials required")
    def send(subject, body):
        msg = EmailMessage()
        msg["From"], msg["To"], msg["Subject"] = sender, recipient, subject
        msg.set_content(body)
        context = ssl.create_default_context()
        if mode == "ssl":
            client = smtplib.SMTP_SSL(host, port, timeout=15, context=context)
        else:
            client = smtplib.SMTP(host, port, timeout=15)
        with client as connection:
            if mode == "starttls":
                connection.ehlo()
                connection.starttls(context=context)
                connection.ehlo()
            connection.login(username, password)
            refused = connection.send_message(msg, from_addr=sender, to_addrs=[recipient])
            if refused:
                raise RuntimeError("recipient refused")
    return send

def desktop_transport(subject, body):
    subprocess.run(["notify-send", "--", subject, body], check=True, timeout=10, capture_output=True)

def publish(path, record):
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as f:
        temp = Path(f.name)
        try:
            f.write(json.dumps(record, sort_keys=True).encode())
            f.flush()
            os.fsync(f.fileno())
            os.replace(temp, path)
        finally:
            temp.unlink(missing_ok=True)

def notify(state_dir, job, attempt, outcome, channel, transport):
    """One local claim per assignment/attempt/outcome/channel. Never auto-retry."""
    subject, body = message_for(job, attempt, outcome)
    if channel not in CHANNELS:
        raise ValueError("invalid transport")
    root = Path(state_dir)
    info = root.lstat()
    if not stat.S_ISDIR(info.st_mode) or info.st_uid != os.getuid() or info.st_mode & 0o077:
        raise ValueError("use a private operator-owned directory (mode 0700)")
    path = root / f"{job}-{attempt}-{outcome}-{channel}.json"
    record = dict(job=job, attempt=attempt, outcome=outcome, channel=channel, state="CLAIMED")
    # Claim before external effect. An interrupted claim is deliberately not retried.
    with tempfile.NamedTemporaryFile(dir=root, delete=False) as f:
        temp = Path(f.name)
        try:
            f.write(json.dumps(record, sort_keys=True).encode())
            f.flush()
            os.fsync(f.fileno())
            try:
                os.link(temp, path)
            except FileExistsError:
                return "ALREADY_CLAIMED"
        finally:
            temp.unlink(missing_ok=True)
    try:
        transport(subject, body)
    except Exception as exc:
        record.update(state="UNKNOWN", error_type=type(exc).__name__)
    else:
        record["state"] = "SUBMITTED"
    try:
        publish(path, record)
    except OSError:
        return "UNKNOWN"  # Original claim survives; never resend automatically.
    return record["state"]

def main():
    p = argparse.ArgumentParser(description="Operator-controlled notification; dry-run by default.")
    p.add_argument("--job", required=True)
    p.add_argument("--attempt", type=int, required=True)
    p.add_argument("--outcome", choices=OUTCOMES, required=True)
    p.add_argument("--channel", choices=CHANNELS, required=True)
    p.add_argument("--state-dir", type=Path, required=True)
    p.add_argument("--send", action="store_true")
    a = p.parse_args()
    subject, body = message_for(a.job, a.attempt, a.outcome)
    if not a.send:
        print(subject + ": " + body)
        return 0
    if not sys.stdin.isatty() or not sys.stderr.isatty():
        p.error("sending requires an interactive operator terminal")
    if a.channel == "desktop":
        transport = desktop_transport
    else:
        host = input("SMTP hostname: ").strip()
        mode = input("TLS mode (ssl/starttls): ").strip()
        port = int(input("SMTP port: ").strip())
        username = input("SMTP username: ").strip()
        sender = input("Sender mailbox: ").strip()
        recipient = input("Authorised recipient mailbox: ").strip()
        if input("Confirm this recipient for this notification (yes/no): ") != "yes":
            return 1
        with warnings.catch_warnings():
            warnings.simplefilter("error", getpass.GetPassWarning)
            password = getpass.getpass("SMTP application password: ")
        transport = smtp_transport(host, port, mode, username, password, sender, recipient)
    result = notify(a.state_dir, a.job, a.attempt, a.outcome, a.channel, transport)
    print(result)
    return 0 if result == "SUBMITTED" else 1

if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, getpass.GetPassWarning) as exc:
        print("Notification unavailable: " + type(exc).__name__, file=sys.stderr)
        sys.exit(1)
