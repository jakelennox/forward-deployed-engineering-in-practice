# Recommend evidence-led expansion

## Goal
Compare candidate slices for the work after the first policy pilot, assuming no new access approvals, and recommend one with a hypothesis, source owner, timebox, acceptance gates and stop rule. Then index the fourteen engagement documents in the README and audit them from a fresh clone for contradictions in the first slice, the owners, the four thresholds and what is still pending approval.

## Steps taken
1. Created the [expansion recommendation](../expansion-recommendation.md) from the course's comparison starter: the four course candidates plus shipment changes, each judged on user value, evidence readiness, permission complexity, operating cost and reversibility.
2. Recommended more approved ops policies, with the hypothesis, source owner, timebox, acceptance gates, file-level access check, security line and stop rule, and linked the recommendation to the original user problem and the pilot's current blockers.
3. Added the expansion recommendation to the README review index, so the index links all fourteen documents, and added a link to each module's evidence folder.
4. Linked the recommendation from the [handover pack](../handover-pack.md#linked-artefacts) (v0.2).
5. Cloned the pushed branch at e4d0034 into an empty directory (`../fdeip-review-clone`) and read the fourteen documents in review-index order, checking the first slice, the owners, the four thresholds and what is still pending approval, including who approves reopening after an incident.
6. Checked the same fourteen documents and the business context against the current CLAUDE.md writing rules: a verb in every field line, labels at the end of the line or cell, question log links, names in italics and the Summary section layout.
7. Fixed each contradiction in the document that was wrong, using the module precedence rule and the fact-home rule, and fixed the rule breaches; each changed artefact has a change-log row (see [Audit](#audit)).
8. After the module's independent reviews, moved the first pilot's matched-task result and the named owner for each added policy from the stop rule into start conditions, so the stop rule keeps only conditions a result during the timebox can trigger, and named who approves the acceptance gate results (expansion recommendation v0.4).

## Commands
~~~bash
grep -c '^| ' docs/expansion-recommendation.md
grep -c 'expansion-recommendation' README.md docs/handover-pack.md
export HALYARD_OWNER_NAME="$(git config user.name)"
python3 -I docs/checks/halyard_checks.py . --module 7 --owner-name "$HALYARD_OWNER_NAME"
for f in docs/[0-9][0-9]-*/*.md; do
  for h in "## Goal" "## Steps taken" "## Commands" "## Results" "## Observations"; do
    grep -q "^$h" "$f" || echo "$f is missing: $h"
  done
done
gitleaks git --redact -v .
gitleaks dir --redact .
# fresh-clone audit (run in the clone)
git -C ../fdeip-review-clone log --oneline -1
grep -cF -- "stage 4 entry conditions met" docs/handover-pack.md
grep -cF -- "the ops lead's written pilot acceptance" docs/production-readiness-plan.md
git log --format='%h %s' module-06..HEAD -- docs/engagement-charter.md
~~~

## Results
Taken from expansion recommendation v0.1, handover pack v0.2 and the README review index; the audit was taken from the clone at e4d0034, and its fixes produced the versions listed under [Audit](#audit). Step 8 produced expansion recommendation v0.4. The command output below was re-run on 2026-12-11, on expansion recommendation v0.4 and handover pack v0.7.

### Command output
~~~text
$ grep -c '^| ' docs/expansion-recommendation.md
11
$ grep -c 'expansion-recommendation' README.md docs/handover-pack.md
README.md:1
docs/handover-pack.md:1
$ git -C ../fdeip-review-clone log --oneline -1
db23226 07-handover-operations-and-expansion: prepare the README, .gitignore and submission checks
$ grep -cF -- "stage 4 entry conditions met" docs/handover-pack.md
0
$ grep -cF -- "the ops lead's written pilot acceptance" docs/production-readiness-plan.md
1
$ git log --format='%h %s' module-06..HEAD -- docs/engagement-charter.md
07f4130 07-handover-operations-and-expansion: record the fresh-clone read and fix the candidate slices
214512a 07-handover-operations-and-expansion: resolve the fresh-clone audit contradictions and rule breaches
bef52c0 07-handover-operations-and-expansion: labels at line end, question log row links, verb field lines
0ba8b9d 07-handover-operations-and-expansion: open every artefact with a Summary section
32f7f9f 07-handover-operations-and-expansion: add module 07 terms, handover facts and reference updates
~~~
- The clone now shows db23226, because it was pulled to `main` in Exercise 3; the audit itself read e4d0034. "stage 4 entry conditions met" returns 0 because fix C7 removed it. The check script and heading loop results are in the [Exercise 3 evidence](prepare-and-submit-your-course-repository.md#results).

### Done When items this exercise covers
- **docs/expansion-recommendation.md compares at least three slices and recommends one with a stop rule**: the four course candidates plus shipment changes in [Comparison](../expansion-recommendation.md#comparison); the stop rule is in [Recommendation](../expansion-recommendation.md#recommendation).
- **README.md links every document and every module folder and tag**: the review index links the fourteen documents and the seven evidence folders; the module-07 tag link resolves only after the tag.

### Recommendation
- **Rejected**: rate-card lookup, read-only CRM tools and ticket summarisation each need an access approval the files do not have (question log rows [6](../discovery-question-log.md#row-6), [7](../discovery-question-log.md#row-7), [15](../discovery-question-log.md#row-15) and [16](../discovery-question-log.md#row-16)), so the course's "Assume no new access approvals" rules them out for now.
- **Not a candidate**: shipment changes, a separate high-risk workflow ([row 14](../discovery-question-log.md#row-14)).
- **Recommended**: more approved ops policies, owned by the ops lead as source authority with one named owner per policy ([row 2](../discovery-question-log.md#row-2)), gated by the pilot's four thresholds and both blocking checks, with new cases proposed for GS-0.3.

### Audit
- Fresh clone at e4d0034, fourteen documents read in review-index order; nine contradictions found and fixed. Each quoted phrase was checked to occur once in its file with `grep -cF`. [*Decision* | *Source*: Module 07]
- **C1, no-answer reply**: the [decomposition memo](../decomposition-memo.md) said "ask the ops lead" and "cannot answer, ask the owner", while the [evaluation plan](../eval-plan.md#fixed-wording) ends every abstention with the asker's team contact; the memo was wrong (the evaluation plan is the home for fixed wording) and now links the fixed wording (memo v0.9). [*Decision* | *Source*: Module 06, Module 07]
- **C2, legal-question reply**: the [limitations statement](../limitations-statement.md) said "The reply points to the legal team", a referral the evaluation plan forbids for G04 and G05; it now names the user's team contact (limitations v0.7). [*Decision* | *Source*: Module 06, Module 07]
- **C3, first slice**: the handover pack, limitations statement and expansion recommendation keep the pilot to the handling SOP, while the data inventory, canvas and question log [row 2](../discovery-question-log.md#row-2) let other SOPs join the pilot as owners are named; module 07 lists more approved ops policies as an expansion candidate, so the inventory (the home for slice scope), the canvas and row 2 now say other policies are a later slice (inventory v0.8, canvas v0.12, question log v0.16). The charter's matching line was found later, in the Exercise 3 read, and fixed there (charter v0.15). [*Decision* | *Source*: Module 07]
- **C4, reopening after a leak**: the [runbook](../runbook.md#scenario-5-suspected-permission-leak) needs the incident owner and the independent reviewer named through [row 5](../discovery-question-log.md#row-5) together, while the charter and the readiness plan's tabletop let customer security, or the legal lead, sign off alone; the role boundaries Incident response row now records both approvers, and the charter and tabletop follow it (role boundaries v0.14, charter v0.14, readiness plan v0.12). [*Decision* | *Source*: Module 01, Module 07]
- **C5, which leaks wait for GS-0.2**: the runbook's Verification runs proposed G21, G24 and G26 for every leak, but the next line blocked reopening only after a group or access-rule change, and the handover pack blocks it after any leak; the runbook line now says any leak (runbook v0.5). [*Decision* | *Source*: Module 07]
- **C6, service incidents**: the role boundaries made the ops lead accountable for service incidents, while the runbook lets the platform duty role reopen after an outage or backlog; the Incident response row now names the ops lead until the platform team agrees to operate ([row 9](../discovery-question-log.md#row-9)), then the platform duty role (role boundaries v0.14). [*Decision* | *Source*: Module 01, Module 07]
- **C7, circular gate**: the handover pack's Production use accepted row needed "stage 4 entry conditions met", and stage 4 entry needs that acceptance, so no system could pass; the row now needs the stage 3 exit evidence (handover pack v0.6). [*Decision* | *Source*: Module 05, Module 07]
- **C8, owner strings**: the canvas, memo and readiness plan named the legal lead as owner of [row 4](../discovery-question-log.md#row-4), whose owner is customer security (assumed: legal lead); the canvas named the sponsor for rows [2](../discovery-question-log.md#row-2) and [6](../discovery-question-log.md#row-6); the handover pack named the platform team lead for [row 19](../discovery-question-log.md#row-19), which the sponsor owns; each now follows the question log row. [*Decision* | *Source*: Module 05, Module 07]
- **C9, proposed cases**: the evaluation plan's weak-gate line said "G21 to G24" while the plan proposes G21 to G26; it now says G21 to G26 (evaluation plan v0.14). [*Decision* | *Source*: Module 07]
- **Thresholds**: no contradiction; the four values match in the charter, canvas, evaluation plan, ADR and expansion recommendation, and the pilot release set denominators (16, 5, 16 and 9) match the readiness plan's stage 1 exit; answer_correct later moved from 9 to 8, when G06's answer score became n/a (evaluation plan v0.15). [*Decision* | *Source*: Module 04, Module 05]
- **Pending approval**: every artefact's approvals are still pending, and no line claims an approval that was not given; the approval contradictions found were C4 (who signs off reopening after a leak) and C7 (a production-use acceptance that needed itself). [*Approval pending* | *Approver*: Accountable role named in each artefact | *Source*: Module 07]
- **Rule compliance fixes**: Summary sections now hold only their five bullets, with other lines under a heading below (fourteen artefacts); Open questions replace Top blockers in five artefacts; 35 field lines and 6 Purpose lines given a verb (the release-set list in the evaluation plan stays a list, because the check script reads it); 11 plain row numbers in the question log linked; the runbook's "7 days" no longer links to question log row 7. CLAUDE.md now lets the limitations statement's Label column keep its labels without square brackets, and lets the Summary's Status, Open questions and Handover reader lines stay phrases. [*Decision* | *Source*: Module 07]
- **Change logs**: commits 0ba8b9d and bef52c0 changed earlier artefacts and the business context without a change-log row; each file's row for this commit records those changes, because a row cannot be added later to an earlier commit. [*Decision* | *Source*: Module 07]

## Observations
- *Result that would withdraw the recommendation*: the first pilot shows no improvement in matched-task outcomes against the baseline, or records any leak, superseded version cited as current or outage reported as "no relevant document". Either result means the pilot's own design is in question, so the team investigates or stops before adding sources.
- *Module precedence in the audit*: C3 applies module 07's expansion candidates over module 02 and module 03 wording that let more SOPs join the pilot; C4 applies module 07's "Named incident owner and security approval" over the module 01 charter and module 05 tabletop; C6 applies module 07's "Service operation | Platform duty role" over the module 01 incident row.
- **Start conditions, not a stop condition**: the course says "If the first pilot did not improve matched-task outcomes, investigate or stop before scaling", so the pilot's matched-task result decides whether the experiment starts. The pilot's baseline covers only handling SOP questions, so it cannot measure the added policies during the timebox; the stop rule keeps the three worst failures, which any result during the timebox can trigger.
- **Comparison criteria without numbers**: no candidate has measured user value, because the baseline has not been taken ([row 10](../discovery-question-log.md#row-10)). User value is therefore labelled Assumption or Interview claim, and the verdicts rest on evidence readiness and permissions.
