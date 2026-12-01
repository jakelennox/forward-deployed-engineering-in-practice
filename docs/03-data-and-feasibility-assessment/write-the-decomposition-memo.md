# Write the decomposition memo

## Goal
Recommend a bounded experiment rather than the sponsor's full north-star product: compare search and ownership clean-up, permission-aware retrieval and ticket-model tuning; break the recommended spike into work packages with owners, exit criteria, a dependency graph, an estimate range, a timebox and stop and continue rules; separate blockers from risks; and decide what to show at Friday's demo when the approved SOP has no reliable page text and its owner is unavailable, without inventing an approval.

## Steps taken
1. Created [docs/decomposition-memo.md](../decomposition-memo.md) from the course starter, keeping its eight headings in order and replacing each starter line with labelled, sourced lines.
2. Listed what is known and what is unvalidated under "Evidence and uncertainties", with a register (later moved, see step 10) separating blockers (which stop the feasibility decision now) from risks (each with likelihood, impact, mitigation and trigger).
3. Scored the three options from 1 to 3 on the course's five criteria, stated why each score is uncertain, and named the finding that would favour a non-AI solution.
4. Replaced the course's dependency-graph boxes with the engagement's own decision dependencies (WP1 to WP8 and the feasibility decision) as a Mermaid diagram, keeping the authority and permission branches parallel.
5. Gave each work package one accountable owner and a checkable exit criterion, keeping capability (the embedded engineer can run it) apart from approval (a Halyard role signs it).
6. Wrote stop, narrow and continue rules, the estimate (timebox, engineering and elapsed ranges, assumptions, findings that would make it larger) and the next decision.
7. Worked through the Friday demo scenario on paper and recorded what would and would not be shown.
8. Confirmed the recommended first slice matches the [discovery canvas](../discovery-canvas.md#first-slice-and-exclusions), so the canvas is unchanged.
9. Added the memo to the [README](../../README.md) review index and ran the gitleaks secrets scan before committing.
10. Shortened the first page, because the course asks to keep it short and link to the inventory for detail: "Evidence and uncertainties" now holds four labelled lines and one line linking to the blocker and risk register, which moved to the end of "Dependencies and owners".
11. Rewrote the command lists in both evidence files to match exactly what was run, including the commit flags, the gitleaks flags and output trimming, and the `sed` step behind the sample verdicts.
12. Re-analysed module 03 before the tag, checking every exercise step, Done When item and evidence rule against the committed files and the earlier modules' rules, and reran each evidence command at its own commit; every Results block reproduced exactly.
13. Applied the review to the memo: the clean-up option now shares only the SOP-approval blocker (WP1) rather than "none of the blockers"; the work-package table separates who does the work from who approves it, under an `Approval pending` line; the register says a risk whose trigger fires falls to the stop rules; the Friday items carry their own labels (`Storyboard` for the synthetic answer flow, `Planned / not verified` for the permission checks); the sponsor message is in the third person; the page-text unknown names its owner and question log row 17.
14. Applied the review to the inventory and question log: four values that quote the interview are relabelled `Interview claim` with their speakers; row 17 now also asks whether any file is more restricted than its folder, and inventory row 4 points to it; the question log introduction says the canvas summarises rows 1 to 14 and the inventory cites rows 15 to 18; the inventory evidence shows the `awk` command above its output.
15. Replaced gendered pronouns with role names or "they" in every committed file, because the course never states anyone's pronouns, and recorded the rule in CLAUDE.md; reworded the business context's open conflicts without module citations; marked `Storyboard` as first used in module 03 in [evidence-labels.md](../evidence-labels.md).

## Commands
First commit (the memo):

~~~bash
grep -n '^## ' docs/decomposition-memo.md
grep -c '^| WP[0-9]\|^| FD' docs/decomposition-memo.md
grep -c '^```mermaid' docs/decomposition-memo.md
perl -CSD -ne 'print "$.: em dash\n" if /\x{2014}/' docs/decomposition-memo.md
gitleaks git --redact . 2>&1 | tail -1
gitleaks dir --redact . 2>&1 | tail -1
git add README.md docs/decomposition-memo.md docs/03-data-and-feasibility-assessment/write-the-decomposition-memo.md
git commit -q -m "03-data-and-feasibility-assessment: add decomposition memo with option scoring, work breakdown and Friday demo decision" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
~~~

Second commit (shorter first page and exact command lists in both evidence files):

~~~bash
grep -n '^## \|^### ' docs/decomposition-memo.md
awk '/^## Options/{exit} {print}' docs/decomposition-memo.md | wc -w
gitleaks git --redact -v . 2>&1 | tail -3
gitleaks dir --redact . 2>&1 | tail -3
git add docs/decomposition-memo.md docs/03-data-and-feasibility-assessment/build-the-data-inventory.md docs/03-data-and-feasibility-assessment/write-the-decomposition-memo.md
git commit -q -m "03-data-and-feasibility-assessment: shorten the memo's first page and record the exact commands run" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
~~~

Third commit (pre-tag review fixes):

~~~bash
grep -rn -w -E "he|him|his|she|her|hers|himself|herself" README.md CLAUDE.md docs/*.md docs/0*/*.md
perl -pi -e 's/sampled only with his approval/sampled only with the ops lead\x27s approval/; s/who checks her rules independently/who checks the legal lead\x27s rules independently/' docs/data-inventory.md
perl -pi -e 's/because she sets the access/because they set the access/; s/who checks her boundary and the permission/who checks the legal lead\x27s boundary and the permission/' docs/engagement-charter.md
perl -pi -e 's/because she sets the access/because they set the access/; s/who checks her boundary independently/who checks the legal lead\x27s boundary independently/' docs/discovery-canvas.md
perl -pi -e 's/who checks her access boundary/who checks the legal lead\x27s access boundary/; s/reviews her boundary/reviews that boundary/' docs/discovery-question-log.md
perl -pi -e 's/because she sets the access/because they set the access/' docs/role-boundaries.md
perl -pi -e 's/a reviewer he names/a reviewer the ops lead names/' docs/decomposition-memo.md
perl -pi -e 's/who checks her boundary independently/who checks the legal lead\x27s boundary independently/' docs/02-discovery-for-ai-engagements/resolve-discovery-unknowns.md
perl -pi -e 's/because she already sets/because they already set/; s/who checks her boundary independently/who checks the legal lead\x27s boundary independently/; s/and Priya herself asks/and Priya also asks/' docs/02-discovery-for-ai-engagements/build-the-discovery-canvas.md
grep -rn -w -E "he|him|his|she|her|hers|himself|herself" README.md CLAUDE.md docs/*.md docs/0*/*.md; echo "remaining: $?"
git diff --stat
perl -pi -e '
s/^\| Sensitivity \| \[\*Supplied fact\* \\\| \*Source\*: Module 03, HF-INT-01 Q4\]/| Sensitivity | [*Interview claim* \\| *Source*: Module 03, HF-INT-01 Q4 \\| *Speaker*: Lena]/ and s/unknown; owner: ops lead \(question log row 2\)/unknown; owner: ops lead (question log row 17)/;
s/^\| Quality concerns \| \[\*Supplied fact\* \\\| \*Source\*: HF-BRIEF-01, HF-INT-01 Q1, Q3\]/| Quality concerns | [*Interview claim* \\| *Source*: HF-BRIEF-01, HF-INT-01 Q1, Q3 \\| *Speaker*: Priya, Tom]/;
s/^\| Format \| \[\*Supplied fact\* \\\| \*Source\*: Module 03, HF-INT-01 Q1\]/| Format | [*Interview claim* \\| *Source*: Module 03, HF-INT-01 Q1 \\| *Speaker*: Priya]/;
s/^\| Quality concerns \| \[\*Supplied fact\* \\\| \*Source\*: Module 03, HF-INT-01 Q3\]/| Quality concerns | [*Interview claim* \\| *Source*: Module 03, HF-INT-01 Q3 \\| *Speaker*: Tom]/;
' docs/data-inventory.md
git diff -U0 docs/data-inventory.md | grep '^[-+]|' | cut -c1-200
grep -c "question log row 2)" docs/data-inventory.md
git status --short
perl -CSD -ne 'print "$ARGV:$.: em dash\n" if /\x{2014}/; close ARGV if eof' $(git diff --name-only)
grep -n '^- ' docs/decomposition-memo.md docs/data-inventory.md | grep -v '^[^:]*:[0-9]*:- \[\*'
grep -c '^| WP[0-9]\|^| FD' docs/decomposition-memo.md
grep -n '^## \|^### ' docs/decomposition-memo.md
awk '/^## Options/{exit} {print}' docs/decomposition-memo.md | wc -w
gitleaks git --redact -v . 2>&1 | tail -3
gitleaks dir --redact . 2>&1 | tail -3
git add -u
git commit -q -m "03-data-and-feasibility-assessment: apply pre-tag review of labels, owners, pronouns and evidence" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
~~~

## Results
Artefact: [docs/decomposition-memo.md](../decomposition-memo.md).

All eight headings plus the Friday demo decision, as first committed:

~~~text
$ grep -n '^## ' docs/decomposition-memo.md
6:## Decision requested
11:## Evidence and uncertainties
29:## Options
44:## Recommended thin slice
52:## Work breakdown
74:## Dependencies and owners
89:## Stop and continue rules
98:## Estimate and next decision
114:## Friday demo decision
~~~

After the blocker and risk register moved below the work-package table, the headings stay in the same order and the part before "Options" (the first page) falls from about 700 words to 449:

~~~text
$ grep -n '^## \|^### ' docs/decomposition-memo.md
6:## Decision requested
11:## Evidence and uncertainties
18:## Options
33:## Recommended thin slice
41:## Work breakdown
63:## Dependencies and owners
78:### Blocker and risk register
91:## Stop and continue rules
100:## Estimate and next decision
116:## Friday demo decision
$ awk '/^## Options/{exit} {print}' docs/decomposition-memo.md | wc -w
     449
~~~

Work packages with an owner and exit criterion (WP1 to WP8 plus the feasibility decision), and the dependency graph:

~~~text
$ grep -c '^| WP[0-9]\|^| FD' docs/decomposition-memo.md
9
$ grep -c '^```mermaid' docs/decomposition-memo.md
1
~~~

Pre-tag review checks (third commit): no gendered pronoun left, no em dash, every top-level line in the memo and inventory starts with a label, the nine work-package rows and all headings in place, and the first page at 452 words:

~~~text
$ grep -rn -w -E "he|him|his|she|her|hers|himself|herself" README.md CLAUDE.md docs/*.md docs/0*/*.md; echo "remaining: $?"
remaining: 1
$ grep -c "question log row 2)" docs/data-inventory.md
0
$ perl -CSD -ne 'print "$ARGV:$.: em dash\n" if /\x{2014}/; close ARGV if eof' $(git diff --name-only)
$ grep -n '^- ' docs/decomposition-memo.md docs/data-inventory.md | grep -v '^[^:]*:[0-9]*:- \[\*'
$ grep -c '^| WP[0-9]\|^| FD' docs/decomposition-memo.md
9
$ grep -n '^## \|^### ' docs/decomposition-memo.md
6:## Decision requested
11:## Evidence and uncertainties
18:## Options
33:## Recommended thin slice
41:## Work breakdown
63:## Dependencies and owners
78:### Blocker and risk register
91:## Stop and continue rules
100:## Estimate and next decision
116:## Friday demo decision
$ awk '/^## Options/{exit} {print}' docs/decomposition-memo.md | wc -w
     452
$ gitleaks git --redact -v . 2>&1 | tail -3
INF 39 commits scanned.
INF scanned ~678720 bytes (678.72 KB) in 564ms
INF no leaks found
$ gitleaks dir --redact . 2>&1 | tail -3

INF scanned ~243653 bytes (243.65 KB) in 15.1ms
INF no leaks found
~~~

Option scores (1 weak, 3 strong; evidence, safety, integration effort, operational load, measurable value):

- **Permission-aware retrieval**: 2, 2, 2, 2, 3 (the course's row, kept).
- **Search and ownership clean-up**: 2, 3, 3, 2, 2.
- **Ticket summariser tuning**: 1, 1, 1, 1, 1.

Recommendation: a 3-week spike of 6 to 10 engineering days for permission-aware retrieval over one owner-approved SOP, with the clean-up's owner list as its first work package; the parse spike inside it is timeboxed at 2 to 4 days.

Friday demo decision: a feasibility readout showing a labelled storyboard on a synthetic SOP, the planned permission tests and the parse finding; no answer from the approved SOP and no claim of the ops lead's approval.

## Observations
- *Estimate trusted least*: the 2 to 4 day parse spike. It assumes the approved SOP is a PDF with real text, but nobody has seen the file; if it is a scanned image, text recognition adds 3 to 5 days and the owner must check every page. It would be firmed up by the ops lead sending the approved file (WP1) and a one-hour check of whether its pages hold extractable text, before the spike starts.
- *Why clean-up scores higher but is not recommended alone*: clean-up totals 12 against retrieval's 11 and carries none of the permission blockers (it shares only the SOP-approval blocker, WP1), but it cannot give a page-cited answer or a safe abstention, which is the workflow the interview asks for (HF-INT-01 Q2, Q7). It is kept as WP1 and as the fallback if a blocker cannot be cleared, because a high score cannot outweigh an unresolved blocker.
- *Customer security assumption carried forward*: WP3 is owned by the legal lead as assumed customer security (question log row 5). Because one person would then both set and validate the access rules, WP2 asks the sponsor to name who checks them independently.
- *Friday without the owner*: the course allows manually reviewed material if it is labelled, but a manual transcription of the approved SOP was ruled out, because nobody but the absent owner can confirm it matches the approved text; showing it would imply an approval that was not given.
- *Nothing is built in this course*: every result, test and demo item is planned, so the Friday items are labelled as a storyboard and planned tests rather than a live system.
- *Label placement in tables*: a table row is not a separate line of prose, so each table here is introduced by one labelled line that covers all its rows, as the question log does. The data inventory is different: each field value is its own claim, so each carries its own label.
- *Commands as run*: the commands are copied from the terminal, apart from a `git -C` prefix holding a local folder path, which is removed so they read as run from the repository root. The first commit's secrets scan ran without `-v`, so it printed only the summary line. The third commit's commands also had a local folder path in front of each file, removed in the same way; one check was first run chained after a change of directory, shown here as the commands it ran. The scan summaries for the first two commits were not kept, so Results shows scan output from the third commit onwards; gitleaks timestamps and colour codes are trimmed to the message.
- *Earlier modules changed in module 03*: the pronoun change touches the module 01 charter and role boundaries, the module 02 canvas and question log, and both module 02 evidence files, and the business context's open conflicts lost their module citations. Module 03 does not override any earlier rule here; the changes apply the repo's own writing rules, and the `module-01` and `module-02` tags keep the originals.
- *Friday labels*: the module asks for every line to carry a module 01 label, and module 01 defines `Storyboard` as "a mock-up of a screen or response", which is what the synthetic answer flow is. `Tabletop` was not used, because it needs simulated numbers and the Friday walk-through has none.
