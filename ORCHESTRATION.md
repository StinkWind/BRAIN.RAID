# Optional orchestration

This document is optional. The default is one agent and an operator. BRAIN.RAID has no orchestration engine, and no automation capability is assumed. Use only mechanisms actually available and authorised in the current environment. For optional ongoing supervision, use [CORRESPONDENCE.md](CORRESPONDENCE.md); agree its mode and verify the environment before claiming automation. The patterns and handover gates below apply in every mode.

*Lecturer’s marginal note: A committee is not evidence of progress.*

## Choose the smallest arrangement

| Pattern | When useful | Boundary |
| --- | --- | --- |
| Single agent | Most small campaigns; limited tools or budget | Use operator-observable checks; disclose self-review. |
| Supervisor + implementer | A bounded change benefits from separating execution and review | Keep scope, approvals and evidence with the supervisor. |
| Research delegation | Distinct questions can be investigated without duplicating work | Each raid has its own ceiling, outputs and stop condition. |
| Independent review | A material claim or risky change needs another perspective | Give the reviewer evidence and criteria, not a predetermined verdict. |
| Sequential handover | A supported mechanism can reduce repeated dispatch | Verify completion and identity before transferring work. |

Do not assume expensive models are better for every task or that inexpensive models are adequate for every task. Select from available resources according to task difficulty, observed suitability and approved cost. Avoid paid substitution or additional agents without authorisation. Prefer manual handovers to unreliable automation. Give each shared artifact one writer; delegate parallel writes only to non-overlapping targets. Agree a retry ceiling within the campaign budget; escalate when reached, or earlier if a retry lacks new evidence.

## Safe handover

Pass a compact checkpoint (see [TEMPLATES.md](TEMPLATES.md)), task scope, expected outputs, limits, evidence locators and unresolved questions. Do not pass credentials or unrelated private material. Preserve explicit denials and the operator's approval boundaries. The receiving agent must confirm that its actual environment can perform the task and that the checkpoint is still current.

For automated dispatch, verify before handover the intended session or task identity, matching approved assignment, completion state, expected deliverables and evidence of success. An idle session, exit code or agent statement alone is insufficient. Prevent duplicate dispatches; record the transition and stop on uncertain identity, missing outputs, permission requests, budget limits, unexpected failures or contradictory evidence. Do not treat a handover as permission to bypass a blocked step. If the environment cannot reliably enforce those checks, perform the handover manually.

## Visibility, notifications and recovery

Let the operator observe execution when useful for establishing trust. Notifications should communicate meaningful milestones, blockers or decisions, not require constant monitoring. Do not promise unattended or background execution unless a supported mechanism is actually active and authorised. Never hide consequential decisions inside automation.

Keep a durable checkpoint at meaningful boundaries. On interruption, inspect current state before resuming, confirm scope and remaining resources, verify completed artifacts, and continue from the next justified action. If no checkpoint survives, reconstruct from available evidence, mark uncertain state, and reconfirm scope and remaining budget before resuming. Stop unsafe or duplicate work. Where supported, preserve a recoverable prior state before changes. The resulting capability must be maintainable without the orchestration arrangement.
