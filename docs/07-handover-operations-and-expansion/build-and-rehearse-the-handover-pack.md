# Build and rehearse the handover pack

## Goal
Write a handover pack and a runbook that let a receiving team operate *Ask Halyard* without the embedded engineer: the planned service, its configuration set, owners with backups and coverage, open risks and separate acceptance decisions, plus five symptom-based incident scenarios. Then rehearse the supplied permission-change incident on paper and record what an operator could and could not do from the runbook alone.

## Steps taken
1. Added the module's ten key terms to the [glossary](../glossary.md), the handover facts and an open conflict to the [business context](../business-context.md) (v0.11), and module 07 to the [evidence labels](../evidence-labels.md) "Label every line" rule, in commit 32f7f9f (see [Reference document changes](#reference-document-changes)).
2. In the same commit, removed the one-row-per-commit sentence from the change-log lead line of twelve artefacts; editing the change log alone is not a version, so no version changed.
3. Created the [handover pack](../handover-pack.md) from the course starter: service description, the eight configuration items with the rollback line below the table, secrets, linked artefacts, responsibilities with coverage, open risks and the acceptance table.
4. Created the [runbook](../runbook.md) from the course starter: rules for every scenario and five scenarios, each with the seven parts in the course's order, plus the starter's evidence and reopen decision.
5. Revised five earlier artefacts where module 07 content contradicts or extends them (see [Earlier-module revisions](#earlier-module-revisions)).
6. Added the module 07 row to the README review index and updated the five changed versions there.
7. After the embedded engineer's review, numbered the runbook scenario headers, required the deterministic boundary checks and the finished exposure review before a leak reopens (runbook v0.2), and added training to the pack (v0.3).
8. After the embedded engineer's review, replaced the At a glance block in every artefact with a `## Summary` section: the version line reads `- v0.N, Draft`; "Top open rows" became "Open questions" with a link to the question log; "Changed in this version" and the change-log lead line were removed, because the change log holds both; "no date is set" became "no deadline has been agreed yet". No claim changed, so no version changed, except the handover pack (v0.4), whose excluded actions are now one sentence.
9. During the embedded engineer's cold read, moved every evidence label to the end of its line or table cell in the artefacts and evidence Results answers (671 lines; 681 labels before and after), because long labels hid each line's subject. Linked every question log reference to a new row anchor (24 anchors, 683 links), italicised *Ask Halyard* and *Halyard* in body text, added `searchChunks` to the glossary and rewrote the pack's and runbook's field lines with a verb (pack v0.5, runbook v0.3). The check script now requires labels at the end and resolves row anchors.
10. Ran the Ana legal-filename tabletop as a self-review and recorded it in [Tabletop](#tabletop), with every gap found in the module in [Gaps found in module 07](#gaps-found-in-module-07); then defined reopening and corrected the runbook Summary's part order (runbook v0.4).
11. Before the tag, updated the version mentions in Results and Tabletop, re-ran the counts and recorded two items met differently from the course wording (see [Observations](#observations)).

## Commands
~~~bash
git rev-parse main origin/main module-06
git switch -c 07-handover-operations-and-expansion
grep -c '^## ' docs/runbook.md
grep -c '\*\*Symptom\*\*' docs/runbook.md
grep -c 'Planned service, tabletop evidence only' docs/handover-pack.md
export HALYARD_OWNER_NAME="$(git config user.name)"
python3 -I docs/checks/halyard_checks.py . --module 7 --owner-name "$HALYARD_OWNER_NAME"
for f in docs/[0-9][0-9]-*/*.md; do
  for h in "## Goal" "## Steps taken" "## Commands" "## Results" "## Observations"; do
    grep -q "^$h" "$f" || echo "$f is missing: $h"
  done
done
gitleaks git --redact -v .
gitleaks dir --redact .
~~~

## Results
Taken from handover pack v0.5, runbook v0.4, readiness plan v0.11, evaluation plan v0.13, question log v0.15, ADR 0001 v0.8 and role boundaries v0.13; the counts were re-run before the tag on handover pack v0.9 and runbook v0.7.

### Done When items this exercise covers
- **docs/handover-pack.md says "Planned service, tabletop evidence only" and has the configuration set, responsibilities, open risks and acceptance table**: the status line is in the pack's [Summary](../handover-pack.md#summary); see [Configuration set](../handover-pack.md#configuration-set), [Responsibilities and coverage](../handover-pack.md#responsibilities-and-coverage), [Open risks](../handover-pack.md#open-risks) and [Acceptance](../handover-pack.md#acceptance).
- **docs/runbook.md has five scenarios, each with seven parts**: [Retrieval outage](../runbook.md#scenario-1-retrieval-outage), [Stale source](../runbook.md#scenario-2-stale-source), [Queue backlog](../runbook.md#scenario-3-queue-backlog), [Model regression](../runbook.md#scenario-4-model-regression) and [Suspected permission leak](../runbook.md#scenario-5-suspected-permission-leak); each has symptom, first checks, containment, recovery, verification, escalation and communications, plus evidence and reopen decision.
- **The tabletop record states whether it was a peer rehearsal or self-review**: self-review; see [Tabletop](#tabletop).

### Counts
~~~text
grep -c '^## ' docs/runbook.md                                  -> 9 (summary, about this runbook, rules, five scenarios, change log)
grep -c '\*\*Symptom\*\*' docs/runbook.md                       -> 5
grep -c 'Planned service, tabletop evidence only' docs/handover-pack.md -> 1
check script --module 7                                          -> 0 fail, 0 warn
heading loop                                                     -> prints nothing
gitleaks git and gitleaks dir                                    -> no leaks found
~~~

### Reference document changes
- **Glossary**: Handover, Runbook, Duty role, Containment, Quarantine, Cache invalidation, Connector checkpoint, Queue backlog, Model regression and Eval manifest, verbatim from the course.
- **Business context v0.11**: first policy pilot; two doors to one permission boundary; the eight-item configuration set; operators and confidential text; operational ownership as a release blocker; the separate acceptance decisions; leak reopening; expansion; shipment changes; an open conflict on whether the two doors are in the first pilot.
- **Evidence labels**: "modules 02 to 07 repeat". No label was added, renamed or changed.

### Earlier-module revisions
- **Production readiness plan v0.11**: the Ownership row now reads "No-go for pilot", and its evidence names the coverage hours, with the runbook rehearsal left to stage 4 entry; stage 3 entry needs the platform team's agreement, a duty role with a backup and pilot access limited to coverage hours; stage 4 entry needs coverage matching service hours; the Observability duty role is the embedded engineer until stage 3, with shadow evaluation only while that engineer is on duty; the restore re-applies the approved-version list; the Freshness row cites proposed G26 for a narrowed access rule; stage approvals read "acceptance of production use"; concentration lines for the ops lead and the platform team lead.
- **Question log v0.15**: [row 9](../discovery-question-log.md#row-9)'s outcome if unanswered is no pilot; rows [22](../discovery-question-log.md#row-22) (secrets), [23](../discovery-question-log.md#row-23) (ops lead backup) and [24](../discovery-question-log.md#row-24) (platform team lead backup).
- **ADR 0001 v0.8**: the platform team's agreement is on the path to the pilot and any broader release; stage approvals read "acceptance of production use".
- **Role boundaries v0.13**: the acceptance row is "Acceptance (production use)"; the owner vocabulary adds platform duty role, AI service maintainer and four backup roles.
- **Evaluation plan v0.13**: proposed G26, a document whose access rule is narrowed, joins G21 to G25 for GS-0.2.

### Tabletop
- *Method*: self-review. No peer was available, so the embedded engineer read the committed pack and runbook cold after a break, as the course allows. The course calls this weaker evidence, so the receiving team's rehearsal stays an open risk in the [handover pack](../handover-pack.md#open-risks).
- *Scenario*: Ana reports seeing a legal filename in a citation after a permission-group change.
- *Elapsed tabletop time*: 9 minutes. This was the final, uninterrupted read of handover pack v0.5 and runbook v0.3, from the pack's Summary to naming who reopens the service and after which tests. Earlier partial reads of pack v0.3 and v0.4 raised the questions below and led to 2 revisions (commits 0ba8b9d and bef52c0). Tabletop time is not real incident response time and is not an approved service-level objective.
- *Versions since the read*: the pack is now v0.9 and the runbook v0.7, and each change log lists what changed. Runbook v0.6 makes the ops lead approve reopening after Scenarios 1 and 3 and names customer security as the Scenario 5 exposure reviewer. Runbook v0.7 adds how users report, who sends each message and that reopening waits for every check to be scored; Scenario 5 reopens on the deterministic no_leak checks, so the five decisions below still match it.
- *Path followed*: pack Summary, Service description, Configuration set and Responsibilities and coverage; a skim of Training, Open risks and Acceptance; then the runbook's Summary, Rules for every scenario and [Scenario 5: Suspected permission leak](../runbook.md#scenario-5-suspected-permission-leak).
- *Questions asked* (15):
  1. Decision needed: what does "no date is set" mean?
  2. What is a "Top open row"? The name does not say what a row is.
  3. Is "Changed in this version" the same as the latest change-log row?
  4. Excluded actions is hard to read without context; can it be a plain sentence?
  5. Purpose: what does "planned" add in "describes the planned service"?
  6. Should *Ask Halyard* be in italics?
  7. Should every question log reference link straight to its question?
  8. What does "never a typed header (row 4)" mean?
  9. Who decided to use `searchChunks`?
  10. Can the labels move to the end of each line, since long labels hide the subject?
  11. Can field lines use a verb, for example "Engagement charter: defines scope"?
  12. Is there a time limit for the cold read?
  13. Why do the question log row links not jump to the row in VS Code preview?
  14. What is the exact order of sections to read to find the information needed?
  15. What does "reopening" mean?
- *Decisions made*, one for each step the course names, each matching the runbook:
  1. Contain the affected paths: disable the affected retrieval and tools, and switch off cached citations for every principal. [*Tabletop* | *Source*: Module 07]
  2. Preserve restricted evidence: keep the request IDs and redacted trace references in the preserved-evidence store, and never copy the leaked content. [*Tabletop* | *Source*: Module 07]
  3. Check cache invalidation and group refresh: review the recent group change, invalidate every unsafe cache entry and re-apply the current access records. [*Tabletop* | *Source*: Module 07]
  4. Assign security and legal review: escalate to customer security (assumed: legal lead), the incident owner and the independent reviewer named through question log [row 5](../discovery-question-log.md#row-5). [*Tabletop* | *Source*: Module 07]
  5. State which tests permit reopening: no_leak = 1.0 on the full pilot release set with every layer inspected, plus proposed G21, G24 and G26, and a finished exposure review. [*Tabletop* | *Source*: Module 07]
- *Reopening authority*: the incident owner, customer security (assumed: legal lead), and the independent reviewer named through question log [row 5](../discovery-question-log.md#row-5) approve together, never one of them alone. [*Tabletop* | *Source*: Module 01, Module 07]
- *Gaps*: listed with the rest of the module's gaps in [Gaps found in module 07](#gaps-found-in-module-07).
- *Could a new operator act without the embedded engineer?* Yes for containment, evidence, escalation and recovery. No for reopening, because the independent reviewer is not named (question log [row 5](../discovery-question-log.md#row-5)) and G21, G24 and G26 cannot run until GS-0.2 is reviewed.

### Gaps found in module 07
Every gap the embedded engineer found during module 07, in the order found, with its status. Items 1 to 4 came from checks before the tabletop; items 5 to 19 came from the cold read; items 20 to 22 are blockers the tabletop confirmed.

1. *Training*: the pack did not cover training for the people who receive alerts or approve content. Resolved: Training section and risk row added (ed1b398).
2. *Deterministic return*: the leak scenario's reopen decision did not require the deterministic boundary checks and the finished exposure review first. Resolved: runbook v0.2 (ed1b398).
3. *Change logs*: the lead line explained "one row per commit", which no module asks for. Resolved: removed from 12 artefacts (32f7f9f) and from the README (471adcb).
4. *Scenario count*: the runbook scenario headers were not numbered. Resolved: "Scenario 1:" to "Scenario 5:" headers (ed1b398).
5. *Start point*: the first instruction started the read at the leak scenario, which skipped the configuration and the owners. Resolved: the read starts at the top of the pack.
6. *"no date is set"*: the meaning was unclear. Resolved: "no deadline has been agreed yet" (0ba8b9d).
7. *"Top open rows"*: the name did not say what a row is. Resolved: renamed "Open questions" with a link to the question log (0ba8b9d).
8. *"Changed in this version"*: it repeated the latest change-log row. Resolved: removed from every artefact (0ba8b9d).
9. *Excluded actions*: hard to read without context. Resolved: rewritten as a full sentence (0ba8b9d).
10. *Top section*: the "At a glance" block had no clear heading. Resolved: every artefact opens with a Summary section (0ba8b9d); the canvas uses a bold Summary line instead, because module 02 asks for eight sections (canvas v0.13).
11. *Names*: *Ask Halyard* and *Halyard* were hard to tell apart. Resolved: both in italics in body text (bef52c0).
12. *Question log references*: "row N" had no link. Resolved: 24 row anchors and 683 links (bef52c0).
13. *"never a typed header"*: unclear. Resolved: reworded as a free-text header entry, with a verb (bef52c0).
14. *`searchChunks`*: nothing said who chose the name. Resolved: glossary row naming module 05 as its source (bef52c0).
15. *Labels*: long labels at the start of a line hid the subject. Resolved: every label moved to the end of its line or table cell (bef52c0).
16. *Field lines without a verb*: lines read as noun lists. Resolved: pack and runbook rewritten (bef52c0); field lines in the other files given a verb in the Exercise 2 audit (214512a).
17. *Row links in VS Code*: the links do not jump to the row in VS Code preview, which resolves only heading anchors. Resolved on GitHub, where every question log row link jumps to its row (Exercise 3 fresh-clone read); VS Code preview still does not jump.
18. *"Reopen"*: not defined, and the glossary uses "reopens" for a decision. Resolved: defined in the runbook Summary and the glossary (runbook v0.4).
19. *Runbook part order*: the Summary said every scenario follows the course's seven-part order, but Scenario 5 follows the course's leak starter. Resolved: the Summary says so (runbook v0.4).
20. *Independent reviewer*: the service cannot reopen after a leak until question log [row 5](../discovery-question-log.md#row-5) names the reviewer. Open.
21. *Leak tests*: G21, G24 and G26 cannot run until golden set GS-0.2 is reviewed, so the leak scenario's verification cannot finish. Open; recorded as a risk in the pack.
22. *Self-review only*: the course counts a self-review as weaker evidence than a peer rehearsal. Open: the receiving team rehearses the runbook before stage 4.

Gaps found by the pre-tag reviews are listed in the [Exercise 3 evidence](prepare-and-submit-your-course-repository.md#results).

## Observations
- *Runbook step a new operator is most likely to get wrong*: the leak scenario's reopen decision, confirmed by the tabletop. Once the cache is cleared, the final answer looks clean, and the course's starter row names "Reopening because the final answer looks clean" as the step to avoid. Runbook v0.2 requires the deterministic boundary checks and the finished exposure review before anyone reopens the service.
- **Module precedence, operational ownership**: module 07 says that if the platform team has not agreed to operate the service, "operational ownership is a release blocker, even when every technical test passes", and its runbook starter speaks of stopping "pilot access". The module 05 readiness line let "a pilot ... run time-boxed by the embedded engineer", and the module 02 question log [row 9](../discovery-question-log.md#row-9) said the same; module 07 wins, so ownership now blocks the pilot.
- **Seven acceptance rows, not six**: the course lists six acceptance decisions, and its "Business acceptance" responsibility belongs to the sponsor ("Signed scope and success review"). Module 01 names the operations lead's acceptance of production use as a separate decision, so it is the seventh row. The readiness plan and ADR had called the ops lead's stage approvals "business acceptance"; they now read "acceptance of production use", so the two terms no longer collide.
- **Recovery rehearsed**: accepted by the ops lead and rehearsed by the platform duty role, because the platform team lead approves the recovery targets as platform owner and fills the duty role, and nobody approves their own work.
- **Two doors**: the course says the HTTP API and the MCP server "are two doors to the same permission boundary", while the memo keeps both out of the first slice. The pack reads the sentence as a rule for any door added later; the business context records the other reading as an open conflict.
- **Numbers without a source**: the coverage hours (Monday to Friday, 09:00 to 17:30) and response expectations (30 minutes, 1 hour, 4 working hours, the next working day) are labelled Assumption, owned by the sponsor; no course source gives them.
- **Leak reopening cannot be tested yet**: none of the frozen negative permission cases (G04 to G09) changes a group or an access rule, and the cases that do (G21, G24 and the new G26) are proposed for GS-0.2. Reopening after such a leak is an open blocker in the pack until GS-0.2 is reviewed.
- **Due points, not due dates**: the course asks each open item for a "due date". No date is agreed with *Halyard*, so each item's due point is the release stage it must be closed before, and the pack says so; an invented date would claim an agreement that did not happen.
- **Permission mapping kept current in a rollback**: the course's model regression row says "Roll back the full configuration set". The pack rolls back every other item of the configuration set but re-applies *Halyard*'s current access records, deletion list and approved-version list, because an older mapping would restore revoked access (a permission leak) and an older version list would make a superseded policy current again (an obsolete answer). The model regression scenario still rolls back the model, prompt, embeddings and index together, which is the step the course warns about.
- **Second approver for reopening**: the course's reopen decision needs the "named incident owner and security approval". Customer security owns access-control incidents and is also the security approver, so the independent reviewer named through question log [row 5](../discovery-question-log.md#row-5) approves with them.
