# Assessed-result notification hook (experimental)

The authorised supervisor calls assessed_notify only after actual independent examination or a material blocker. A worker handover never invokes it. The supervisor copies the validated receipt into a protected operator-managed sender directory as receipt-JOB-ATTEMPT.json (0600), then records its verdict. Example, dry-run:

```sh
python3 -B assessed_notify.py --state-dir /path/to/private-state --job EXAMPLE-1 --attempt 1 --record ACCEPT
```

A subsequent `--send` invocation uses the preauthorised policy in sender.json. An authorised, isolated supervisor can combine `--record` and `--send` in one invocation after examination. The same verdict is idempotent; conflicting verdicts or changed receipts require reconciliation. For a material blocker, record BLOCKED without requiring a successful worker receipt. A receipt is evidence of collected output, not the independent assessment itself.

## Experimental unattended setup — not release-enabled

Do not enable unattended sending for the initial release. The configuration flag is an operator attestation, not evidence of isolation. A later deployment requires independent isolation and live integrated delivery tests plus a bounded notification policy. Provision a dedicated non-root sender identity or equivalent separately verified deployment (this implementation checks distinct numeric worker UIDs). The trusted supervisor/sender must own the code, configuration, receipts and notification ledger; workers must be unable to modify them, access credentials or invoke the privileged sender. Do not run from a worker-writable checkout. Verify OS permissions, parent paths, actual worker identities and provider restrictions with harmless negative tests before setting isolation_verified. Directory mode 0700 and distinct UID checks alone do not prove isolation. No system account, service or credential is installed automatically. Native notifications and manual retrieval remain available.

Operator-owned sender.json (0600; illustrative placeholders only):
```json
{
  "enabled": false,
  "isolation_verified": false,
  "worker_uids": [],
  "channels": ["email"],
  "smtp": {
    "host": "SMTP_HOST",
    "port": 465,
    "mode": "ssl",
    "username": "SMTP_USERNAME",
    "sender": "SENDER_MAILBOX",
    "recipient": "APPROVED_MAILBOX"
  }
}
```
Use the provider-supported TLS mode and restricted application credential. Provision smtp-password (0600, operator-owned, outside Git, no symlink) securely under the sender directory, never through an agent prompt. Select desktop only if the sender has an authorised desktop session. Do not enable a route that has not been tested in that environment. Fixed recipient and templates, no arbitrary attachments, no automatic retry after uncertain submission. Use a bounded authorised assignment set; global rate limiting and real isolation are outstanding deployment gates. The CLI does not schedule itself or wake an unavailable primary assistant. The reviewer invokes the hook; automatic review invocation from a local completion event is not yet proven. This does not change any live automation.

All shipped transport tests use mocked SMTP and desktop transports. A C05 closure check exercised the same assessed-notification path against a disposable loopback TLS SMTP server; that is local transport evidence, not provider delivery. The prior live SMTP receipt is separate evidence. Unattended deployment and actual integrated provider delivery remain unverified. No real configuration or password is included.
