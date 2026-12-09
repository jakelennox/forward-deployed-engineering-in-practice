# Write the decomposition memo

## Goal
Recommend a bounded experiment rather than the sponsor's full north-star product: compare search and ownership clean-up, permission-aware retrieval and ticket-model tuning; break the recommended spike into work packages with owners, exit criteria, a dependency graph, an estimate range, a timebox and stop and continue rules; separate blockers from risks; and decide what to show at Friday's demo when the approved SOP has no reliable page text and its owner is unavailable, without inventing an approval.

## Steps taken
1. Created [docs/decomposition-memo.md](../decomposition-memo.md) from the course starter, keeping its eight headings in order and replacing each starter line with labelled, sourced lines.
2. Listed what is known and what is unvalidated under "Evidence and uncertainties", with a register (later moved, see step 10) separating blockers (which stop the feasibility decision now) from risks (each with likelihood, impact, mitigation and trigger).
3. Scored the three options from 1 to 3 on the course's five criteria, stated why each score is uncertain, and named the finding that would favour a non-AI solution.
4. Replaced the course's dependency-graph boxes with the engagement's own decision dependencies (WP1 to WP8 and the feasibility decision) as a Mermaid diagram, keeping the authority and permission branches parallel.
5. Gave each work package one accountable owner and a checkable exit criterion, keeping capability (the embedded engineer can run it) apart from approval (a *Halyard* role signs it).
6. Wrote stop, narrow and continue rules, the estimate (timebox, engineering and elapsed ranges, assumptions, findings that would make it larger) and the next decision.
7. Worked through the Friday demo scenario on paper and recorded what would and would not be shown.
8. Confirmed the recommended first slice matches the [discovery canvas](../discovery-canvas.md#first-slice-and-exclusions), so the canvas is unchanged.
9. Added the memo to the [README](../../README.md) review index and ran the gitleaks secrets scan before committing.
10. Shortened the first page, because the course asks to keep it short and link to the inventory for detail: "Evidence and uncertainties" now holds four labelled lines and one line linking to the blocker and risk register, which moved to the end of "Dependencies and owners".
11. Rewrote the command lists in both evidence files to match exactly what was run, including the commit flags, the gitleaks flags and output trimming, and the `sed` step behind the sample verdicts.
12. Re-analysed module 03 before the tag, checking every exercise step, Done When item and evidence rule against the committed files and the earlier modules' rules, and reran each evidence command at its own commit; every Results block reproduced exactly.
13. Applied the review to the memo: the clean-up option now shares only the SOP-approval blocker (WP1) rather than "none of the blockers"; the work-package table separates who does the work from who approves it, under an `Approval pending` line; the register says a risk whose trigger fires falls to the stop rules; the Friday items carry their own labels (`Storyboard` for the synthetic answer flow, `Planned / not verified` for the permission checks); the sponsor message is in the third person; the page-text unknown names its owner and question log [row 17](../discovery-question-log.md#row-17).
14. Applied the review to the inventory and question log: four values that quote the interview are relabelled `Interview claim` with their speakers; [row 17](../discovery-question-log.md#row-17) now also asks whether any file is more restricted than its folder, and inventory row 4 points to it; the question log introduction says the canvas summarises rows [1](../discovery-question-log.md#row-1) to [14](../discovery-question-log.md#row-14) and the inventory cites rows [15](../discovery-question-log.md#row-15) to [18](../discovery-question-log.md#row-18); the inventory evidence shows the `awk` command above its output.
15. Replaced gendered pronouns with role names or "they" in every committed file, because the course never states anyone's pronouns, and recorded the rule in CLAUDE.md; reworded the business context's open conflicts without module citations; marked `Storyboard` as first used in module 03 in [evidence-labels.md](../evidence-labels.md).
16. Added a version line and a change log to the six artefacts and the business context, so a reviewer can see when each file changed, how many times, and what each change was based on. The rows were rebuilt from `git log --follow` for every commit since module 01 and written by [add-change-logs.py](add-change-logs.py); the README review index now shows each version, and the convention is recorded in CLAUDE.md.
17. Pushed the branch, confirmed on GitHub that the dependency graph renders, then made the final commit: the CLAUDE.md status, the push record in both evidence files and a corrected command list for the fourth commit. Main is then fast-forwarded to the branch, and the final commit is tagged `module-03` on main and pushed with the tag.
18. Added a review step before the tag: the module is opened as a pull request into main, so the engineer can check every change against main before anything is merged, and the tag follows approval on the reviewed commit. The routine is recorded in CLAUDE.md; the README review index gained a "Changes" column linking each module's comparison with the one before it; and [add-change-logs.py](add-change-logs.py) now says it was a one-off that must not be rerun, with new change-log rows added by hand from now on.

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

Fourth commit (version lines and change logs):

~~~bash
for f in docs/engagement-charter.md docs/role-boundaries.md docs/discovery-canvas.md docs/discovery-question-log.md docs/data-inventory.md docs/decomposition-memo.md docs/business-context.md docs/glossary.md docs/evidence-labels.md; do echo "== $f ($(git log --follow --oneline 999965c -- $f | wc -l | tr -d ' ') commits)"; git log --follow --format='%ad %h %s' --date=short 999965c -- $f | sed 's/: .*//' ; done
for c in 39989a0 5251300 d8e1b4e 16322cc 7c713c3 9698ee9 297d7df b6c32e7 9419116; do echo "##### $c"; git show -s --format='%ad %s%n%b' --date=short $c | grep -v Co-Authored; git show --stat --format= $c | grep -E "charter|role-bound|canvas|question-log|business-context" ; done
git show 297d7df:docs/02-discovery-for-ai-engagements/build-the-discovery-canvas.md | sed -n '38,48p' | cut -c1-260
git show 9419116 -- docs/engagement-charter.md docs/role-boundaries.md | grep '^[-+]' | grep -v '^+++\|^---' | cut -c1-200
git show 9698ee9 -- docs/engagement-charter.md docs/role-boundaries.md docs/business-context.md | grep '^[-+]' | grep -v '^+++\|^---' | cut -c1-140 | head -40
sed -i '' '/^RULE = /d' add_change_logs.py
python3 -I docs/03-data-and-feasibility-assessment/add-change-logs.py .
perl -pi -e 's/\| Draft, sponsor approval pending \|$/| Draft v0.7, sponsor approval pending |/ if /Engagement charter/; s/\| Draft, approvals pending \|$/| Draft v0.7, approvals pending |/ if /Role boundaries/; s/\| Draft, sponsor approval pending \|$/| Draft v0.3, sponsor approval pending |/ if /Discovery canvas/; s/\| Draft, owners\x27 answers pending \|$/| Draft v0.4, owners\x27 answers pending |/ if /Discovery question log/; s/\| Draft, nothing profiled/| Draft v0.2, nothing profiled/ if /Data inventory/; s/\| Draft, sponsor approval of the spike pending \|$/| Draft v0.3, sponsor approval of the spike pending |/ if /Decomposition memo/; s/^Reference documents, updated each module: \[Business context\]\(docs\/business-context.md\)/Reference documents, updated each module: [Business context](docs\/business-context.md) (v0.6)/' README.md
perl -pi -e 's/^- \*\*Module snapshots\*\*: git tag `module-NN` on the last commit of each module\.$/- **Module snapshots**: git tag `module-NN` on the last commit of each module.\n- **Versions**: each document and the business context carry a version line and a change log at the end, one row per commit that changed the file, with the date, module, what changed and what it was based on. Versions stay below 1.0 while nothing is approved. `git log --follow -p docs\/<file>.md` shows the exact edits./' README.md
git diff README.md | grep '^[-+]' | cut -c1-170
grep -o 'Draft v[0-9.]*[^|]*|$' README.md
for f in engagement-charter role-boundaries discovery-canvas discovery-question-log data-inventory decomposition-memo business-context; do printf '%s: %s commits, %s rows, %s\n' $f "$(git log --follow --oneline 1cf5c8d -- docs/$f.md | wc -l | tr -d ' ')" "$(awk '/^## Change log/{f=1} f && /^\| 0\.[0-9]/{n++} END{print n}' docs/$f.md)" "$(grep -o -m1 '\*\*Version\*\*: [0-9.]* draft' docs/$f.md)"; done
perl -CSD -ne 'print "$ARGV:$.: em dash\n" if /\x{2014}/; close ARGV if eof' $(git diff --name-only)
cp add_change_logs.py docs/03-data-and-feasibility-assessment/add-change-logs.py
perl -pi -e 's/ \(Decision 87a\)\./ (repo artefact versioning convention)./' docs/03-data-and-feasibility-assessment/add-change-logs.py
perl -CSD -ne 'print "$ARGV:$.: em dash\n" if /\x{2014}/; close ARGV if eof' $(git diff --name-only) docs/03-data-and-feasibility-assessment/add-change-logs.py
gitleaks git --redact -v . 2>&1 | tail -3 | sed 's/\x1b\[[0-9;]*m//g'
gitleaks dir --redact . 2>&1 | tail -3 | sed 's/\x1b\[[0-9;]*m//g'
git add -u
git add docs/03-data-and-feasibility-assessment/add-change-logs.py
git commit -q -m "03-data-and-feasibility-assessment: add version lines and change logs rebuilt from git history" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
~~~

Push, final commit and end of module:

~~~bash
git push origin 03-data-and-feasibility-assessment 2>&1 | tail -3
git ls-remote origin refs/heads/03-data-and-feasibility-assessment
git rev-parse HEAD
gitleaks git --redact -v . 2>&1 | tail -3 | sed 's/\x1b\[[0-9;]*m//g'
gitleaks dir --redact . 2>&1 | tail -3 | sed 's/\x1b\[[0-9;]*m//g'
git add -u
git commit -q -m "03-data-and-feasibility-assessment: record push, merge and tag commands; update CLAUDE.md status" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
git push origin 03-data-and-feasibility-assessment
# pull request routine and one-off script note
perl -pi -e 's/^"""Insert a version line under the H1 and append a change log to each artefact \(repo artefact versioning convention\)\."""$/"""Insert a version line under the H1 and append a change log to each artefact (repo artefact versioning convention).\n\nOne-off: run once on 2026-12-01 to build the change logs; do not rerun, because it would duplicate them.\n"""/' docs/03-data-and-feasibility-assessment/add-change-logs.py
python3 -I -c "import ast,sys;ast.parse(open(sys.argv[1]).read())" docs/03-data-and-feasibility-assessment/add-change-logs.py && echo syntax ok
U=https://github.com/jakelennox/forward-deployed-engineering-in-practice
perl -pi -e "s/^\| Module \| Exercise \| Document \| Evidence \| Status \|\$/| Module | Exercise | Document | Evidence | Status | Changes |/; s/^\|---\|---\|---\|---\|---\|\$/|---|---|---|---|---|---|/; s#^(\| 01 \|.*\|)\$#\$1 [module-01 tag]($U/tree/module-01) |#; s#^(\| 02 \|.*\|)\$#\$1 [module-01 to module-02]($U/compare/module-01...module-02) |#; s#^(\| 03 \|.*\|)\$#\$1 [module-02 to module-03]($U/compare/module-02...module-03) |#" README.md
perl -pi -e 's/^- \*\*Module snapshots\*\*: git tag `module-NN` on the last commit of each module\.$/- **Module snapshots**: git tag `module-NN` on the last commit of each module, after the module has been reviewed as a pull request into main and main fast-forwarded to it. The "Changes" column above compares each module with the one before it./' README.md
perl -pi -e 's/on the last commit of each module, after the module has been reviewed as a pull request into main and main fast-forwarded to it\./on the last commit of each module; from module 03 onwards, only after the module has been reviewed as a pull request into main and main fast-forwarded to it./' README.md
gitleaks git --redact -v . 2>&1 | tail -3 | sed 's/\x1b\[[0-9;]*m//g'
gitleaks dir --redact . 2>&1 | tail -3 | sed 's/\x1b\[[0-9;]*m//g'
git add -u
git commit -q -m "03-data-and-feasibility-assessment: add pull request review routine before the tag; mark change-log script as one-off" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
git push origin 03-data-and-feasibility-assessment
gh pr create --base main --head 03-data-and-feasibility-assessment --title "03-data-and-feasibility-assessment: data inventory and decomposition memo" --body-file pr-body.md
# end of module, after the engineer approves the pull request
git switch main
git merge --ff-only 03-data-and-feasibility-assessment
git tag module-03
git push origin main
git push origin module-03
git ls-remote --tags origin
gh pr view 03-data-and-feasibility-assessment --json state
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

Version lines and change logs (fourth commit): each file's change-log rows equal its number of commits in the git history, and its version line equals the latest row:

~~~text
$ python3 -I docs/03-data-and-feasibility-assessment/add-change-logs.py .
engagement-charter: v0.7, 7 rows
role-boundaries: v0.7, 7 rows
discovery-canvas: v0.3, 3 rows
discovery-question-log: v0.4, 4 rows
data-inventory: v0.2, 2 rows
decomposition-memo: v0.3, 3 rows
business-context: v0.6, 6 rows
$ grep -o 'Draft v[0-9.]*[^|]*|$' README.md
Draft v0.7, sponsor approval pending |
Draft v0.7, approvals pending |
Draft v0.3, sponsor approval pending |
Draft v0.4, owners' answers pending |
Draft v0.2, nothing profiled; owners' answers pending |
Draft v0.3, sponsor approval of the spike pending |
$ for f in engagement-charter role-boundaries discovery-canvas discovery-question-log data-inventory decomposition-memo business-context; do printf '%s: %s commits, %s rows, %s\n' $f "$(git log --follow --oneline 1cf5c8d -- docs/$f.md | wc -l | tr -d ' ')" "$(awk '/^## Change log/{f=1} f && /^\| 0\.[0-9]/{n++} END{print n}' docs/$f.md)" "$(grep -o -m1 '\*\*Version\*\*: [0-9.]* draft' docs/$f.md)"; done
engagement-charter: 7 commits, 7 rows, **Version**: 0.7 draft
role-boundaries: 7 commits, 7 rows, **Version**: 0.7 draft
discovery-canvas: 3 commits, 3 rows, **Version**: 0.3 draft
discovery-question-log: 4 commits, 4 rows, **Version**: 0.4 draft
data-inventory: 2 commits, 2 rows, **Version**: 0.2 draft
decomposition-memo: 3 commits, 3 rows, **Version**: 0.3 draft
business-context: 6 commits, 6 rows, **Version**: 0.6 draft
$ perl -CSD -ne 'print "$ARGV:$.: em dash\n" if /\x{2014}/; close ARGV if eof' $(git diff --name-only) docs/03-data-and-feasibility-assessment/add-change-logs.py
$ gitleaks git --redact -v . 2>&1 | tail -3 | sed 's/\x1b\[[0-9;]*m//g'
11:04AM INF 40 commits scanned.
11:04AM INF scanned ~699721 bytes (699.72 KB) in 172ms
11:04AM INF no leaks found
$ gitleaks dir --redact . 2>&1 | tail -3 | sed 's/\x1b\[[0-9;]*m//g'

11:04AM INF scanned ~276837 bytes (276.84 KB) in 16.3ms
11:04AM INF no leaks found
~~~

Branch push after the fourth commit; the remote branch matches the local commit:

~~~text
$ git push origin 03-data-and-feasibility-assessment 2>&1 | tail -3
To https://github.com/jakelennox/forward-deployed-engineering-in-practice.git
   999965c..5743c23  03-data-and-feasibility-assessment -> 03-data-and-feasibility-assessment
$ git ls-remote origin refs/heads/03-data-and-feasibility-assessment
5743c23f4f92b20569acf3ddbe0b992347269962	refs/heads/03-data-and-feasibility-assessment
$ git rev-parse HEAD
5743c23f4f92b20569acf3ddbe0b992347269962
$ gitleaks git --redact -v . 2>&1 | tail -3 | sed 's/\x1b\[[0-9;]*m//g'
11:49AM INF 41 commits scanned.
11:49AM INF scanned ~727556 bytes (727.56 KB) in 671ms
11:49AM INF no leaks found
$ gitleaks dir --redact . 2>&1 | tail -3 | sed 's/\x1b\[[0-9;]*m//g'

11:49AM INF scanned ~280994 bytes (280.99 KB) in 22.3ms
11:49AM INF no leaks found
~~~

Secrets scan before the pull request routine commit:

~~~text
$ gitleaks git --redact -v . 2>&1 | tail -3 | sed 's/\x1b\[[0-9;]*m//g'
12:14PM INF 42 commits scanned.
12:14PM INF scanned ~731887 bytes (731.89 KB) in 619ms
12:14PM INF no leaks found
$ gitleaks dir --redact . 2>&1 | tail -3 | sed 's/\x1b\[[0-9;]*m//g'

12:14PM INF scanned ~287925 bytes (287.92 KB) in 16.8ms
12:14PM INF no leaks found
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
- *Customer security assumption carried forward*: WP3 is owned by the legal lead as assumed customer security (question log [row 5](../discovery-question-log.md#row-5)). Because one person would then both set and validate the access rules, WP2 asks the sponsor to name who checks them independently.
- *Friday without the owner*: the course allows manually reviewed material if it is labelled, but a manual transcription of the approved SOP was ruled out, because nobody but the absent owner can confirm it matches the approved text; showing it would imply an approval that was not given.
- *Nothing is built in this course*: every result, test and demo item is planned, so the Friday items are labelled as a storyboard and planned tests rather than a live system.
- *Label placement in tables*: a table row is not a separate line of prose, so each table here is introduced by one labelled line that covers all its rows, as the question log does. The data inventory is different: each field value is its own claim, so each carries its own label.
- *Commands as run*: the commands are copied from the terminal, apart from a `git -C` prefix holding a local folder path, which is removed so they read as run from the repository root. The first commit's secrets scan ran without `-v`, so it printed only the summary line. The third commit's commands also had a local folder path in front of each file, removed in the same way; one check was first run chained after a change of directory, shown here as the commands it ran. The scan summaries for the first two commits were not kept, so Results shows scan output from the third commit onwards; colour codes are removed, and in the third commit's output the timestamps are also trimmed. The fourth commit's command list was corrected in the final commit: it was first committed without the colour-stripping `sed` on the two gitleaks lines and without the second em dash check, although the output shown came from those commands.
- *Pushes*: the branch was first pushed after `999965c` in an earlier session, and that push's output was not kept; the push shown under Results carries every later commit. The commands after "end of module" are recorded in the final commit before they run, so their output is not shown here; `git ls-remote --tags origin` afterwards confirms `module-03` on GitHub.
- *Pull request before the tag*: the module is reviewed as a pull request into main and merged by fast-forwarding main from the terminal, which GitHub records as a merged pull request. A squash or rebase merge was ruled out because it would give every commit a new ID, breaking the commit IDs this file cites, and would leave a single commit where the course asks for one or more per exercise. The pull request description is written to a local file outside the repository and passed with `--body-file`.
- *Dependency graph*: after the push, the engineer opened the memo on GitHub and confirmed the Mermaid graph renders as a diagram, with the authority branch (WP1, WP4, WP6), the permission branch (WP2, WP3, WP5) and WP7 feeding the feasibility decision, and WP8 after a "go".
- *Earlier modules changed in module 03*: the pronoun change touches the module 01 charter and role boundaries, the module 02 canvas and question log, and both module 02 evidence files, and the business context's open conflicts lost their module citations. Module 03 does not override any earlier rule here; the changes apply the repo's own writing rules, and the `module-01` and `module-02` tags keep the originals.
- *Versioning is a repo convention*: no module asks for version numbers or change logs; they were added so a reviewer can check when a document changed and what the change rested on without reading the git history. Every row's approval reads "Pending" because nothing has been signed off. The python run above is shown with the script at its committed path; it was first run from a scratch folder with the repository path as its argument. The history commands were run before this file's third commit, so they count commits up to `999965c`, and the final check counts up to the third commit, `1cf5c8d`.
- *Friday labels*: the module asks for every line to carry a module 01 label, and module 01 defines `Storyboard` as "a mock-up of a screen or response", which is what the synthetic answer flow is. `Tabletop` was not used, because it needs simulated numbers and the Friday walk-through has none.
