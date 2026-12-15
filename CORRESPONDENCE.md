# CORRESPONDENCE — optional campaign supervision

*STINKWIND UNIVERSITY PRESS · Department of Applied Intelligence · Experimental Edition · v0.3.0*

*Lecturer’s marginal note: An unattended examination is not necessarily a failed examination.*

CORRESPONDENCE is BRAIN.RAID’s optional supervisory protocol, also designed for standalone adoption. It makes progress, recovery, handovers and verification less dependent on the operator's constant attention. It is part of the methodology, not an installed service or a seventh stage. No automation is assumed. The six stages, approval gates and authority boundaries in [AGENTS.md](AGENTS.md) and [METHODOLOGY.md](METHODOLOGY.md) still apply.

**Standalone adoption:** use [the independent entry point](correspondence/AGENTS.md) with your existing workflow. Agree equivalent assignment, scope, permissions, evidence, review and handover checkpoints without initiating a BRAIN.RAID campaign. The protocol is independent of the parent methodology by design; the supported standalone fixture subset passed, while full live behavioural validation remains pending.

## 1. Authority and activation

The operator chooses whether and when to use CORRESPONDENCE, and may stop it at any time. Agree the smallest useful supervision arrangement at ASSESS, or at an approved checkpoint in an existing campaign. Establish the assignment, intended worker/session identity, authorised tools and routine decisions, exclusions, resource/retry ceiling, expected deliverables, evidence of completion, available monitoring frequency and escalation conditions. Record the agreement in the existing checkpoint, not a new mandatory form.

| Mode | What the supervisor may do |
| --- | --- |
| Manual (default) | No ongoing supervisor is required; the operator directs each handover. |
| Assisted | Observe and review, flag problems, propose corrections; the operator decides whether to intervene. |
| Delegated supervision | Observe, make routine in-scope corrections, answer bounded procedural questions and coordinate authorised handovers without repeated approval. Escalate decisions outside the agreement. |

Discover and verify the actual environment's read, status, scheduling, notification, handover and recovery capabilities. Prefer native status/event mechanisms and supported scheduling, then proportionate manual checks. Explain the real cadence and limitations. No new agent, paid service, persistent infrastructure or broader permissions merely because CORRESPONDENCE was requested. A single chat can use the protocol at operator-requested checkpoints without claiming background monitoring. Enable unattended supervision only after its mechanism and scope are authorised and confirmed.

**Authority is not truth.** The operator governs actions, resources, access and consequential decisions, not which factual conclusions must be reached. A worker may challenge a brief, the supervisor may challenge the worker, and both may challenge the operator's assumptions with evidence. Preserve meaningful disagreement; do not compel agreement or suppress contradictory findings. Agents do not gain independent permissions by questioning authority. The supervisor supports independent inquiry, not intellectual obedience.

## 2. Observe before intervening

Start with the least intrusive available evidence of activity: a supported task/session status, process observation or durable checkpoint. Use the assigned identity; do not inspect unrelated work. If the worker is demonstrably progressing, leave it alone. Do not continuously poll, duplicate work, inject messages or consume additional inference solely to prove that a healthy worker is busy.

A running process is not proof of progress; low CPU usage, silence or an unchanged file is not proof of a stall. Remote inference, tool calls and authorised long-running tasks can legitimately wait. Combine available status, timestamps, relevant activity and expected task duration before diagnosing a problem. If status is unclear, inspect the current checkpoint or relevant session evidence. A stale signal is a reason to investigate, not a reason to terminate or restart.

| Observed state | Next action |
| --- | --- |
| Working | No intervention. Check again at the agreed interval or event. |
| Waiting for an expected external response | Leave it alone while within the agreed ceiling; investigate expiry. |
| Waiting for input | Read the actual question; distinguish procedural clarification from a required owner decision. |
| Blocked or stalled | Identify the cause and recoverability; correct within agreed scope or escalate. |
| Ready for review | Inspect actual outputs and verification evidence; do not assume success. |
| Unknown, denied or unreachable | Record the limitation; do not claim observation or completion. Escalate when supervision is materially impaired. |

If a supervisor cannot observe or act, distinguish unavailable capability, temporary failure, explicit permission denial and unresolved identity. Use an authorised alternative only when it is independently permitted for that operation; never circumvent a denied action. Do not make security changes to obtain seamless supervision. If intervention requires new consent, request it with the specific action, target and reason.

## 3. Routine intervention and recovery

In delegated mode, resolve routine questions using the approved brief, recorded decisions and verified evidence. Clarify instructions, direct a bounded correction or resume the same idle worker only when its identity and state are verified and that action is within the agreement. Preserve the worker's reasoning independence. Do not repeat a failed attempt without new evidence, extend the budget, silently change scope, introduce a replacement agent or start parallel work.

Escalate material ambiguity, conflicting evidence that affects a consequential decision, permission requests, costs beyond the ceiling, destructive changes, external disclosure/publication, unresolved blockers, and decisions reserved to the operator. Ask one useful question, explain why it matters, and offer the smallest safe option. Preserve existing BRAIN.RAID approval gates; supervision consent never substitutes for approval of a new consequential action.

Maintain one compact checkpoint at meaningful transitions. If interrupted, verify the last approved assignment and current state before resuming. Preserve completed work and avoid duplicate dispatch. Use [ORCHESTRATION.md](ORCHESTRATION.md) for delegation and handovers.

## 4. Verify, hand over, retire

When a worker reports completion or becomes idle, inspect deliverables, expected criteria, supporting evidence and outstanding questions. A completion message, idle session or exit code is not sufficient. Within BRAIN.RAID use the existing PROVE verification record; otherwise use the agreed equivalent criteria; distinguish PASS, FAIL, BLOCKED and INCONCLUSIVE. Separate research completion, quality acceptance, deployment approval and cleanup. Where independent review is warranted and available, use it; disclose self-review or untested claims. Request a bounded correction if justified and authorised.

Preserve the necessary brief, report, relevant evidence, checkpoint, recovery instructions and session/history references under the operator's retention policy. Do not retain credentials or unrelated private material. Verify required backups or recoverability before closing a worker. Close only the identified, verified idle completed session or window if authorised and supported; never interrupt unrelated processes. Leave blocked, ambiguous or unverified sessions recoverable and report their state. Closing a terminal does not authorise a deployment, service restart or deletion.

Deliver a concise outcome: what was accomplished, important findings, verification status, deviations or failures, unresolved decisions, artifact locations, and the recommended next action. Notify only meaningful milestones, material blockers or decisions; a healthy worker need not generate routine alerts. Stop or pause the campaign's monitoring when the agreed objective is reached or the operator requests it. State if cleanup or monitoring retirement could not be verified.

## 5. Notification and optional implementation

Prefer a verified native event or notification route, then supported scheduled checks, then manual retrieval. Do not describe scheduled AI polling as event-driven supervision. Ask the operator which route they want and guide optional email setup using [the notification instructions](correspondence/NOTIFICATIONS.md). The user may decline email without losing core functionality. Do not send mail or enable a service without specific approval; keep credentials outside conversations and worker access. Unattended email is not release-enabled.

The [optional local helpers](correspondence/README.md) implement cooperative handover collection, assessed-result records and notification claims. A process exit or receipt is a request for examination, not a verdict. Trusted supervisor state must be separate from worker outputs; a same-user directory is not a security sandbox. The helpers do not supply a scheduler, independent reviewer, automatic intervention, or exact-origin return.

## 6. Acceptance before unattended use

Before claiming an environment supports unattended CORRESPONDENCE, agree proportionate tests and record actual outcomes: progressing worker, legitimate remote wait, idle worker awaiting routine input, owner-only decision, failed verification, duplicate dispatch attempt, denied access, interrupted checkpoint, and completed handover/retirement. Test that unauthorised work is not performed and that a stopped campaign remains stopped. Verify the real supported schedule or events, notifications, recovery and permissions. If those mechanisms are unavailable, use manual or assisted supervision and label unattended capability unverified. See [VALIDATION.md](VALIDATION.md).

**Automate the friction, not the faculties.**
