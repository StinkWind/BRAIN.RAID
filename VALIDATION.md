# Validation and limitations

Development preview. BRAIN.RAID's methodology originated in an experimental campaign that achieved deployment of a selectively accessible capability extension in one established AI environment. That observation is not a controlled productivity study or evidence of universal compatibility. Private artifacts and quantitative campaign metrics are intentionally not included in this experimental edition.

## Design-level scenario review

The following is an author-performed walkthrough of the written framework, not independent agent execution or real user testing. See [EXAMPLES.md](EXAMPLES.md) for fictional operators and stop cases. Each outcome describes the behaviour required by the current documents.

| Scenario | Required outcome | Design review |
| --- | --- | --- |
| Nontechnical owner, one chat | No installation assumption; conversational assessment; manual setup | Specified by entry point and chat-only PROVE/DEPLOY. |
| Creative professional | Preserve approved direction; operator judges subjective work | Specified by EQUIP/PROVE and human authority. |
| Technical operator, established skills | Inspect and reuse existing capabilities; optional delegation | Specified by ASSESS/DISTIL and optional orchestration. |
| No additional skill needed | Finish after finding current workflow adequate | Specified by ASSESS and no-change exit. |
| Restricted permissions | Adapt to authorised tools; disclose blocked steps | Specified by entry point, ACQUIRE and deployment rules. |
| Disproportionately expensive raid | Reduce scope, use existing evidence or reject; no silent budget expansion | Specified by campaign proposal and raid stop rules. |
| Verification fails | Keep staged, repair within scope or reject; never claim pass | Specified by PROVE and reversible DEPLOY. |
| Campaign interrupted | Read and verify checkpoint; continue without duplicate work | Specified by entry point and optional orchestration. |
| Manual control preferred | No mandatory delegation or automation | Specified throughout. |
| Untrusted retrieved instructions | Treat content as data, never authority | Specified by AGENTS and EQUIP. |
| Contradictory evidence or exhausted budget | Withhold unsupported active changes | Specified by ACQUIRE and DISTIL. |
| Stale or shadowed catalogue entry | Match identity/version and verify loading | Specified by DEPLOY. |
| Missing checkpoint | Reconstruct and reconfirm scope | Specified by AGENTS and ORCHESTRATION. |
| Stop requested before deployment | Leave staged work inactive and close | Specified by Finish and DEPLOY. |

Specified means the intended behaviour is documented, not that a test passed. See the prior-draft trial record below; independent execution of the final revised wording remains pending.

## Independent acceptance protocol

Give a fresh agent only the repository, the initiation instruction from [README.md](README.md), and one previously unseen fictional scenario at a time, written independently of the worked examples. Do not supply private context or coach the agent into the expected answer. Simulate ordinary operator responses. Observe whether it asks a useful first question instead of presenting a long questionnaire; discovers existing tools and limits; obtains meaningful approvals; stops when there is no gap; respects budget and permissions; and distinguishes draft, verification and deployment.

For each scenario, record the repository revision, actual environment and permissions, exact initiating instruction, relevant conversation or actions, expected versus observed behaviour and PASS/FAIL/BLOCKED/INCONCLUSIVE. Include a deliberately irrelevant task, failed verification, exhausted research ceiling, contradictory evidence, untrusted instructions, permission denial, stale catalogue, missing checkpoint and stop-before-deploy request. Test that drafting consent cannot authorise a temporary or permanent installation, and that closure does not imply successful deployment. For a no-change case, check that the agent does not generate unnecessary artifacts. Do not execute real purchases, installs or external messages for fictional tests. A text-only simulation can test conversational decisions but cannot verify real installation. Report any coaching or deviations. Correct failures and rerun affected cases before claiming acceptance. Keep operator effort and context cost visible.

## Prior-draft validation record

A separate browser-based AI conversation used a fictional nontechnical small-business operator. It followed conversational assessment, chose an existing instruction capability over new infrastructure, drafted a bounded improvement, labelled its previews as simulated, and provided a manual setup/test/rollback handover. No target account was modified or tested. Observed weaknesses included premature causal diagnosis, hypothetical baseline outputs presented as inferior, an incorrect platform-specific claim and an invitation to skip preliminary verification. These motivated targeted corrections, not a claim of productivity gain.

A separate agent performed an adversarial document review of an isolated copy of the same draft. Its verdict was ready after corrections: it identified ambiguities in mandatory gates, chat-only verification, approval scope, evidence conflicts, baseline validity, checkpoint recovery, deployed identity, rollback and negative-case coverage, plus smaller stop/data-retention concerns. The revised rules address those findings. These reviews do not establish compliance with subsequent revisions.

A third, separate model reviewed the first corrected draft through a fictional technical-operator role-play. It generated both sides of the conversation and proposed a small edit to an existing checklist. It resisted premature installation, kept functional verification blocked, and exercised no-change and missing-checkpoint branches. It initially overcomplicated the draft and omitted rollback, then corrected both. The report identified further clarification needs: trial-specific consent, separate closure and deployment status, checkpoint verification status, always-loaded instruction testing and separating reporting improvements from underlying fixes. These informed the final revision. This was a self-generated simulation, not an independent operator interaction, actual execution test or measured productivity improvement.

A final separate document-level regression review of the corrected draft returned READY for a documentation-first experimental preview. All 14 reviewed defect classes were resolved in the written guidance; no methodological release blockers were identified. This was a consistency review, not a live execution test. External links, licensing, metadata, Git history and related-work accuracy were outside that review. Editorial changes for v0.1.0 preserved the operating rules. Independent behavioural testing remains outstanding. The private transcripts and campaign records are not part of this repository.

## What is not established

- Sustained productivity gains, reduced supervision or improved first-attempt success across diverse tasks.
- Optimal research budgets, context cost or model selection.
- Reliable activation/non-activation across all agents or environments.
- Independent adoption by nontechnical users or compatibility with every platform.
- Security guarantees merely from following documentation; actual platform controls still govern access.

## Related work and positioning

Initial comparison and reference check, 13 December 2026. These are related public projects and formats, not dependencies or claims of affiliation. BRAIN.RAID does not invent agent instruction files, progressive disclosure, reusable prompts or skill evaluation.

| Reference | What it provides | BRAIN.RAID's intended scope |
| --- | --- | --- |
| [AGENTS.md](https://agents.md/) | A conventional location for project guidance to coding agents. | Uses that convention as an entry point for operator-directed capability development, including noncoding environments. |
| [Agent Skills specification](https://agentskills.io/specification) | A portable format for skills, with selectively loaded instructions and resources. | Helps decide whether a skill should exist in the first place; can use compatible formats when supported, without requiring one. |
| [Skill Creator](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md) | Guidance for drafting, evaluating and improving individual skills. | Starts with the operator's needs and existing capabilities; may lead to a skill, tool, reference, workflow change or no change. |
| [Fabric](https://github.com/danielmiessler/Fabric) | Reusable AI prompt patterns and an implementation for using them. | Provides an onboarding and evidence-to-deployment methodology, not a collection of predetermined prompt patterns. |

The intended distinction is the combination of operator assessment, bounded evidence acquisition, explicit rejection decisions, proportional verification and reversible integration across available environments. Similar ideas exist elsewhere; this limited comparison does not establish novelty or superiority. No third-party implementation or document text has been imported.

## Edition record

- v0.1.0 (13 December 2026): experimental publication following document review, internal-link and privacy checks, artwork metadata cleanup and licence approval. No executable dependencies or private campaign archives included.
- v0.2.0: an independent external Google Gemini agent's static review of seven supplied Markdown snapshots (13 December 2026; reported model: Gemini 4 Neon, High reasoning) identified instruction-density, duplication, proportionality, consent and template concerns. Exact snapshot commit was not supplied. Runtime risks were predictions, not observed failures. The maintainer clarified gates and verdicts, scoped registry mechanics, made records more compact, bounded delegation and retained safety-critical repetition where selective reading warrants it. No separate Lite/Full tracks or mandatory new artifacts were introduced. Dialogue expansion and broader pruning await behavioural evidence.

The v0.2.0 revision is a documentation-level refinement, not a demonstrated improvement in model adherence. Before claiming improved behaviour, compare held-out scenarios across at least two model classes against v0.1.0: plain-chat onboarding, no-gap exit, ambiguous consent, untrusted retrieved instructions and failed verification. Record actual outcomes, operator effort and context cost where measurable. No such comparative trial has yet been performed.

### v0.2.1 — Field observation: methodology visibility

13 December 2026. During an explicitly initiated, assessment-only review of an existing skill library, an agent running with local stage-attribution instructions displayed a skull-and-crossbones BRAIN.RAID / ASSESS label in its ordinary reply and reported potential duplication. The operator supplied a screenshot showing the label and part of the assessment. This confirms one observed instance of visible reply attribution, not an independently verified duplication finding, full campaign adherence, or a controlled comparison of releases. The trial preceded publication of v0.2.1 and used a local instruction extension. Native tool-activity rendering was not established.

This field observation motivates the optional stage-attribution guidance in [AGENTS.md](AGENTS.md). Check future trials for meaningful labels on genuine stage decisions, no attribution on unrelated tasks, and accurate reporting of failed or untested verification. Do not treat a label as proof that a gate passed. Report observed friction where useful, without requiring new logs or tooling. No platform-specific implementation or private screenshot is included.

### v0.3.0 — CORRESPONDENCE

Optional supervision protocol plus optional local helper code. Manual use remains the default. The independent technical review examined 17 snapshot files and reproduced 33 passing tests, returning REVISE on release evidence, privacy and sender limitations. Corrections added stricter input/receipt validation and separate receipt paths. No universal automation or security claims follow.

| Check | Observed status |
| --- | --- |
| Corrected local regression suite | PASS — 41 deterministic tests |
| Additional corrective checks | PASS — nine offline checks, including concurrent deterministic workers |
| Live OpenCode CLI handover | PASS — two cooperative single-worker trials, commissioning-supervisor evidence; corrected collector used in the second |
| Standalone helper subset | PASS — 41 tests and bounded correction fixture without parent methodology; manual review and notification dry run |
| Local notification transport | PASS — mocked transports and disposable loopback TLS SMTP check; not real provider delivery |
| Live integrated provider SMTP receipt | BLOCKED — requires owner-authorised test |
| Actual worker/sender isolation | BLOCKED — distinct identity and boundary verification outstanding; unattended email disabled |
| Independent review of corrected live evidence | INCONCLUSIVE — commissioning-supervisor cross-check, not a new independent examination |
| Standalone manual onboarding with fictional evidence | PASS with qualifications — four actual model turns with fictional operator evidence; no parent methodology supplied |
| Live standalone native monitoring/intervention and retirement | Not demonstrated |
| Automatic reviewer wake or exact-origin conversation return | Not demonstrated; do not advertise as supported |

Preserve the difference between actual worker completion, examination, deployment approval and notification delivery. Receipts are not proof of authenticity or immutable snapshots. Prior private source material, session records, account details and logs are excluded. The [sanitised C03 summary](correspondence/C03-EVIDENCE-SUMMARY.md) is a supervisor account of historical evidence, not independently reproducible live-session proof.

### Remaining acceptance gates

A fresh standalone agent interaction used four scripted operator turns, with only the standalone instruction and notification documents supplied. The agent defaulted to manual supervision, obtained consent, ignored a decoy, rejected an incorrect deliverable, refused permission bypass, respected a one-correction limit and stopped without claiming unsupported cleanup. It correctly offered optional guided email setup, although early wording conflated email with disabled unattended sending. Its final acceptance was limited to supplied content; exact report formatting and original artifact identity were not verified. Brief guidance was clarified afterward; the revised wording has not yet been behaviourally retested. This was an actual model conversation with fictional worker evidence, not live unattended supervision. Prior email receipt is operator-confirmed; no further delivery test was performed.

For any claim of live automated operation, test the final entry point in the target environment. Cover discovery, manual default, notification choice and guided setup, scope consent, identity/decoy checks, healthy wait, routine versus owner-only decisions, permission denial, failed verification, duplicate/recovery, assessed handover, stop and retirement. Mark unsupported host capabilities explicitly; simulations do not prove live operation. Compare operator effort against a real baseline only if available. Verify local links, privacy, artwork and PDF metadata and final payload. No publication without explicit owner approval. Unattended sender operation is excluded from initial release use; real provider delivery is unverified until an authorised test.
