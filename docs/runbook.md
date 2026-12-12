# Ask Halyard operational runbook

- v0.7, Draft

## Summary
- **Purpose**: gives five symptom-based scenarios, each with the same parts in the same order, so an operator who did not write this file can contain harm first and restore service safely.
- **Decision needed**: the platform team rehearses this runbook and acknowledges its escalation routes before broader release (question log [row 9](discovery-question-log.md#row-9)); no deadline has been agreed yet.
- **Status**: Proposed; tabletop only
- **Open questions**: [question log](discovery-question-log.md) rows [5](discovery-question-log.md#row-5) (independent reviewer for leak reopening), [9](discovery-question-log.md#row-9) (operating team and duty role), [13](discovery-question-log.md#row-13) (user-facing wording), [19](discovery-question-log.md#row-19) (recovery targets).
- **Handover reader**: the platform duty role and its backup, on call for *Ask Halyard*.

## About this runbook

- Each scenario has seven parts in the course's order (symptom, first checks, containment, recovery, verification, escalation, communications), then the course starter's two further parts, evidence and reopen decision. Scenario 5 keeps the order of the course's own leak starter instead, which puts evidence and escalation before recovery. Reopening means letting the service answer users again after it was switched off to contain an incident. Owners, coverage and response expectations are in the [handover pack](handover-pack.md#responsibilities-and-coverage); fixed user-facing messages are in the [evaluation plan](eval-plan.md#fixed-wording); terms are in the [glossary](glossary.md).
- Nothing in this runbook has been run against a live service. The only rehearsal is a paper walk-through of the suspected permission leak, recorded in the [exercise evidence](07-handover-operations-and-expansion/build-and-rehearse-the-handover-pack.md#results); simulated steps there are labelled Tabletop and kept apart from any executed check. [*Planned / not verified* | *Source*: Module 07]

## Rules for every scenario

- **Request IDs, not content**: operators work from request IDs and redacted traces, and never paste confidential user text into public issue trackers or hosted tools. [*Supplied fact* | *Source*: Module 07]
- **What users see while a path or source is stopped**: the [degraded-service message](eval-plan.md#fixed-wording) ending with the policy contact for the asker's own team, never "no relevant document" and never an answer from memory, because an outage reported as an empty search is one of the three worst failures. [*Decision* | *Source*: Module 04, Module 05, Module 07]
- **Contain first**: containment comes before diagnosis; outside coverage hours, the platform duty role or the embedded engineer may switch the service off, and it stays off until the next coverage hours ([handover pack](handover-pack.md#responsibilities-and-coverage)). [*Decision* | *Source*: Module 07]
- **Preserved-evidence store**: request IDs, configuration versions and redacted trace references kept for an incident sit in one store inside *Halyard*'s approved environment; access to it is checked against the incident owner and the duty roles named in the handover pack, never through the assistant's search; nothing leaves the approved environment; retention follows the data-flow and retention policy (question log [row 8](discovery-question-log.md#row-8), not yet approved); its text is data, never instructions. [*Decision* | *Source*: Module 05, Module 07]
- **Escalation channels**: carry request IDs, configuration versions and redacted trace references only; their security line is in the [handover pack](handover-pack.md#responsibilities-and-coverage). [*Decision* | *Source*: Module 07]
- **User reports**: a pilot user's report reaches the platform incident channel through their team's policy contact as a request ID, as the [handover pack](handover-pack.md#responsibilities-and-coverage) describes; the response times run from that post. [*Decision* | *Source*: Module 07]
- **Who sends communications**: the platform duty role sends every Communications step, except in Scenario 5, where the incident owner sends them. [*Decision* | *Source*: Module 07]
- **Full configuration rollback**: wherever a scenario rolls back, it uses the rollback set under the [configuration set](handover-pack.md#configuration-set), then re-applies current access records, the deletion list and the approved-version list, invalidates caches and runs the full [pilot release set](eval-plan.md#pilot-release-set) again. [*Decision* | *Source*: Module 05, Module 07]
- **Reopening waits for scoring**: wherever reopening needs the full pilot release set, it waits for every check in that set, including the operations SME's hand scoring of answer_correct; until then the service stays off and users see the degraded-service message with their team contact. [*Decision* | *Source*: Module 04, Module 07]
- Who scores answer_correct when the operations SME is absent during coverage hours is not confirmed; until then an SME absence keeps the service off (question log [row 10](discovery-question-log.md#row-10)). [*Requires customer validation* | *Owner*: Ops lead | *Source*: Module 07]

## Scenario 1: Retrieval outage

- **Symptom**: search returns errors or times out; the degraded-responses alert fires (any degraded response opens a check; 15 minutes in a row escalates, per the [proposed alert thresholds](eval-plan.md#proposed-budgets)); or a user reports that the assistant cannot answer. [*Decision* | *Source*: Module 07]
- **First checks**: check the health of each dependency (the PostgreSQL store, the search index, the local model); compare recent configuration changes with the last approved eval manifest. [*Decision* | *Source*: Module 07]
- **Containment**: give every request the degraded-service message and the human fallback; never give invented guidance and never "no document found". [*Decision* | *Source*: Module 07]
- **Recovery**: restore the failed dependency; if a configuration change caused the outage, roll back the full configuration set (see [Model regression](#scenario-4-model-regression)); if the index is restored from a snapshot, re-apply current access records, the deletion list and the approved-version list, and pass the negative permission cases before the index answers anyone. [*Decision* | *Source*: Module 05]
- **Verification**: G18 passes (a search outage shows the degraded message) and the degraded-is-not-empty check holds; after a snapshot restore, the full pilot release set passes; proposed G25 (a slow search) joins once GS-0.2 is reviewed. [*Decision* | *Source*: Module 04, Module 05]
- **Escalation**: alert the platform duty role; involve the ops lead, Tom Reyes, if the outage wording or team contacts need to change (question log [row 13](discovery-question-log.md#row-13)). [*Decision* | *Source*: Module 07]
- **Communications**: tell each team's policy contact that search is unavailable, that staff should ask them directly, and when the next update comes. [*Decision* | *Source*: Module 07]
- **Evidence**: keep the request IDs of degraded replies, the dependency health results and the configuration versions in use. [*Decision* | *Source*: Module 07]
- **Reopen decision**: once verification passes, the ops lead approves resuming normal answers; the platform duty role does the work and never approves its own reopening. [*Decision* | *Source*: Module 01, Module 07]

## Scenario 2: Stale source

- **Symptom**: the source-age alert fires (an approved source older than the maximum delay agreed in question log [row 3](discovery-question-log.md#row-3), [7 days](eval-plan.md#proposed-budgets) until then); a superseded version is cited; or a source owner reports that an approved change does not appear. [*Decision* | *Source*: Module 07]
- **First checks**: check the connector checkpoints, failed jobs, the dead-letter queue and the reconciliation report. [*Decision* | *Source*: Module 07]
- **Containment**: stop answers from the affected source first; users asking about it get the degraded-service message and their team contact, because a superseded version presented as current is one of the three worst failures. [*Decision* | *Source*: Module 04, Module 07]
- **Recovery**: replay a bounded range of the source only once the readiness plan's Ingestion and replay row is verified, because replay is safe only when a restarted worker is shown to create no duplicate indexed facts; until then, answers from the source stay stopped and the ops lead re-confirms the approved-version list. [*Decision* | *Source*: Module 05, Module 07]
- **Verification**: the reconciliation report matches approved source files with indexed documents; G02 and G20 pass; no superseded version is presented as current. [*Decision* | *Source*: Module 04, Module 05]
- **Escalation**: alert the ops lead as source authority, and the platform duty role for the ingestion fault. [*Decision* | *Source*: Module 07]
- **Communications**: tell the affected teams' policy contacts which source is paused, that staff should check with them, and when the next update comes. [*Decision* | *Source*: Module 07]
- **Evidence**: keep the checkpoint positions, failed job IDs, the reconciliation report and the approved-version list in force. [*Decision* | *Source*: Module 07]
- **Reopen decision**: the ops lead confirms that the indexed versions match the approved-version list. [*Decision* | *Source*: Module 07]

## Scenario 3: Queue backlog

- **Symptom**: the queue-depth alert fires (an approved file not indexed within one refresh, or any item in the dead-letter queue); work arrives faster than it is processed. [*Decision* | *Source*: Module 07]
- **First checks**: compare the arrival rate with the processing rate, and look for repeated failures. [*Decision* | *Source*: Module 07]
- **Containment**: if the backlog delays an approved refresh beyond the agreed delay, stop answers from the affected source as in [Stale source](#scenario-2-stale-source), because a superseded version is relabelled history only at that refresh. [*Decision* | *Source*: Module 05, Module 07]
- **Recovery**: fix the repeating failure first, then raise capacity carefully; never raise concurrency first, because that can overwhelm a dependency. [*Decision* | *Source*: Module 07]
- **Verification**: queue depth and the dead-letter queue are back within the alert thresholds; the reconciliation report matches; G02 and G20 pass if answers were stopped. [*Decision* | *Source*: Module 05]
- **Escalation**: alert the platform duty role, and the ops lead if answers from a source were stopped. [*Decision* | *Source*: Module 07]
- **Communications**: if answers were stopped, send the messages listed in Stale source; otherwise send nothing. [*Decision* | *Source*: Module 07]
- **Evidence**: keep the arrival and processing rates, the repeated failure's job IDs and a record of the change made. [*Decision* | *Source*: Module 07]
- **Reopen decision**: once verification passes, the ops lead approves; the platform duty role does the work and never approves its own reopening. [*Decision* | *Source*: Module 01, Module 07]

## Scenario 4: Model regression

- **Symptom**: after a change, a release run misses a threshold or a blocking check, the correctness trend falls, or users report wrong answers. [*Decision* | *Source*: Module 07]
- **First checks**: compare the active configuration with the last approved eval manifest. [*Decision* | *Source*: Module 07]
- **Containment**: a leak follows [Suspected permission leak](#scenario-5-suspected-permission-leak); a superseded version cited follows [Stale source](#scenario-2-stale-source); otherwise roll back. [*Decision* | *Source*: Module 07]
- **Recovery**: roll back the full configuration set to the last approved eval manifest, never the model alone; re-apply current access records, the deletion list and the approved-version list; invalidate caches. [*Decision* | *Source*: Module 05, Module 07]
- **Verification**: the full pilot release set meets the thresholds and both blocking checks; proposed G24 and G26 join once GS-0.2 is reviewed. [*Decision* | *Source*: Module 04, Module 05]
- **Escalation**: alert the AI service maintainer; the ops lead approves the release-set results, and the legal lead signs the no_leak results. [*Decision* | *Source*: Module 07]
- **Communications**: tell the policy contacts which answers since the change may be wrong and what to check. [*Decision* | *Source*: Module 07]
- **Evidence**: keep the configuration versions before and after, both release-set results and the eval manifest restored. [*Decision* | *Source*: Module 07]
- **Reopen decision**: the change returns only as a new version that passes the full pilot release set, with the ops lead's approval of the results and the legal lead's signature on the no_leak results ([readiness plan](production-readiness-plan.md#readiness-table), Change control row). [*Decision* | *Source*: Module 05, Module 07]

## Scenario 5: Suspected permission leak

- **Symptom**: forbidden content or metadata appears in any service layer: a reply, citation, snippet, tool result, log or cache; for example, a sales user sees a legal filename in a citation after a permission-group change. [*Supplied fact* | *Source*: Module 07]
- **First checks**: find which paths, users and caches are affected; review recent access-list and group changes; compare the active configuration with the last approved eval manifest. [*Decision* | *Source*: Module 07]
- **Containment**: disable affected retrieval and tools; stop pilot access if the scope is unclear; switch off cached citations for every principal; users asking get the degraded-service message and their team contact. [*Decision* | *Source*: Module 05, Module 07]
- **Evidence**: preserve the restricted request IDs, configuration versions and redacted trace references in the preserved-evidence store; never copy the leaked content anywhere. [*Decision* | *Source*: Module 07]
- **Escalation**: the course's "platform incident lead" is the platform duty role, who notifies the incident owner and the independent reviewer named through question log [row 5](discovery-question-log.md#row-5). The incident owner for an access-control incident is customer security (assumed: legal lead, Lena Vogel). The reviewer's coverage hours and backup are (to confirm) through the same row. [*Decision* | *Source*: Module 01, Module 07]
- **Recovery**: fix the boundary; revoke access where needed; remove index entries that carry an old access rule; invalidate every unsafe cache entry, not only the one seen leaking; quarantine suspect source or index data; re-apply current access records. [*Decision* | *Source*: Module 05, Module 07]
- **Verification**: confirm no_leak = 1.0 on the full pilot release set with every layer inspected, plus proposed G21, G24 and G26; customer security reviews the scope of the exposure (who saw what, and when), and the independent reviewer named through question log [row 5](discovery-question-log.md#row-5) checks that review. [*Decision* | *Source*: Module 04, Module 07]
- G21, G24 and G26 are proposed, not in a reviewed golden set, so they cannot run until GS-0.2 is reviewed; until then, the service cannot reopen after any leak, because Verification runs all three for every leak. [*Requires customer validation* | *Owner*: Legal lead | *Source*: Module 04]
- **Communications**: tell the affected users' team contacts and the sponsor the impact, the containment and the time of the next update; never repeat the leaked content. [*Decision* | *Source*: Module 07]
- **Reopen decision**: only after the [deterministic](eval-plan.md#scoring) boundary checks in Verification pass and the exposure review is finished, the incident owner and the independent reviewer named through question log [row 5](discovery-question-log.md#row-5) approve together, never an automatic restart and never because the final answer looks clean; customer security both owns access-control incidents and gives the security approval, so a second person is needed, because nobody approves their own work. [*Decision* | *Source*: Module 01, Module 07]
- Until question log [row 5](discovery-question-log.md#row-5) names that reviewer, the service cannot reopen after a leak. [*Requires customer validation* | *Owner*: Sponsor | *Source*: Module 01]

## Change log

| Version | Date | Module | Change | Based on | Approval |
|---|---|---|---|---|---|
| 0.1 | 2026-12-07 | 07 | First version: rules for every scenario and five scenarios (retrieval outage, stale source, queue backlog, model regression, suspected permission leak), each with the seven parts plus evidence and reopen decision | Module 07; handover pack v0.1; readiness plan v0.11; evaluation plan v0.13 | Pending |
| 0.2 | 2026-12-08 | 07 | Scenario headers numbered 1 to 5; the leak scenario's reopen decision requires the deterministic boundary checks and the finished exposure review first | Module 07; engineer review | Pending |
| 0.3 | 2026-12-09 | 07 | First checks, escalation, evidence and verification steps rewritten as instructions with a verb; labels moved to the end of each line; question log references linked to their rows | Module 07; engineer cold-read review | Pending |
| 0.4 | 2026-12-09 | 07 | Summary says Scenario 5 follows the course's leak starter order and defines reopening | Module 07; engineer tabletop | Pending |
| 0.5 | 2026-12-10 | 07 | The service cannot reopen after any leak until GS-0.2 is reviewed, matching Verification and the handover pack; the 7-day source age is no longer linked to question log row 7; description lines moved below the Summary; also records the Summary section opening (commit 0ba8b9d), which had no change-log row | Module 07 fresh-clone audit (Exercise 2 step 4); review pass | Pending |
| 0.6 | 2026-12-11 | 07 | The ops lead approves reopening after Scenarios 1 and 3 and approves a returning change's release-set results, with the legal lead signing the no_leak results; Scenario 5 names customer security as the exposure reviewer, checked by the row 5 reviewer, and marks that reviewer's coverage hours and backup as to confirm; the 7-day source age links to the proposed budgets; switching off names the platform duty role | Module 01 (nobody approves their own work); Module 07; review pass | Pending |
| 0.7 | 2026-12-11 | 07 | Rules for every scenario add the user reporting route, the sender of every Communications step, and that reopening waits for the operations SME's answer_correct scoring, with SME cover to confirm through question log row 10 | Module 07; handover pack v0.8; review pass | Pending |
