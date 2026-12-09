# Resolve discovery unknowns

## Goal
Turn the open unknowns from the [discovery canvas](../discovery-canvas.md) into a decision-focused question log covering source authority, source freshness, user identity, financial risk, retention, operational ownership, baseline measurement and pilot acceptance, each with an owner, the evidence needed, a proposed date, the decision it changes and the consequence of it staying unanswered; answer the sponsor's request for shipment changes without leaving the read-only boundary; and challenge one canvas assumption in a self-review.

## Steps taken
1. Created [docs/discovery-question-log.md](../discovery-question-log.md) from the course starter, keeping the starter row as row 1 and the 7 starter columns, and adding an "If unanswered" column for the consequence the exercise asks for.
2. Wrote 14 rows: at least one for each of the 8 required topics, plus the sponsor's authority, denial behaviour and shipment actions. Every date is prefixed "Proposed:" and counted in weeks.
3. Wrote the [Scope request response](../discovery-question-log.md#scope-request-response) in the 3 required parts, opening [row 14](../discovery-question-log.md#row-14) as the separate discovery item.
4. Studying alone, so ran a self-review: re-read the canvas cold against the 3 checks the module sets, and challenged one canvas assumption using the sponsor's shipment request, as exercise 2 step 2 asks.
5. Applied the 3 self-review changes to [docs/discovery-canvas.md](../discovery-canvas.md) and [docs/discovery-question-log.md](../discovery-question-log.md).
6. Re-checked the log against module 02: prefixed both [row 10](../discovery-question-log.md#row-10) dates with "Proposed:" and reworded [row 5](../discovery-question-log.md#row-5) to ask whether the legal lead is also customer security, and who checks the legal lead's boundary independently.
7. Ran the gitleaks secrets scan on the history and the working tree before each commit.

## Commands
~~~bash
git add README.md docs/discovery-question-log.md docs/02-discovery-for-ai-engagements/resolve-discovery-unknowns.md
git commit -F -   # "02-discovery-for-ai-engagements: add discovery question log, scope request response and self-review"
git push
# re-check of both exercises against module 02
git add CLAUDE.md README.md docs/business-context.md docs/glossary.md docs/evidence-labels.md docs/engagement-charter.md docs/role-boundaries.md docs/discovery-canvas.md docs/discovery-question-log.md docs/02-discovery-for-ai-engagements/build-the-discovery-canvas.md docs/02-discovery-for-ai-engagements/resolve-discovery-unknowns.md
git commit -F -   # "02-discovery-for-ai-engagements: apply re-analysis of labels, owners, scope paragraphs and customer security assumption"
git push
git add docs/02-discovery-for-ai-engagements/resolve-discovery-unknowns.md
git commit -m "02-discovery-for-ai-engagements: record re-analysis and tag commands in evidence"
git push
# end of module
git switch main
git merge --ff-only 02-discovery-for-ai-engagements
git tag module-02
git push origin main
git push origin module-02
~~~

## Results
Artefact: [docs/discovery-question-log.md](../discovery-question-log.md), with its [Scope request response](../discovery-question-log.md#scope-request-response).

**Self-review** (studying alone, so no sceptical reader was available):

- **Check 1, every important claim traces to a source**: Pass. Every canvas line carries a label and a source; none reads "No source".
- **Check 2, contradictions are still visible**: Pass after one fix. Five conflicts were already shown as "Conflict" lines; the sponsor's shipment request versus the read-only boundary was missing and was added to "First slice and exclusions".
- **Check 3, each open question says which decision changes**: Pass. Every log row has a "Decision it changes" entry, and each "Questions to validate" line in the canvas names its decision and log rows.
- **Assumption challenged**: "The coordinator's job is done once they hold the cited policy or know which owner to ask." The sponsor's request ("because the tool already knows the shipment") shows the job often continues into a shipment change.
- **How the canvas changed**: the assumption became a decision that the coordinator's job in the pilot ends at a cited policy or a named owner, with any shipment change made by a person in the existing system (HF-INT-01 Q1, Q9). The first-slice line now states that the pilot does not read CRM shipment records, so the request's premise does not hold for the pilot (question log [row 14](../discovery-question-log.md#row-14)).
- **How scope changed**: nothing was added. Shipment changes stay a separate discovery item ([row 14](../discovery-question-log.md#row-14)), and the baseline question ([row 10](../discovery-question-log.md#row-10)) now asks whether timing stops at the cited answer or after any follow-on shipment change, so the baseline and the pilot measure the same task.

## Observations
- *Open question that would stop the pilot if answered badly*: user identity (question log [row 4](../discovery-question-log.md#row-4)). If each user's own identity cannot reach the search on every request, for example if only a shared account that sees everything is available, permission filtering cannot work per user. That leads straight to the legal lead's first reason to stop a release, a permission leak (HF-INT-01 Q4, Q11), and no safe fallback exists: the pilot would stay in the lab with generated identities. Other bad answers only narrow the pilot; this one stops it.
- *Order for answering the questions*: what may be searched and where it may run (rows [1](../discovery-question-log.md#row-1), [5](../discovery-question-log.md#row-5), [8](../discovery-question-log.md#row-8)) → who may ask and what they see (rows [4](../discovery-question-log.md#row-4), [13](../discovery-question-log.md#row-13)) → the baseline ([row 10](../discovery-question-log.md#row-10)) → acceptance ([row 11](../discovery-question-log.md#row-11)) → freshness ([row 3](../discovery-question-log.md#row-3)) → operations ([row 9](../discovery-question-log.md#row-9)) → later slices (rows [6](../discovery-question-log.md#row-6), [7](../discovery-question-log.md#row-7), [14](../discovery-question-log.md#row-14)).
- *Commit order*: both exercises were committed after the self-review was approved, so the canvas changes it made are already in exercise 1's commit; this file records what the self-review changed.
