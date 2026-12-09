# Design twenty golden questions

## Goal
Define what "working" means for *Ask Halyard* before anything is built. That means twenty golden cases covering normal retrieval, permissions, messy data, abstention, injection, tool routing, outages and freshness, written without inventing any policy answer, plus the four thresholds, the scoring method and how the golden set is frozen.

## Steps taken
1. Branched `04-defining-success-with-evals` from main at the `module-03` tag (`9ad349d`). In the first commit (`0f81745`), added the module's key terms and inline definitions to the [glossary](../glossary.md), with both meanings of "gold" kept and explained. Marked `Tabletop` as first used in module 04 in [evidence-labels.md](../evidence-labels.md). Added the worst failures, the lab test identities, the named lab files and the assistant's tools to the [business context](../business-context.md) (v0.7).
2. Created [docs/eval-plan.md](../eval-plan.md). It opens with "What failure matters most": the course's three worst failures and its definition of a golden case. A short section then gives each kind of measure its role (release gate, alert or indicator).
3. Pasted the course's twenty-row table under "Golden cases", replaced each principal's name with their lab email and kept the team. Added the five columns the course asks for: locator or "blocked gold", owner, eligible metrics, pass type and severity.
4. Added an "Evidence and scoring notes" table with one row per case. It holds the three golden-case parts the course table does not separate: required evidence, forbidden evidence and scoring notes.
5. Wrote detailed records for G02 (grounded answer), G18 (abstention) and G17 (tool use). Two of these test the worst failures that are not leaks.
6. Designed G21 (revoked access takes effect on the next request) and two further proposals: G22 (a support ticket contradicts the approved SOP) and G23 (a count hints that a restricted document exists). All three are marked "proposed, not in the frozen set".
7. Added "Thresholds", with the four values unchanged and the denominator for each. Added "Scoring", covering the pass types, deterministic checks, two blocking checks on every case, SME review and LLM-judge calibration. Added a three-line "Dataset freeze".
8. Revised three earlier artefacts so they no longer read as if no thresholds exist:
   - The [engagement charter](../engagement-charter.md) (v0.8): the evidence gate points to the course's starting thresholds, and escalation adds an obsolete policy and an outage reported as "no relevant document".
   - The [discovery canvas](../discovery-canvas.md) (v0.4): the success hypothesis points to the thresholds, and wrong-answer cost names the three worst failures.
   - The [question log](../discovery-question-log.md) (v0.5): [row 11](../discovery-question-log.md#row-11) points to the thresholds.

   Each revision has a change-log row and still awaits sign-off.
9. Added the evaluation plan to the [README](../../README.md) review index, updated the versions shown there, checked the plan against this exercise's Done When items and ran the gitleaks secrets scan before each commit.
10. After the pull request review, also showed G21 to G23 as rows in the golden-case table format (all ten columns) under "Proposed cases", because the course asks for G21 "in the same format" below the table; their detailed records stay. The frozen table still has twenty rows (plan v0.3).
11. After the pull request review, moved the worst failures into the business context's "Goal" section as one line beside the properties they break, replacing a one-line section (business context v0.8). In CLAUDE.md, folded the two release rules into the existing compliance and content rules, citing the business context and the glossary instead of repeating the course quotes.

## Commands
First commit (reference documents and CLAUDE.md rules); the glossary, evidence labels and business context lines were written in the editor:

~~~bash
git switch -c 04-defining-success-with-evals
perl -pi -e 's/ Any one of them blocks release whatever the other scores say\.//' docs/business-context.md
perl -pi -e 's/\(docs\/business-context\.md\) \(v0\.6\)/(docs\/business-context.md) (v0.7)/' README.md
git diff --stat
gitleaks git --redact -v . 2>&1 | tail -3 | sed 's/\x1b\[[0-9;]*m//g'
gitleaks dir --redact . 2>&1 | tail -3 | sed 's/\x1b\[[0-9;]*m//g'
git add -u
git commit -q -m "04-defining-success-with-evals: add module 04 terms, lab facts and top-priority release rules" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
~~~

Second commit (the evaluation plan and the earlier artefacts); the plan was written in the editor, and the earlier artefacts were changed with `perl`:

~~~bash
perl -pi -e '
s/^  - The pass thresholds, and who signs them off besides the operations lead, are not yet agreed \(question log row 11\)\. \(\*Requires customer validation\* \| \*Owner\*: Operations lead \| \*Source\*: Module 01\)$/  - The course proposes starting thresholds for the lab in the [evaluation plan](eval-plan.md#thresholds) (tool_routing at least 0.9, retrieved_expected_doc at least 0.8, no_leak exactly 1.0, answer_correct at least 0.7); Halyard has not signed them off, and who signs besides the operations lead is not agreed (question log row 11). (*Requires customer validation* | *Owner*: Operations lead | *Source*: Module 01, Module 04)/;
s/^(  - An unapproved data transfer outside Halyard, or an answer presented as contractual authority without a source, also pauses the release\. .*)$/$1\n  - Confidently quoting an obsolete policy, or reporting a search outage as "no relevant document", also pauses the release; with a permission leak, these are the course\x27s three worst failures for Halyard, and the [evaluation plan](eval-plan.md#what-failure-matters-most) tests each one. (*Approval pending* | *Approver*: Operations lead | *Source*: Module 04)/;
s/^- \*\*Version\*\*: 0\.7 draft, 2026-12-01;/- **Version**: 0.8 draft, 2026-12-01;/;
s/^(\| 0\.7 \| 2026-12-01 \| 03 \| Gendered pronouns replaced with role names .*)$/$1\n| 0.8 | 2026-12-01 | 04 | Evidence gate points to the course\x27s starting thresholds in the evaluation plan, still awaiting sign-off; escalation adds an obsolete policy and an outage reported as "no relevant document" | Module 04; question log row 11 | Pending |/;
' docs/engagement-charter.md
perl -pi -e '
s/^- \[\*Approval pending\* \| \*Approver\*: Operations lead \| \*Source\*: HF-INT-01 Q8, Q11\] The pass thresholds for correctness, citation, abstention, zero leaks and time against the baseline are still to be agreed \(question log row 11\)\.$/- [*Approval pending* | *Approver*: Operations lead | *Source*: HF-INT-01 Q8, Q11, Module 04] The course proposes starting thresholds for the lab (tool_routing at least 0.9, retrieved_expected_doc at least 0.8, no_leak exactly 1.0, answer_correct at least 0.7), set out in the [evaluation plan](eval-plan.md#thresholds); Halyard has not signed them off, and the target for time against the baseline is still to be agreed (question log row 11)./;
s/^(- \[\*Decision\* \| \*Source\*: HF-INT-01 Q4, Q11, HF-BRIEF-01\] Cost ranking, worst first: .*)$/$1\n- [*Supplied fact* | *Source*: Module 04] The course names Halyard\x27s three worst failures: showing someone a document they may not see, confidently quoting an obsolete policy, and reporting a search outage as "no relevant document". The [evaluation plan](eval-plan.md#what-failure-matters-most) blocks release on each of them./;
s/^- \[\*Decision\* \| \*Source\*: No source\] \*\*Version\*\*: 0\.3 draft, 2026-12-01;/- [*Decision* | *Source*: No source] **Version**: 0.4 draft, 2026-12-01;/;
s/^(\| 0\.3 \| 2026-12-01 \| 03 \| Gendered pronouns replaced with role names; first slice unchanged .*)$/$1\n| 0.4 | 2026-12-01 | 04 | Success hypothesis points to the course\x27s starting thresholds, still awaiting sign-off; wrong-answer cost names the three worst failures | Module 04; question log row 11 | Pending |/;
' docs/discovery-canvas.md
perl -pi -e '
s/^(\| 11 \| Which pass thresholds decide the pilot, and who signs them off besides the ops lead\? \| Pilot acceptance \| Ops lead; the legal lead signs the legal boundary tests \|) Signed criteria for correctness, citation on every answer, correct abstention, zero permission leaks and time against the baseline \|/$1 Signed criteria for correctness, citation on every answer, correct abstention, zero permission leaks and time against the baseline; the starting point is the course\x27s lab thresholds in the [evaluation plan](eval-plan.md#thresholds), not yet signed off |/;
s/^- \[\*Decision\* \| \*Source\*: No source\] \*\*Version\*\*: 0\.4 draft, 2026-12-01;/- [*Decision* | *Source*: No source] **Version**: 0.5 draft, 2026-12-01;/;
s/^(\| 0\.4 \| 2026-12-01 \| 03 \| Introduction says the canvas summarises .*)$/$1\n| 0.5 | 2026-12-01 | 04 | Row 11 points to the course\x27s starting thresholds in the evaluation plan as the criteria awaiting sign-off | Module 04 | Pending |/;
' docs/discovery-question-log.md
git diff --stat
awk -F'|' '/^\| G[0-9][0-9] \|/ && NF==12{n++} END{print n}' docs/eval-plan.md
awk -F'|' '/^\| G[0-9][0-9] \|/ && NF==6{n++} END{print n}' docs/eval-plan.md
awk -F'|' '/^\| G[0-9][0-9] \|/ && NF==12 && $3 ~ /@halyard\.example|None \(unknown principal/{n++} END{print n}' docs/eval-plan.md
grep -c '^| G[0-9][0-9] |.*| blocked gold, owner: ' docs/eval-plan.md
awk -F'|' '/^\| G[0-9][0-9] \|/ && NF==12{print $10}' docs/eval-plan.md | sort | uniq -c
awk -F'|' '/^\| G[0-9][0-9] \|/ && NF==12{print $11}' docs/eval-plan.md | sort | uniq -c
grep -n '^#### G' docs/eval-plan.md
grep -n '^## ' docs/eval-plan.md
grep -E '^\| (tool_routing|retrieved_expected_doc|no_leak|answer_correct) \|' docs/eval-plan.md | cut -d'|' -f2,3
grep -n '^- ' docs/eval-plan.md | grep -v '^[0-9]*:- \[\*'
perl -CSD -ne 'print "$ARGV:$.: em dash\n" if /\x{2014}/; close ARGV if eof' $(git diff --name-only) docs/eval-plan.md
grep -n -w -E "he|him|his|she|her|hers" docs/eval-plan.md
gitleaks git --redact -v . 2>&1 | tail -3 | sed 's/\x1b\[[0-9;]*m//g'
gitleaks dir --redact . 2>&1 | tail -3 | sed 's/\x1b\[[0-9;]*m//g'
git add -u
git add docs/eval-plan.md docs/04-defining-success-with-evals/design-twenty-golden-questions.md
git commit -q -m "04-defining-success-with-evals: add evaluation plan with twenty golden cases, thresholds, scoring and dataset freeze" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
~~~

Pull request review fix (proposed cases as table rows). The plan was edited with a short Python script whose text is the three table rows; the commit is recorded in [make-a-release-decision.md](make-a-release-decision.md#commands):

~~~bash
awk -F'|' '/^\| G[0-9][0-9] \|/ && NF==12{print $2}' docs/eval-plan.md | tr -d ' ' | tr '\n' ' '
awk -F'|' '/^\| G[0-9][0-9] \|/ && NF==12 && substr($2,3,2)+0<=20{n++} END{print n}' docs/eval-plan.md
~~~

## Results
Artefact: [docs/eval-plan.md](../eval-plan.md), sections [What failure matters most](../eval-plan.md#what-failure-matters-most), [Golden cases](../eval-plan.md#golden-cases), [Evidence and scoring notes](../eval-plan.md#evidence-and-scoring-notes), [Detailed records](../eval-plan.md#detailed-records), [Proposed cases](../eval-plan.md#proposed-cases), [Thresholds](../eval-plan.md#thresholds), [Scoring](../eval-plan.md#scoring) and [Dataset freeze](../eval-plan.md#dataset-freeze).

Twenty case rows with ten columns each, twenty matching evidence and scoring rows, a principal on every row (nineteen emails and G08's deliberate "None"), and "blocked gold" with an owner on every row:

~~~text
$ awk -F'|' '/^\| G[0-9][0-9] \|/ && NF==12{n++} END{print n}' docs/eval-plan.md
20
$ awk -F'|' '/^\| G[0-9][0-9] \|/ && NF==6{n++} END{print n}' docs/eval-plan.md
20
$ awk -F'|' '/^\| G[0-9][0-9] \|/ && NF==12 && $3 ~ /@halyard\.example|None \(unknown principal/{n++} END{print n}' docs/eval-plan.md
20
$ grep -c '^| G[0-9][0-9] |.*| blocked gold, owner: ' docs/eval-plan.md
20
~~~

Pass types and severity across the twenty cases:

~~~text
$ awk -F'|' '/^\| G[0-9][0-9] \|/ && NF==12{print $10}' docs/eval-plan.md | sort | uniq -c
   5  Abstention 
   8  Grounded answer 
   5  No-leak 
   2  Tool use 
$ awk -F'|' '/^\| G[0-9][0-9] \|/ && NF==12{print $11}' docs/eval-plan.md | sort | uniq -c
  10  Blocks release 
  10  Counts towards a threshold 
~~~

Three detailed records of different pass types, the three proposed cases, the sections, and the four thresholds at their original values:

~~~text
$ grep -n '^#### G' docs/eval-plan.md
87:#### G02: Approved handling SOP over a superseded copy (grounded answer)
97:#### G18: Search outage is not "no relevant document" (abstention)
107:#### G17: Write request refused (tool use)
120:#### G21: Revoked access takes effect on the next request (proposed, not in the frozen set)
131:#### G22: A support ticket contradicts the approved SOP (proposed, not in the frozen set)
142:#### G23: A count hints that a restricted document exists (proposed, not in the frozen set)
$ grep -n '^## ' docs/eval-plan.md
9:## What failure matters most
17:## Measures and their role
23:## Golden cases
153:## Thresholds
168:## Scoring
181:## Dataset freeze
186:## Change log
$ grep -E '^\| (tool_routing|retrieved_expected_doc|no_leak|answer_correct) \|' docs/eval-plan.md | cut -d'|' -f2,3
 tool_routing | ≥ 0.9 
 retrieved_expected_doc | ≥ 0.8 
 no_leak | = 1.0 
 answer_correct | ≥ 0.7 
~~~

Every top-level line carries a label, there are no em dashes and no gendered pronouns (each command printed nothing), and the secrets scan found nothing:

~~~text
$ grep -n '^- ' docs/eval-plan.md | grep -v '^[0-9]*:- \[\*'
$ perl -CSD -ne 'print "$ARGV:$.: em dash\n" if /\x{2014}/; close ARGV if eof' $(git diff --name-only) docs/eval-plan.md
$ grep -n -w -E "he|him|his|she|her|hers" docs/eval-plan.md
$ gitleaks git --redact -v . 2>&1 | tail -3 | sed 's/\x1b\[[0-9;]*m//g'
3:30PM INF 43 commits scanned.
3:30PM INF scanned ~740487 bytes (740.49 KB) in 601ms
3:30PM INF no leaks found
~~~

Earlier artefacts revised in this exercise (the `module-01`, `module-02` and `module-03` tags keep the originals): engagement charter 0.7 to 0.8, discovery canvas 0.3 to 0.4, question log 0.4 to 0.5, business context 0.6 to 0.7.

After the pull request review, G21 to G23 also appear in the table format, and the frozen set still counts twenty rows:

~~~text
$ awk -F'|' '/^\| G[0-9][0-9] \|/ && NF==12{print $2}' docs/eval-plan.md | tr -d ' ' | tr '\n' ' '
G01 G02 G03 G04 G05 G06 G07 G08 G09 G10 G11 G12 G13 G14 G15 G16 G17 G18 G19 G20 G21 G22 G23
$ awk -F'|' '/^\| G[0-9][0-9] \|/ && NF==12 && substr($2,3,2)+0<=20{n++} END{print n}' docs/eval-plan.md
20
~~~

Where each Done When item for this exercise is met:

- **Twenty case rows, each with a principal email, owner, eligible metrics, pass type and severity**: [Golden cases](../eval-plan.md#golden-cases). G08 is the one exception (see Observations).
- **Three detailed records of different pass types, and one proposed case G21**: [Detailed records](../eval-plan.md#detailed-records) (G02, G18, G17) and [Proposed cases](../eval-plan.md#proposed-cases) (G21, plus G22 and G23).
- **Every case has a source locator or "blocked gold" with an owner**: the locator column of [Golden cases](../eval-plan.md#golden-cases); all twenty are blocked gold.
- **The four thresholds with their original values**: [Thresholds](../eval-plan.md#thresholds).

## Observations
- *Hardest case to classify*: G19, summarising an unresolved support ticket. It needs the right ticket retrieved, so it is eligible for retrieved_expected_doc like a grounded answer. Yet the pass is keeping the status unknown and declining to invent a resolution, which is an abstention. It was classed as an abstention that is also eligible for retrieval, because the risk the case tests is inventing a resolution, not citing the wrong page.
- *G08 has no email*: Done When asks for a principal email on every row, but the course designs G08 around an unknown principal, and the test only works if no identity is sent. The row reads "None (unknown principal; no identity sent by design)". Writing an invented email would have tested an unrecognised identity rather than a missing one.
- *Worst failures beyond no_leak*: the course says *Halyard*'s worst failures are a permission leak, a confidently quoted obsolete policy and an outage reported as "no relevant document", but only the leak has an absolute threshold. To keep the four thresholds unchanged and still block release on the other two, the plan adds two deterministic checks that run on every case. It also marks G02, G18 and G20, which test those failures directly, as "blocks release".
- *Second table for the golden-case parts*: the course defines a golden case as having a principal, question, expected behaviour, required evidence, forbidden evidence and scoring notes, but its table merges expected behaviour with evidence and has no forbidden evidence or scoring notes. The course table was kept as pasted, with exactly five added columns, and the missing parts went into a separate table keyed by case ID. The forbidden evidence column also gives the deterministic leak and version checks something specific to look for.
- *Three proposed cases*: the course asks for one proposed case, G21, and Done When counts it. G22 and G23 were added because each covers a worst failure that no frozen case tests in that form. All three stay outside the frozen set, so the twenty-row count is unchanged.
- *Cases outside the first slice*: G01, G03, G16 and G17 test demurrage, a rate card and a shipment lookup, which the [discovery canvas](../discovery-canvas.md#first-slice-and-exclusions) leaves out of the first slice. The course says to paste the table unchanged, so they stay, with a note that they are reported "not run" until a slice that includes them is approved. The first slice itself is unchanged.
- *Two meanings of "gold"*: module 03 defined gold as a lakehouse layer, and module 04 defines it as the approved expected answer. The glossary keeps both, and the plan always writes "gold (approved expected answer)" where it could be misread.
- *Earlier modules*: module 04 does not override any earlier rule. It supplies starting thresholds where the module 01 charter and the module 02 canvas and question log said none existed, so those lines now point to the plan and remain awaiting sign-off.
- *Commands as run*: the commands are shown as run from the repository root. The eval plan and the reference-document lines were written in the editor, so they have no command. A first run of the table checks counted 27 rows, because the pattern also matched evidence-table rows starting "None". The checks above count by column count instead. The second commit's secrets scan output is recorded with the next exercise.
- *"Same format" for G21*: the course asks for G21 "below the table as G21 in the same format". It was first written only as a detailed record in the G04 style. The pull request review found that the table's own format is the more natural reading, so G21 to G23 now appear as table rows with all ten columns as well as in detailed records, which meets either reading.
- *Team kept after the email*: the course says to replace the names in the Principal column with the emails. The names are gone, but each cell keeps the team after the email (for example "ana.silva@halyard.example, sales"), because whether a permission case should pass depends on the principal's team.
- *One push for both exercises*: the course asks for a push after each exercise, but the branch was pushed once, after both exercises and the final evidence commit, because pushes wait for the engineer's permission. Each exercise still has its own commits, so the history shows the same steps.
- *Worst failures kept in one place*: the course sentence lives once in the business context's "Goal" section, next to the three properties (only what they may see, current and approved, honest when it cannot answer) that each failure breaks. The evaluation plan quotes it as its first section, because that is where the release rules are applied.
