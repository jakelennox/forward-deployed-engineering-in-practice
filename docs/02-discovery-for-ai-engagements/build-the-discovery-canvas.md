# Build the discovery canvas

## Goal
Turn the supplied client brief (HF-BRIEF-01) and SME interview (HF-INT-01) into a one-page discovery canvas where every line is labelled and sourced, recommend one narrow pilot workflow, explain why the rate-card question needs more feasibility work, and revise the engagement charter where the interview contradicts or sharpens it. Interview estimates must not appear as measured savings, and unapproved requirements must not appear as commitments.

## Steps taken
1. Re-read the brief and the interview, marking numbers and time claims, rules about who may see what, things nobody has approved, and places where the sponsor and the team disagree.
2. Extracted the claims listed under Results and labelled each by its evidential status.
3. Created [docs/discovery-canvas.md](../discovery-canvas.md) with the 8 starter sections, each holding 3 to 6 labelled, sourced lines, and kept every disagreement between sources visible as a "Conflict" line.
4. Chose the pilot workflow (one read-only lookup of approved ops policy, starting with the temperature-sensitive handling SOP) and wrote the 2-paragraph scope recommendation under "First slice and exclusions".
5. Revised [docs/engagement-charter.md](../engagement-charter.md), citing the interview exchange behind each changed line (see Results).
6. Updated [docs/role-boundaries.md](../role-boundaries.md), [docs/business-context.md](../business-context.md), [docs/glossary.md](../glossary.md) and [docs/evidence-labels.md](../evidence-labels.md) to match the module 02 sources.
7. Re-checked the canvas and charter against module 02 and revised them: working guesses relabelled, each "Questions to validate" line given the owner of every row it points to, long lines split into sub-bullets, the scope paragraphs rewritten in plain sentences, and customer security recorded as the legal lead by assumption (see Results).
8. Ran the gitleaks secrets scan on the history and the working tree before each commit.

## Commands
~~~bash
git switch -c 02-discovery-for-ai-engagements
git add .gitignore CLAUDE.md README.md docs/01-the-forward-deployed-engineer-role docs/business-context.md docs/glossary.md docs/evidence-labels.md docs/engagement-charter.md docs/role-boundaries.md docs/discovery-canvas.md docs/02-discovery-for-ai-engagements/build-the-discovery-canvas.md
git commit -F -   # "02-discovery-for-ai-engagements: add discovery canvas and revise charter from discovery evidence"
git push -u origin 02-discovery-for-ai-engagements
~~~

## Results
Artefact: [docs/discovery-canvas.md](../discovery-canvas.md). Scope recommendation: the 2 paragraphs under "First slice and exclusions".

Claims extracted from the sources, with what each does not establish:

- **"Perhaps fifteen minutes" for one lookup** (HF-INT-01 Q1, Priya): interview claim, not timed; does not establish a baseline or any saving.
- **"Several questions like that each day"** (HF-INT-01 Q1, Priya): interview claim; does not establish volume per user, team or office.
- **The ops lead can identify the current handling SOP** (HF-INT-01 Q3, Tom): interview claim; does not establish an owner for any other policy.
- **Sales must not see legal documents, not even a title or that one exists** (HF-INT-01 Q4, Lena): interview claim from the legal lead; does not establish which user groups enforce it.
- **Hosted model transfer is not approved** (HF-INT-01 Q5, Lena): interview claim acting as a constraint; does not establish which local design legal would approve.
- **No production date, budget or SLO is approved** (HF-BRIEF-01): supplied fact; does not establish any delivery commitment.
- **The platform team may run the service** (HF-INT-01 Q10, Tom): interview claim, explicitly not agreed; does not establish an operator.
- **"A few seconds would feel good"** (HF-INT-01 Q8, Priya): interview claim, explicitly not a target; does not establish a response-time objective.

Charter lines revised, each with the exchange that justifies it:

- **Decision rights**: a named owner confirms which policy version is current, never a filename or date (HF-INT-01 Q3); the legal lead sets the access and data-transfer boundary (HF-INT-01 Q4, Q5) and is assumed to be customer security, which the sponsor must confirm (question log [row 5](../discovery-question-log.md#row-5)).
- **Outcome**: measured on matched tasks over a week, including whether answers were right; the 15-minute estimate is not a baseline (HF-INT-01 Q1, Q8).
- **Evidence gate**: the legal lead reviews the legal boundary tests; zero leaks includes any hint that a restricted document exists (HF-INT-01 Q4, Q11).
- **Open assumption**: confirmed for the handling SOP only (HF-INT-01 Q3).
- **Not in scope**: adds sending external messages, automated compensation and filling gaps with general freight knowledge (HF-BRIEF-01; HF-INT-01 Q7, Q9).
- **Escalation**: adds unapproved data transfer and unsourced contractual answers as reasons to pause a release (HF-INT-01 Q11).
- **First users**: ops policies can be visible to sales, so both groups fit an ops-policy pilot (HF-INT-01 Q4).

## Observations
- *Customer security assumption*: no course source names *Halyard*'s security function, so the canvas, charter and role boundaries assume the legal lead fills it, because they already set the access boundary. If that holds, one person both sets and approves the access rules, so question log [row 5](../discovery-question-log.md#row-5) also asks who checks the legal lead's boundary independently.
- *Labels after the re-check*: the success hypothesis is labelled Requires customer validation, because only a measured baseline on *Halyard*'s real tasks can confirm it.
- *Claim most tempting to treat as fact*: Priya's "perhaps fifteen minutes" per lookup (HF-INT-01 Q1). It is specific, it comes from the person who does the job, and it would have given the outcome a ready-made saving. It was not treated as fact because it was not timed ("I did not time it"), it describes one lookup, and Priya also asks for a week of measured, matched tasks instead (HF-INT-01 Q8). It stays an interview claim everywhere.
- Most of what shapes the design (the access boundary, the reasons to stop a release, the read-only rule) comes from people speaking in one interview, not from signed documents, so the question log turns the important claims into written confirmations.
- The rate-card question fails on structure before model quality: it needs an account-to-rate-card link nobody has described, reading versioned spreadsheet cells, and it carries a direct financial cost.
