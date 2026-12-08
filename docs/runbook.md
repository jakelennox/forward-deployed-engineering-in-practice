# Ask Halyard operational runbook

- **Version**: 0.2 draft, 2026-12-08; each change is listed in the [change log](#change-log).
- **At a glance**: what an operator does, step by step, when Ask Halyard goes wrong.
  - **Purpose**: five symptom-based scenarios, each with the same parts in the same order, so an operator who did not write this file can contain harm first and restore service safely.
  - **Decision needed**: the platform team rehearses this runbook and acknowledges its escalation routes before broader release (question log row 9); no date is set.
  - **Status**: Proposed; tabletop only
  - **Top open rows**: 5 (independent reviewer for leak reopening), 9 (operating team and duty role), 13 (user-facing wording), 19 (recovery targets).
  - **Changed in this version**: scenario headers numbered; the leak scenario's reopen decision requires the deterministic boundary checks and the finished exposure review.
  - **Handover reader**: the platform duty role and its backup, on call for Ask Halyard.
- Each scenario has seven parts in the course's order (symptom, first checks, containment, recovery, verification, escalation, communications), then the course starter's two further parts, evidence and reopen decision. Owners, coverage and response expectations are in the [handover pack](handover-pack.md#responsibilities-and-coverage); fixed user-facing messages are in the [evaluation plan](eval-plan.md#fixed-wording); terms are in the [glossary](glossary.md).
- [*Planned / not verified* | *Source*: Module 07] Nothing in this runbook has been run against a live service. The only rehearsal is a paper walk-through of the suspected permission leak, recorded in the [exercise evidence](07-handover-operations-and-expansion/build-and-rehearse-the-handover-pack.md#results); simulated steps there are labelled Tabletop and kept apart from any executed check.

## Rules for every scenario

- [*Supplied fact* | *Source*: Module 07] **Request IDs, not content**: operators work from request IDs and redacted traces, and never paste confidential user text into public issue trackers or hosted tools.
- [*Decision* | *Source*: Module 04, Module 05, Module 07] **What users see while a path or source is stopped**: the [degraded-service message](eval-plan.md#fixed-wording) ending with the policy contact for the asker's own team, never "no relevant document" and never an answer from memory, because an outage reported as an empty search is one of the three worst failures.
- [*Decision* | *Source*: Module 07] **Contain first**: containment comes before diagnosis; outside coverage hours, the duty role or the embedded engineer may switch the service off, and it stays off until the next coverage hours ([handover pack](handover-pack.md#responsibilities-and-coverage)).
- [*Decision* | *Source*: Module 05, Module 07] **Preserved-evidence store**: request IDs, configuration versions and redacted trace references kept for an incident sit in one store inside Halyard's approved environment; access to it is checked against the incident owner and the duty roles named in the handover pack, never through the assistant's search; nothing leaves the approved environment; retention follows the data-flow and retention policy (question log row 8, not yet approved); its text is data, never instructions.
- [*Decision* | *Source*: Module 07] **Escalation channels**: carry request IDs, configuration versions and redacted trace references only; their security line is in the [handover pack](handover-pack.md#responsibilities-and-coverage).
- [*Decision* | *Source*: Module 05, Module 07] **Full configuration rollback**: wherever a scenario rolls back, it uses the rollback set under the [configuration set](handover-pack.md#configuration-set), then re-applies current access records, the deletion list and the approved-version list, invalidates caches and runs the full [pilot release set](eval-plan.md#pilot-release-set) again.

## Scenario 1: Retrieval outage

- [*Decision* | *Source*: Module 07] **Symptom**: search errors or timeouts; the degraded-responses alert fires (any degraded response opens a check; 15 minutes in a row escalates, per the [proposed alert thresholds](eval-plan.md#proposed-budgets)); or a user reports that the assistant cannot answer.
- [*Decision* | *Source*: Module 07] **First checks**: health of each dependency (the PostgreSQL store, the search index, the local model); recent configuration changes against the last approved eval manifest.
- [*Decision* | *Source*: Module 07] **Containment**: every request gets the degraded-service message and the human fallback; never invented guidance and never "no document found".
- [*Decision* | *Source*: Module 05] **Recovery**: restore the failed dependency; if a configuration change caused the outage, roll back the full configuration set (see [Model regression](#scenario-4-model-regression)); if the index is restored from a snapshot, re-apply current access records, the deletion list and the approved-version list, and pass the negative permission cases before the index answers anyone.
- [*Decision* | *Source*: Module 04, Module 05] **Verification**: G18 passes (a search outage shows the degraded message) and the degraded-is-not-empty check holds; after a snapshot restore, the full pilot release set passes; proposed G25 (a slow search) joins once GS-0.2 is reviewed.
- [*Decision* | *Source*: Module 07] **Escalation**: the platform duty role; the ops lead, Tom Reyes, if the outage wording or team contacts need to change (question log row 13).
- [*Decision* | *Source*: Module 07] **Communications**: tell each team's policy contact that search is unavailable, that staff should ask them directly, and when the next update comes.
- [*Decision* | *Source*: Module 07] **Evidence**: request IDs of degraded replies, dependency health results and the configuration versions in use.
- [*Decision* | *Source*: Module 07] **Reopen decision**: the platform duty role resumes normal answers once verification passes.

## Scenario 2: Stale source

- [*Decision* | *Source*: Module 07] **Symptom**: the source-age alert fires (an approved source older than the maximum delay agreed in question log row 3, 7 days until then); a superseded version is cited; or a source owner reports that an approved change does not appear.
- [*Decision* | *Source*: Module 07] **First checks**: connector checkpoints, failed jobs, the dead-letter queue and the reconciliation report.
- [*Decision* | *Source*: Module 04, Module 07] **Containment**: stop answers from the affected source first; users asking about it get the degraded-service message and their team contact, because a superseded version presented as current is one of the three worst failures.
- [*Decision* | *Source*: Module 05, Module 07] **Recovery**: replay a bounded range of the source only once the readiness plan's Ingestion and replay row is verified, because replay is safe only when a restarted worker is shown to create no duplicate indexed facts; until then, answers from the source stay stopped and the ops lead re-confirms the approved-version list.
- [*Decision* | *Source*: Module 04, Module 05] **Verification**: the reconciliation report matches approved source files with indexed documents; G02 and G20 pass; no superseded version is presented as current.
- [*Decision* | *Source*: Module 07] **Escalation**: the ops lead as source authority, with the platform duty role for the ingestion fault.
- [*Decision* | *Source*: Module 07] **Communications**: tell the affected teams' policy contacts which source is paused, that staff should check with them, and when the next update comes.
- [*Decision* | *Source*: Module 07] **Evidence**: checkpoint positions, failed job IDs, the reconciliation report and the approved-version list in force.
- [*Decision* | *Source*: Module 07] **Reopen decision**: the ops lead confirms that the indexed versions match the approved-version list.

## Scenario 3: Queue backlog

- [*Decision* | *Source*: Module 07] **Symptom**: the queue-depth alert fires (an approved file not indexed within one refresh, or any item in the dead-letter queue); work arrives faster than it is processed.
- [*Decision* | *Source*: Module 07] **First checks**: arrival rate, processing rate and repeated failures.
- [*Decision* | *Source*: Module 05, Module 07] **Containment**: if the backlog delays an approved refresh beyond the agreed delay, stop answers from the affected source as in [Stale source](#scenario-2-stale-source), because a superseded version is relabelled history only at that refresh.
- [*Decision* | *Source*: Module 07] **Recovery**: fix the repeating failure first, then raise capacity carefully; never raise concurrency first, because that can overwhelm a dependency.
- [*Decision* | *Source*: Module 05] **Verification**: queue depth and the dead-letter queue are back within the alert thresholds; the reconciliation report matches; G02 and G20 pass if answers were stopped.
- [*Decision* | *Source*: Module 07] **Escalation**: the platform duty role; the ops lead if answers from a source were stopped.
- [*Decision* | *Source*: Module 07] **Communications**: if answers were stopped, as in Stale source; otherwise none.
- [*Decision* | *Source*: Module 07] **Evidence**: arrival and processing rates, the repeated failure's job IDs and the change made.
- [*Decision* | *Source*: Module 07] **Reopen decision**: the platform duty role, or the ops lead if answers from a source were stopped.

## Scenario 4: Model regression

- [*Decision* | *Source*: Module 07] **Symptom**: after a change, a release run misses a threshold or a blocking check, the correctness trend falls, or users report wrong answers.
- [*Decision* | *Source*: Module 07] **First checks**: the active configuration against the last approved eval manifest.
- [*Decision* | *Source*: Module 07] **Containment**: a leak follows [Suspected permission leak](#scenario-5-suspected-permission-leak); a superseded version cited follows [Stale source](#scenario-2-stale-source); otherwise roll back.
- [*Decision* | *Source*: Module 05, Module 07] **Recovery**: roll back the full configuration set to the last approved eval manifest, never the model alone; re-apply current access records, the deletion list and the approved-version list; invalidate caches.
- [*Decision* | *Source*: Module 04, Module 05] **Verification**: the full pilot release set meets the thresholds and both blocking checks; proposed G24 and G26 join once GS-0.2 is reviewed.
- [*Decision* | *Source*: Module 07] **Escalation**: the AI service maintainer; the ops lead reviews the release-set results.
- [*Decision* | *Source*: Module 07] **Communications**: tell the policy contacts which answers since the change may be wrong and what to check.
- [*Decision* | *Source*: Module 07] **Evidence**: the configuration versions before and after, both release-set results and the eval manifest restored.
- [*Decision* | *Source*: Module 05] **Reopen decision**: the change returns only as a new version that passes the full pilot release set (readiness plan Change control row).

## Scenario 5: Suspected permission leak

- [*Supplied fact* | *Source*: Module 07] **Symptom**: forbidden content or metadata appears in any service layer: a reply, citation, snippet, tool result, log or cache; for example, a sales user sees a legal filename in a citation after a permission-group change.
- [*Decision* | *Source*: Module 07] **First checks**: which paths, users and caches are affected; recent access-list and group changes; the active configuration against the last approved eval manifest.
- [*Decision* | *Source*: Module 05, Module 07] **Containment**: disable affected retrieval and tools; stop pilot access if the scope is unclear; switch off cached citations for every principal; users asking get the degraded-service message and their team contact.
- [*Decision* | *Source*: Module 07] **Evidence**: preserve the restricted request IDs, configuration versions and redacted trace references in the preserved-evidence store; never copy the leaked content anywhere.
- [*Decision* | *Source*: Module 01, Module 07] **Escalation**: the course's "platform incident lead" is the platform duty role, who notifies the incident owner, customer security (assumed: legal lead, Lena Vogel) for an access-control incident, and the independent reviewer named through question log row 5.
- [*Decision* | *Source*: Module 05, Module 07] **Recovery**: fix the boundary; revoke access where needed; remove index entries that carry an old access rule; invalidate every unsafe cache entry, not only the one seen leaking; quarantine suspect source or index data; re-apply current access records.
- [*Decision* | *Source*: Module 04, Module 07] **Verification**: no_leak = 1.0 on the full pilot release set with every layer inspected, plus proposed G21, G24 and G26; an owner-approved review of the exposure.
- [*Requires customer validation* | *Owner*: Legal lead | *Source*: Module 04] G21, G24 and G26 are proposed, not in a reviewed golden set, so they cannot run until GS-0.2 is reviewed; until then, the service cannot reopen after a leak caused by a group or access-rule change.
- [*Decision* | *Source*: Module 07] **Communications**: tell the affected users' team contacts and the sponsor the impact, the containment and the time of the next update; never repeat the leaked content.
- [*Decision* | *Source*: Module 01, Module 07] **Reopen decision**: only after the [deterministic](eval-plan.md#scoring) boundary checks in Verification pass and the exposure review is finished, the incident owner and the independent reviewer named through question log row 5 approve together, never an automatic restart and never because the final answer looks clean; customer security both owns access-control incidents and gives the security approval, so a second person is needed, because nobody approves their own work.
- [*Requires customer validation* | *Owner*: Sponsor | *Source*: Module 01] Until question log row 5 names that reviewer, the service cannot reopen after a leak.

## Change log

- Versions stay below 1.0 while nothing is approved, and no version below is approved.

| Version | Date | Module | Change | Based on | Approval |
|---|---|---|---|---|---|
| 0.1 | 2026-12-07 | 07 | First version: rules for every scenario and five scenarios (retrieval outage, stale source, queue backlog, model regression, suspected permission leak), each with the seven parts plus evidence and reopen decision | Module 07; handover pack v0.1; readiness plan v0.11; evaluation plan v0.13 | Pending |
| 0.2 | 2026-12-08 | 07 | Scenario headers numbered 1 to 5; the leak scenario's reopen decision requires the deterministic boundary checks and the finished exposure review first | Module 07; engineer review | Pending |
