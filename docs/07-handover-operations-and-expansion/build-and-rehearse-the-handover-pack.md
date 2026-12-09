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
7. After engineer review, numbered the runbook scenario headers, required the deterministic boundary checks and the finished exposure review before a leak reopens (runbook v0.2), and added training to the pack (v0.3).
8. After engineer review, replaced the At a glance block in every artefact with a `## Summary` section: the version line reads `- v0.N, Draft`; "Top open rows" became "Open questions" with a link to the question log; "Changed in this version" and the change-log lead line were removed, because the change log holds both; "no date is set" became "no deadline has been agreed yet". No claim changed, so no version changed, except the handover pack (v0.4), whose excluded actions are now one sentence.
9. During the engineer's cold read, moved every evidence label to the end of its line or table cell in the artefacts and evidence Results answers (671 lines; 681 labels before and after), because long labels hid each line's subject. Linked every question log reference to a new row anchor (24 anchors, 683 links), italicised *Ask Halyard* and *Halyard* in body text, added `searchChunks` to the glossary and rewrote the pack's and runbook's field lines with a verb (pack v0.5, runbook v0.3). The check script now requires labels at the end and resolves row anchors.
10. The tabletop of the Ana legal-filename incident follows these commits, once the embedded engineer has read the committed runbook cold after a break (see [Tabletop](#tabletop)).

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
Taken from handover pack v0.5, runbook v0.3, readiness plan v0.11, evaluation plan v0.13, question log v0.15, ADR 0001 v0.8 and role boundaries v0.13.

### Done When items this exercise covers
- **docs/handover-pack.md says "Planned service, tabletop evidence only" and has the configuration set, responsibilities, open risks and acceptance table**: the status line is in the pack's [Summary](../handover-pack.md#summary); see [Configuration set](../handover-pack.md#configuration-set), [Responsibilities and coverage](../handover-pack.md#responsibilities-and-coverage), [Open risks](../handover-pack.md#open-risks) and [Acceptance](../handover-pack.md#acceptance).
- **docs/runbook.md has five scenarios, each with seven parts**: [Retrieval outage](../runbook.md#scenario-1-retrieval-outage), [Stale source](../runbook.md#scenario-2-stale-source), [Queue backlog](../runbook.md#scenario-3-queue-backlog), [Model regression](../runbook.md#scenario-4-model-regression) and [Suspected permission leak](../runbook.md#scenario-5-suspected-permission-leak); each has symptom, first checks, containment, recovery, verification, escalation and communications, plus evidence and reopen decision.
- **The tabletop record states whether it was a peer rehearsal or self-review**: pending; see [Tabletop](#tabletop).

### Counts
~~~text
grep -c '^## ' docs/runbook.md                                  -> 8 (summary, rules, five scenarios, change log)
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
Pending. The embedded engineer reads the committed runbook cold after a break, with a timer, as a self-review. This section will record the elapsed tabletop time, the questions asked, the decisions made, the gaps left open and whether a new operator could act without the embedded engineer.

## Observations
- *Runbook step a new operator is most likely to get wrong*: to be confirmed by the tabletop. Before it, the likeliest is the leak scenario's reopen decision: the final answer looks clean once the cache is cleared, and the course's starter row names "Reopening because the final answer looks clean" as the step to avoid.
- **Module precedence, operational ownership**: module 07 says that if the platform team has not agreed to operate the service, "operational ownership is a release blocker, even when every technical test passes", and its runbook starter speaks of stopping "pilot access". The module 05 readiness line let "a pilot ... run time-boxed by the embedded engineer", and the module 02 question log [row 9](../discovery-question-log.md#row-9) said the same; module 07 wins, so ownership now blocks the pilot.
- **Seven acceptance rows, not six**: the course lists six acceptance decisions, and its "Business acceptance" responsibility belongs to the sponsor ("Signed scope and success review"). Module 01 names the operations lead's acceptance of production use as a separate decision, so it is the seventh row. The readiness plan and ADR had called the ops lead's stage approvals "business acceptance"; they now read "acceptance of production use", so the two terms no longer collide.
- **Recovery rehearsed**: accepted by the ops lead and rehearsed by the platform duty role, because the platform team lead approves the recovery targets as platform owner and fills the duty role, and nobody approves their own work.
- **Two doors**: the course says the HTTP API and the MCP server "are two doors to the same permission boundary", while the memo keeps both out of the first slice. The pack reads the sentence as a rule for any door added later; the business context records the other reading as an open conflict.
- **Numbers without a source**: the coverage hours (Monday to Friday, 09:00 to 17:30) and response expectations (30 minutes, 1 hour, 4 working hours, the next working day) are labelled Assumption, owned by the sponsor; no course source gives them.
- **Leak reopening cannot be tested yet**: none of the frozen negative permission cases (G04 to G09) changes a group or an access rule, and the cases that do (G21, G24 and the new G26) are proposed for GS-0.2. Reopening after such a leak is an open blocker in the pack until GS-0.2 is reviewed.
- **Second approver for reopening**: the course's reopen decision needs the "named incident owner and security approval". Customer security owns access-control incidents and is also the security approver, so the independent reviewer named through question log [row 5](../discovery-question-log.md#row-5) approves with them.
