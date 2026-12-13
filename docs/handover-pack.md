# Ask Halyard handover pack

- v0.9, Draft

## Summary
- **Purpose**: describes the planned service, its configuration set, the owners and coverage of each responsibility, the open risks and the acceptance decisions, so a receiving team can operate it without the embedded engineer.
- **Decision needed**: the platform team agrees to operate the service and names a duty role with a backup (question log [row 9](discovery-question-log.md#row-9)); each acceptance decision below is signed by its accountable role; no deadline has been agreed yet.
- **Status**: Planned service, tabletop evidence only
- **Open questions**: [question log](discovery-question-log.md) rows [1](discovery-question-log.md#row-1) (pilot SOP approver), [5](discovery-question-log.md#row-5) (who approves source access and checks the legal lead independently), [9](discovery-question-log.md#row-9) (operating team), [19](discovery-question-log.md#row-19) (recovery targets), [22](discovery-question-log.md#row-22) (secrets).
- **Handover reader**: the operating team that would run *Ask Halyard*, and the sponsor deciding what to accept.

## About this pack

- This pack is the operator's starting point. It links the earlier artefacts rather than restating them; the step-by-step responses to incidents are in the [runbook](runbook.md). Terms are in the [glossary](glossary.md); open questions are tracked by row number in the [question log](discovery-question-log.md).
- Nothing described here has been built, deployed or run. Every identifier below reads "Planned", and the only rehearsal is a paper walk-through, recorded in the [exercise evidence](07-handover-operations-and-expansion/build-and-rehearse-the-handover-pack.md#results). [*Planned / not verified* | *Source*: Module 07]
- No responsibility, coverage proposal or acceptance decision below has been agreed with *Halyard*. A pending signature stays pending. [*Approval pending* | *Approver*: Accountable role named in each row | *Source*: Module 07]

## Service description

- **Service**: the first policy pilot is read-only, permission-aware and grounded in approved evidence. [*Supplied fact* | *Source*: Module 07]
- **Users**: the service is for sales and operations staff; the pilot covers a small named group, sized from question log [row 21](discovery-question-log.md#row-21). [*Decision* | *Source*: Module 02, Module 03]
- **Supported workflow**: a member of staff asks a policy question; the service searches only the documents that person may see, through the single permission check `searchChunks(principal, query, options)`; it answers with the document, version and page, or abstains, or shows the degraded-service message when search is unavailable ([fixed wording](eval-plan.md#fixed-wording)). [*Decision* | *Source*: Module 03, Module 05]
- **Excluded actions**: the service will not change shipments or records, send messages, give legal advice or make compensation decisions. Changing shipments is a separate, high-risk workflow that needs its own authorisation, audit trail and human control (question log [row 14](discovery-question-log.md#row-14)). [*Decision* | *Source*: Module 02, HF-BRIEF-01, HF-INT-01 Q9]
- **Source coverage**: the service searches one approved ops policy, the handling SOP, once the ops lead, Tom Reyes, approves its version (question log [row 1](discovery-question-log.md#row-1)). Until then, a synthetic stand-in will be used. Other policies need a named owner each ([row 2](discovery-question-log.md#row-2)). The [limitations statement](limitations-statement.md) lists what this means for users. [*Decision* | *Source*: Module 03]
- **Trust boundaries**: the service takes each user's identity from a verified company login, never from a free-text header entry ([row 4](discovery-question-log.md#row-4)); every search passes one permission check; the service treats text inside documents as data, never as instructions; its tools are read-only; no document, prompt, trace or credential leaves the approved environment ([row 8](discovery-question-log.md#row-8)). [*Decision* | *Source*: Module 05]
- **Deployment assumptions**: the service uses the local PostgreSQL-first design with hybrid search and a local model, as the [ADR](adr/0001-permission-aware-policy-pilot.md) records; customer IT (assumed: platform team) makes each production change ([row 20](discovery-question-log.md#row-20)); the platform team operates the service only once it agrees ([row 9](discovery-question-log.md#row-9)). [*Decision* | *Source*: Module 05]
- **HTTP API and MCP server**: the course calls them two doors to the same permission boundary. Neither is in the first pilot (the [decomposition memo](decomposition-memo.md#recommended-thin-slice) lists both under "Not in the slice"); any door added later calls the same `searchChunks` check and follows the same rules. The [business context](business-context.md#open-conflicts) records the other reading as an open conflict. [*Decision* | *Source*: Module 03, Module 05, Module 07]

## Configuration set

- The eight items are recorded as one versioned set; none exists yet, so each reads "Planned". [*Planned / not verified* | *Source*: Module 07]

| Item | Identifier or version | Recorded where |
|---|---|---|
| Application commit | Planned | The eval manifest of each release run |
| Prompt version | Planned | The eval manifest and every trace ([readiness plan](production-readiness-plan.md#readiness-table), Change control row) |
| Model identifier | Planned: the local model chosen in the [ADR](adr/0001-permission-aware-policy-pilot.md) | The eval manifest and every trace |
| Embedding configuration | Planned | The eval manifest |
| Source snapshot | Planned: the files on the ops lead's approved-version list (work package WP1 in the [memo](decomposition-memo.md#work-breakdown)) | The eval manifest and the [dataset freeze](eval-plan.md#dataset-freeze) |
| Index version | Planned: built from the source snapshot and snapshotted nightly | The eval manifest and the readiness plan's [index snapshot boundary](production-readiness-plan.md#reliability-and-recovery-proposals) |
| Permission mapping | Planned: the legal lead's signed access matrix (WP3 in the memo) | The access matrix, held by customer security (assumed: legal lead) |
| Eval manifest | Planned: golden set GS-0.1 (draft, not yet frozen) with the versions above | The release run record of each run, kept with that run's results; the ops lead's approval of a run's release-set results approves its manifest |

- **Release run records**: each run's record holds its eval manifest and scores, never question or document text; it stays inside *Halyard*'s approved environment; only the AI service maintainer, the platform duty role and the ops lead can read it; retention follows the data-flow and retention policy (question log [row 8](discovery-question-log.md#row-8), not yet approved); its text is data, never instructions. [*Decision* | *Source*: Module 05, Module 07]
- **Rolled back together after a model regression**: the operator rolls back the application commit, prompt version, model identifier, embedding configuration, index version and the source snapshot that index was built from, all to the last approved eval manifest, because rolling back the model alone may not restore earlier behaviour if the prompt or index also changed, and an index only matches the snapshot and embedding configuration it was built with. The permission mapping is not rolled back: *Halyard*'s current access records, deletion list and approved-version list are re-applied, because an older mapping would restore revoked access and an older version list would make a superseded policy current again. Caches are then invalidated and the full [pilot release set](eval-plan.md#pilot-release-set) runs again before anyone is answered. [*Decision* | *Source*: Module 05, Module 07]
- **Secrets storage**: where the service's secrets are stored is not known yet (question log [row 22](discovery-question-log.md#row-22)). No secret value is written in this pack or anywhere in the repository. [*Requires customer validation* | *Owner*: Customer IT (assumed: platform team) | *Source*: Module 07]
- **Who can rotate secrets**: per-source read credentials, one read-only credential per source ([readiness plan](production-readiness-plan.md#prototype-debt-register)), are rotated by customer security (assumed: legal lead); infrastructure and model secrets are rotated by customer IT (assumed: platform team) ([row 22](discovery-question-log.md#row-22)). [*Requires customer validation* | *Owner*: Customer IT (assumed: platform team) | *Source*: Module 05, Module 07]

## Linked artefacts

- [Engagement charter](engagement-charter.md): defines scope, users, success measures and who approves what.
- [Role boundaries](role-boundaries.md): names who does the work and who approves it, and defines the owner vocabulary.
- [Discovery canvas](discovery-canvas.md): describes the users, workflow, wrong-answer cost and the first slice.
- [Discovery question log](discovery-question-log.md): lists every open unknown, its owner and what happens while it stays open.
- [Data inventory](data-inventory.md): lists each data source, its owner and what is still unchecked.
- [Decomposition memo](decomposition-memo.md): defines the thin slice, work packages, dependencies and stop rules.
- [Evaluation plan](eval-plan.md): defines the golden cases, thresholds, scoring, budgets and fixed wording.
- [Production readiness plan](production-readiness-plan.md): records the prototype debt, the readiness checks and the recovery proposals, and defines the staged release.
- [ADR 0001](adr/0001-permission-aware-policy-pilot.md): records the search and deployment decision and its revisit triggers.
- [Demo script](demo-script.md): scripts the sponsor demo and sets its stop condition.
- [Limitations statement](limitations-statement.md): states what the first slice will not do and what removes each limit.
- [Runbook](runbook.md): gives the step-by-step response to five incident scenarios.
- [Expansion recommendation](expansion-recommendation.md): proposes the slice after the pilot, with its stop rule.

## Responsibilities and coverage

- Each responsibility below is a proposal awaiting acceptance; no owner, backup or channel has agreed (question log [row 9](discovery-question-log.md#row-9)). [*Approval pending* | *Approver*: Sponsor, via the platform team lead (to confirm) | *Source*: Module 07, HF-INT-01 Q10]

| Responsibility | Proposed owner | Backup | Coverage hours | Escalation channel | Response expectation | Handover evidence |
|---|---|---|---|---|---|---|
| Business acceptance | Sponsor | Sponsor backup (to confirm) | *Halyard* working hours | Sponsor's channel (to confirm) | Next working day | Signed scope and success review, pending in this lab |
| Service operation | Platform duty role | Platform backup duty role (to confirm) | *Halyard* working hours | Platform incident channel (to confirm) | Suspected leak contained within 30 minutes of the report; outage or degraded service acknowledged within 1 hour | Runbook rehearsal and escalation acknowledgement |
| Source authority | Ops lead, Tom Reyes | Ops lead backup (to confirm) | *Halyard* working hours | Ops lead's channel (to confirm) | Answers from a stale source stopped within 4 working hours; other source changes by the next working day | Approved-version list and review cadence |
| Access policy | Customer security (assumed: legal lead, Lena Vogel), with the independent reviewer named through question log [row 5](discovery-question-log.md#row-5) | Customer security backup (to confirm) | *Halyard* working hours | Security incident channel (to confirm) | Joins a suspected leak within 30 minutes of the report; other access changes by the next working day | Negative tests and revocation process reviewed |
| Model and prompt release | AI service maintainer: the embedded engineer during the engagement, then the platform team lead (to confirm) | Platform backup duty role (to confirm) | *Halyard* working hours | Platform incident channel (to confirm) | Next working day; a regression that leaks or cites a superseded version follows the leak or stale-source expectation | Frozen eval results and rollback rehearsal |
| Cost and capacity | Platform team lead (to confirm), with the sponsor | Platform backup duty role (to confirm) | *Halyard* working hours | Platform incident channel (to confirm) | Next working day | Budget, load review and alert response agreed |

- **Coverage hours**: "Halyard working hours" means Monday to Friday, 09:00 to 17:30 in *Halyard*'s local time, excluding public holidays. No source gives coverage hours; the platform team replaces this with its own (question log [row 9](discovery-question-log.md#row-9)). [*Assumption* | *Owner*: Sponsor | *Source*: No source]
- **Response expectations**: the times in the table (30 minutes, 1 hour, 4 working hours, the next working day) are the embedded engineer's proposals; no source gives a number, and none is an approved service-level objective (question log [row 9](discovery-question-log.md#row-9)). [*Assumption* | *Owner*: Sponsor | *Source*: No source]
- **Service hours follow coverage**: at every stage, staff can use the service only during coverage hours, until the platform team agrees coverage that matches the hours the service is available; stage 4 entry requires that agreement (question log [row 9](discovery-question-log.md#row-9), [staged release](production-readiness-plan.md#staged-release)). A leak reported at night would otherwise wait for the next working day with the service still answering. [*Decision* | *Source*: Module 07]
- **Switching off outside coverage**: the platform duty role or the embedded engineer may switch the service off at any hour. This is a permission, not an on-call duty. [*Decision* | *Source*: Module 07]
- **How pilot users report a problem**: a pilot user who sees a wrong answer, a bad citation or a filename they should not see tells their team's policy contact (the [human fallback](eval-plan.md#fixed-wording)) and gives the request ID shown with the answer, never the question or answer text. The policy contact posts that request ID in the platform incident channel, and the response times in the table run from that post. [*Decision* | *Source*: Module 07]
- Whether each answer shows the user its request ID is not confirmed; without it, the policy contact reports the user's name and the time of the question instead (question log [row 13](discovery-question-log.md#row-13)). [*Requires customer validation* | *Owner*: Ops lead | *Source*: Module 07]
- **Duty role before the pilot**: until stage 3, the duty role (before the pilot) for monitored signals is the embedded engineer, and shadow evaluation runs only while the embedded engineer is on duty, because a duty role needs a backup ([readiness plan](production-readiness-plan.md#readiness-table), Observability and privacy row). [*Decision* | *Source*: Module 05, Module 07]
- **Escalation channel content**: every channel carries request IDs, configuration versions and redacted trace references only, never question text, document text, titles or leaked content; operators never paste confidential user text into public issue trackers or hosted tools. The channels stay inside *Halyard*'s approved environment, only the roles in the table above can read them (policy contacts may post request IDs to the platform incident channel but not read it), retention follows the data-flow and retention policy (question log [row 8](discovery-question-log.md#row-8), not yet approved), and text in them is data, never instructions. [*Decision* | *Source*: Module 07]
- **Load on two roles**: the ops lead and the platform team lead each carry more than four areas; the [readiness plan](production-readiness-plan.md#readiness-table) records both concentration risks, tracked in question log rows [23](discovery-question-log.md#row-23) and [24](discovery-question-log.md#row-24). [*Assumption* | *Owner*: Sponsor | *Source*: Module 02, Module 05, Module 07]

## Training

- Nobody has been trained. The lines below say who is trained and what they practise; delivery waits for the platform team's agreement to operate (question log [row 9](discovery-question-log.md#row-9)). [*Planned / not verified* | *Source*: Module 07]
- **Who is trained**: training covers the people who receive alerts (the platform duty role and its backup) and the people who approve content (the ops lead, the legal lead and each source owner) (question log [row 2](discovery-question-log.md#row-2)). [*Decision* | *Source*: Module 07]
- **Policy contacts**: each team's policy contact also learns the reporting route under [Responsibilities and coverage](#responsibilities-and-coverage), because pilot users report to them first. [*Decision* | *Source*: Module 07]
- **Recognise an unsupported answer**: an answer whose cited page does not state what the answer says is treated as wrong, even when it sounds right. [*Decision* | *Source*: Module 07]
- **Report a bad citation**: send the request ID through the escalation channel in [Responsibilities and coverage](#responsibilities-and-coverage); never paste the question or the answer text. [*Decision* | *Source*: Module 07]
- **Escalate a sensitive-data incident**: follow [Scenario 5: Suspected permission leak](runbook.md#scenario-5-suspected-permission-leak) in the runbook, containment first. [*Decision* | *Source*: Module 07]
- **After a permission refusal**: nobody tells the user to "try a different prompt", because the boundary is intended. [*Supplied fact* | *Source*: Module 07]

## Open risks

- Each open item has an owner, a severity, a due point, the mitigation in place now and what happens if it is overdue. Severity: high blocks a stage or risks one of the three worst failures; medium delays a stage; low affects only the handover's completeness. Due points are stages, because no date is agreed. [*Requires customer validation* | *Owner*: Owner named in each row | *Source*: Module 07]

| Risk | Severity | Owner | Due | Mitigation now | If overdue |
|---|---|---|---|---|---|
| No approved pilot SOP version (question log [row 1](discovery-question-log.md#row-1)) | High | Ops lead | Before stage 2 | Synthetic stand-in only; no real source indexed | Stage 2 does not start |
| No independent reviewer of the legal lead's access boundary ([row 5](discovery-question-log.md#row-5)) | High | Sponsor | Before stage 2 | Legal lead signs boundary tests; concentration risk recorded in the readiness plan | Stage 2 does not start; no leak incident can be reopened |
| Data flow and retention not approved ([row 8](discovery-question-log.md#row-8)) | High | Legal lead | Before stage 2 | Nothing leaves the lab; no traces kept from real questions | Stage 2 does not start |
| No team has agreed to operate the service ([row 9](discovery-question-log.md#row-9)) | High | Sponsor, via the platform team lead (to confirm) | Before stage 3 | Embedded engineer is the duty role (before the pilot) while on duty; shadow evaluation only | No pilot |
| Matched tasks and baseline reviewer not set ([row 10](discovery-question-log.md#row-10)) | Medium | Ops lead | Before stage 2 | Baseline design written in the evaluation plan | Stage 2 does not start, because its entry needs the operations SME and the owners' gold; stage 3 has no baseline to compare |
| Pilot thresholds not signed ([row 11](discovery-question-log.md#row-11)) | High | Ops lead; legal lead for the boundary tests | Before stage 2 | Course starting thresholds used unchanged | No stage past stage 1 passes its gate |
| Sponsor's name and authority not confirmed ([row 12](discovery-question-log.md#row-12)) | Medium | Sponsor | Before stage 2 | Approvals recorded only once [row 12](discovery-question-log.md#row-12) is answered | No approval can be recorded |
| User-facing wording not approved ([row 13](discovery-question-log.md#row-13)) | High | Legal lead (denial wording); ops lead (team contacts and outage wording) | Before stage 3 | Placeholders in the evaluation plan's fixed wording | No pilot, because users would see unapproved wording |
| Recovery targets not approved and restore not rehearsed ([row 19](discovery-question-log.md#row-19)) | High | Sponsor, to name the platform team lead (to confirm) | Before stage 4 | Proposals in the readiness plan | No broader release |
| No team confirmed to make production changes ([row 20](discovery-question-log.md#row-20)) | High | Sponsor | Before stage 2 | No change made outside the lab | No stage past stage 1 starts |
| Secrets storage and rotation not confirmed ([row 22](discovery-question-log.md#row-22)) | High | Customer IT (assumed: platform team), with customer security for source credentials | Before stage 2 | No real credential issued | No stage past stage 1 starts |
| Leak reopening cannot be tested: proposed G21, G24 and G26 are not in a reviewed golden set | High | Ops lead for expected behaviour; legal lead for the no-leak cases | Before stage 3 | Reopening after a leak waits for GS-0.2 (see the [runbook](runbook.md#scenario-5-suspected-permission-leak)) | Stage 3 does not start, because its entry needs GS-0.2 reviewed and frozen ([staged release](production-readiness-plan.md#staged-release)) |
| Alert receivers, content approvers and policy contacts not trained | High | Platform team lead (to confirm) for alert receivers; ops lead for content approvers and policy contacts | Before stage 3 | Training content listed under [Training](#training); nobody trained | No pilot, because nobody could recognise or escalate a bad answer |
| Runbook not rehearsed by the receiving team; the only rehearsal is the embedded engineer's self-review | Medium | Platform duty role | Before stage 4 | Self-review recorded in the exercise evidence | No broader release; Service operation and Operations ownership stay pending |
| Ops lead carries more than four areas with no backup ([row 23](discovery-question-log.md#row-23)) | Medium | Sponsor | Before stage 2 | Concentration line in the readiness plan | Stage 2 does not start; after it starts, stage approvals and source changes wait whenever the ops lead is away |
| Platform team lead would carry more than four areas ([row 24](discovery-question-log.md#row-24)) | Medium | Sponsor, via the platform team lead (to confirm) | Before stage 3 | Concentration line in the readiness plan | No pilot, because the duty role has no backup |

## Acceptance

- Acceptance is a set of separate decisions, one row each; none has been signed. The first six are the course's; the seventh, "Production use accepted", keeps the ops lead's acceptance of production use (module 01) apart from the sponsor's business acceptance of scope. [*Approval pending* | *Approver*: Accountable role named in each row | *Source*: Module 01, Module 07]

| Decision | Accountable role | Evidence required | Status | Next action |
|---|---|---|---|---|
| Business workflow accepted | Sponsor | Signed scope and success review, against the [charter](engagement-charter.md) | Approval pending | Sponsor confirms name and authority (question log [row 12](discovery-question-log.md#row-12)) |
| Source authority accepted | Ops lead | Approved-version list and review cadence (rows [1](discovery-question-log.md#row-1), [2](discovery-question-log.md#row-2), [3](discovery-question-log.md#row-3)) | Approval pending | Ops lead approves the pilot SOP version ([row 1](discovery-question-log.md#row-1)) |
| Security boundary reviewed | Customer security (assumed: legal lead), checked by the independent reviewer named through [row 5](discovery-question-log.md#row-5) | Negative tests and revocation process reviewed; signed access matrix (WP3) | Approval pending | Sponsor names the independent reviewer ([row 5](discovery-question-log.md#row-5)) |
| Operations ownership acknowledged | Platform duty role | Runbook rehearsal, which the ops lead asked for before accepting handover (HF-INT-01 Q10), and escalation acknowledgement | Approval pending | Schedule rehearsal once the platform team agrees to operate ([row 9](discovery-question-log.md#row-9)) |
| Recovery rehearsed | Ops lead accepts; the platform duty role rehearses | Approved recovery targets and a restore rehearsal with synthetic data, source replay and a reconciliation report ([row 19](discovery-question-log.md#row-19)); the rollback rehearsal from the last approved eval manifest | Approval pending | Platform team lead (to confirm) books the restore rehearsal ([row 19](discovery-question-log.md#row-19)) |
| Known limitations understood | Sponsor | Sign-off of the [limitations statement](limitations-statement.md), whose ten rows are the terms of the pilot | Approval pending | Sponsor reviews the limitations statement |
| Production use accepted | Ops lead | Written pilot acceptance against the signed thresholds and the baseline (rows [10](discovery-question-log.md#row-10), [11](discovery-question-log.md#row-11)); stage 3 exit evidence met ([staged release](production-readiness-plan.md#staged-release)) | Approval pending | Wait for stage 3 exit |

- Recovery rehearsed is accepted by the ops lead, not the platform team lead, because the platform team lead approves the recovery targets as platform owner ([row 19](discovery-question-log.md#row-19)) and fills the duty role that rehearses, and nobody approves their own work. [*Decision* | *Source*: Module 01, Module 05, Module 07]

## Change log

| Version | Date | Module | Change | Based on | Approval |
|---|---|---|---|---|---|
| 0.1 | 2026-12-07 | 07 | First version: service description, eight-item configuration set with the rollback set, secrets, linked artefacts, responsibilities with backups and coverage, open risks and seven acceptance decisions | Module 07; HF-INT-01 Q10; question log rows [1](discovery-question-log.md#row-1) to [24](discovery-question-log.md#row-24); readiness plan v0.11 | Pending |
| 0.2 | 2026-12-07 | 07 | Linked artefacts: the expansion recommendation added | Module 07; expansion recommendation v0.1 | Pending |
| 0.3 | 2026-12-08 | 07 | Training section added (who is trained and the three skills the course names) with its open risk; runbook link follows the numbered scenario headers | Module 07; runbook v0.2; engineer review | Pending |
| 0.4 | 2026-12-08 | 07 | Excluded actions written as a full sentence; source coverage line reworded; `searchChunks` back in code format | Module 07; engineer review | Pending |
| 0.5 | 2026-12-09 | 07 | Field lines rewritten to start with a verb, including every Linked artefacts line; trust boundaries reworded; labels moved to the end of each line; question log references linked to their rows | Module 07; engineer cold-read review | Pending |
| 0.6 | 2026-12-10 | 07 | Production use accepted needs the stage 3 exit evidence, since stage 4 entry itself needs that acceptance; row 19 risk owner follows the question log; description lines moved below the Summary | Module 07 fresh-clone audit (Exercise 2 step 4); review pass | Pending |
| 0.7 | 2026-12-11 | 07 | Eval manifests are kept in each run's release run record, with its security line; the duty role before the pilot is qualified and switching off names the platform duty role; row 10 is due before stage 2; the row 19 owner matches the question log; the leak-reopening risk names its owners and blocks stage 3 | Readiness plan v0.13; question log; review pass | Pending |
| 0.8 | 2026-12-11 | 07 | Pilot users report a problem to their team's policy contact with the request ID, and the policy contact posts it in the platform incident channel; policy contacts may post there but not read it, and join the training | Module 07; runbook v0.7; review pass | Pending |
| 0.9 | 2026-12-13 | 07 | The ops lead backup risk ([row 23](discovery-question-log.md#row-23)) stops stage 2 if overdue, matching the readiness plan's stage 2 entry | Readiness plan (staged release); review pass | Pending |
