# Optional notifications — experimental edition

Reuse existing harness notifications when adequate. Manual retrieval needs no integration. On supported Linux desktops use the existing notify-send command; optional email uses Python SMTP with certificate-verified TLS (implicit TLS or required STARTTLS). Both may be selected independently. This module is invoked by the operator after an independently assessed outcome or a material blocker; a worker handover does not trigger an ACCEPT message. It is not a background sender.

## Guided setup (assistant-led, optional)

First ask what the operator already uses and whether they want email at all. Offer existing native notifications, local desktop alerts, optional email, a combination, or manual retrieval. Explain only the next relevant step. For email, identify the provider with the operator; check its official SMTP hostname, TLS mode, port and supported application-credential procedure. If unavailable, state that settings are unverified rather than guessing. Help the operator create an appropriate restricted application credential where supported. Never ask them to paste credentials into chat, logs or a worker prompt. Guide local state-directory creation and the dry run below. Confirm the exact recipient and request explicit permission for one minimal test before any live send. Ask whether it actually arrived; distinguish transport submission from inbox receipt. If it fails, diagnose without exposing secrets or repeatedly resending. Record the route and verification status, not secrets. Declining or skipping email does not block manual supervision. Unattended email remains experimental and disabled for the initial release.

## Local setup and validation

Create an operator-owned private notification state directory outside the repository and worker workspace, with permissions 0700. Use a non-identifying opaque job ID. The following dry-run only prints a fixed template:

```sh
python3 -B notification.py --state-dir /path/to/private-state --job EXAMPLE-1 --attempt 1 --outcome ACCEPT --channel email
```

For an explicitly authorised send, add `--send` in an interactive operator terminal. Email prompts for the user's SMTP hostname, TLS mode, port, username, sender, single recipient, explicit recipient confirmation and application password. Password entry is non-echoing; no password is stored, supplied as an argument or written to the notification record. Prefer provider-supported application credentials. Do not enter credentials into an agent chat, commit a configuration file, or expose the sender to worker processes. For desktop use `--channel desktop`. No inbox access, arbitrary message body, attachments, research, private paths, auto-email or account setup. Existing harness-native notification remains an operator-selected route, not a new integration.

Only fixed templates for ACCEPT, REVISE and BLOCKED are sent. Claims are exclusive per ID, attempt, outcome and channel. SUBMITTED means transport returned successfully, not human receipt. UNKNOWN or an interrupted claim requires operator reconciliation; no automatic retry, including after ambiguous submission. ALREADY_CLAIMED is not a delivery guarantee. The local notification ledger deliberately omits recipient, sender, host and credentials. Do not delete a claim to force a resend.

## Evidence and limits

Unit tests use mocked SMTP and desktop transports; they do not contact any external provider or send a real notification. Prior successful SMTP delivery is separate evidence. The interactive sender does not persist credentials. The separate experimental assessed-result hook supports operator-provisioned credentials only under a verified boundary; unattended use is excluded from the initial release. Interactive invocation reduces exposure but cannot isolate processes sharing the same OS identity; before unattended sending, prove a restricted operator-managed sender with a separate authority boundary, fixed recipient policy, protected state and bounded notification volume. Local directory modes and claims are not a sandbox or a power-loss guarantee. No claim of exact-origin assistant activation. No SMTP account, provider, recipient or host is bundled. Independent static review was completed; live integrated provider testing remains pending.
