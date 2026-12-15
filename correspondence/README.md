# CORRESPONDENCE

![CORRESPONDENCE experimental edition artwork](../assets/correspondence-cover.jpg)

*STINKWIND UNIVERSITY PRESS · Department of Applied Intelligence · Experimental Edition, MMXXVI · v0.3.0*

**Delegate the work. Supervise the evidence. Retain human authority.**

CORRESPONDENCE is designed as an optional add-on to BRAIN.RAID and as a standalone agent-supervision methodology. It does not require the parent methodology, a particular AI provider, a new orchestration engine or email. The supervisory procedure uses capabilities already available in the operator's environment. Automation is conditional on actual supported and authorised scheduling or events, observation, intervention, assessment and notification mechanisms.

## Initiate

Give your assistant [AGENTS.md](AGENTS.md), then say:

> Read AGENTS.md and initiate CORRESPONDENCE for my existing workflow.

The assistant discovers what can actually be supervised, agrees scope and mode with you, then observes only the approved assignment. You can start with a single chat and manual checkpoints. Existing native scheduling or event facilities can be used when verified; the instructions do not create those facilities. You may stop at any time.

## Method

MONITOR → INTERVENE (when authorised) → VERIFY → REPORT → RETIRE.

The supervisor checks progress without interrupting healthy work, requests bounded corrections or escalates decisions, examines the actual deliverables rather than accepting a completion message, hands over findings, and retires the authorised watch after verified completion. Separate assignments may be supervised in parallel if the chosen environment supports reliable identity and scope separation.

## Optional local helpers

The Python standard-library development fixtures are optional, not a required service or scheduler.

- `handover.py`: validate a cooperative worker's atomic handover against a trusted assignment, attempt, expected files and observed process exit; record a separate private receipt. Duplicate replay is ignored; changed evidence is blocked. READY_FOR_EXAMINATION is not ACCEPT.
- `notification.py` and `assessed_notify.py`: optional assessed-result notification and claim/deduplication paths. See [NOTIFICATIONS.md](NOTIFICATIONS.md) and [ASSESSMENT-NOTIFICATIONS.md](ASSESSMENT-NOTIFICATIONS.md). Existing native notifications or manual delivery remain valid. Unattended email is excluded from release use.
- From the directory containing this README (correspondence/ in the full repository), run the local regression suite: `python3 -B -m unittest discover -p 'test_*.py' -v`.

Use a pre-existing trusted parent and separate private receipt directory outside the worker root. The archived C03 launcher used a now-disallowed worker-local receipt location and must not be reused unmodified. See [C03-EVIDENCE-SUMMARY.md](C03-EVIDENCE-SUMMARY.md) for a sanitised historical evidence summary. Internal research is not included.

## Evidence and limitations

The C05 development closure reported 41 passing fixture tests and isolated execution without the parent methodology. Local TLS SMTP was exercised; actual integrated provider delivery and real worker/sender isolation remain unverified. The fixtures alone do not supply onboarding, a scheduler, an event subscriber, independent AI review, intervention, exact-origin return or session retirement. The standalone supervisor instructions now specify how to reuse host capabilities for those actions, but the full end-to-end live standalone acceptance test is pending. This is not a universal automation engine, security sandbox, power-loss guarantee, or proof of universal compatibility. See the acceptance criteria in AGENTS.md. Do not enable unverified unattended email or claim untested functions.

The helper source and written instructions are MIT licensed (see [LICENSE](../LICENSE)); artwork and branding are excluded (see [notice](../assets/NOTICE.txt)). Experimental edition; publication does not imply deployment approval.
