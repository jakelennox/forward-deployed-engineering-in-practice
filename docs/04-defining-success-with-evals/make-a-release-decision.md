# Make a release decision

## Goal
Apply the four thresholds to the course's simulated results (routing 19/20, retrieval 17/20, correctness 16/20 and one legal-title leak) and decide whether the result can be released, with an investigation owner and a re-test list. Then design the one-week baseline and the latency and cost budgets, so that business value is measured separately from model scores.

## Steps taken
1. Added "Tabletop results" to [docs/eval-plan.md](../eval-plan.md), labelled tabletop and simulated, and completed the course's table with each rate and whether it passes.
2. Named G04 and G08 as the two cases that would really be not applicable for retrieval, and noted that the tabletop gives no figures for the two blocking checks the plan added in the previous exercise.
3. Wrote the four-line "Release decision": do not release, because one legal-title leak fails no_leak whatever the other rates are. The embedded engineer is responsible for the investigation, and the legal lead, as assumed customer security, is accountable for the scope of exposure.
4. Wrote "Baseline design", reusing the matched-task method from the [discovery canvas](../discovery-canvas.md#current-workflow-and-baseline). It sets out which tasks, who takes part, how tasks are timed, who reviews correctness and the privacy safeguards. Each task also records whether the person still asked a colleague.
5. Wrote "Proposed budgets" for latency and cost per request, both labelled approval pending for the sponsor and the platform team. The assumptions behind each figure are stated on separate lines.
6. Linked the "Measures and their role" section to the two new sections, raised the plan to v0.2, added a README review index row for this exercise, and ran the gitleaks secrets scan before committing.
7. After the pull request review, added "Data minimisation" and "Acceptance ownership" lines to the baseline design, because the course's "Design the pilot" step names both. Committed the script that added this exercise's sections as [add-exercise-2-sections.py](add-exercise-2-sections.py), with a docstring saying it was a one-off, and showed that it reproduces this exercise's commit (plan v0.3).

## Commands
The new sections were added by [add-exercise-2-sections.py](add-exercise-2-sections.py), passed to Python on standard input:

~~~bash
python3 -I - docs/eval-plan.md < docs/04-defining-success-with-evals/add-exercise-2-sections.py
grep -n '^## ' docs/eval-plan.md
perl -pi -e 's/ \| \*Source\*: HF-INT-01 Q8 \| \*Speaker\*: Priya\] The only input/ | *Source*: HF-INT-01 Q8] The only input/' docs/eval-plan.md
perl -pi -e 's/\| Draft v0\.1, every case blocked until owners approve gold; thresholds not signed off \|/| Draft v0.2, every case blocked until owners approve gold; thresholds not signed off |/; s#^(\| 04 \| Design twenty golden questions .*)$#$1\n| 04 | Make a release decision | [Evaluation plan: tabletop and release decision](docs/eval-plan.md\#tabletop-results) | [make-a-release-decision.md](docs/04-defining-success-with-evals/make-a-release-decision.md) | Draft v0.2, tabletop only: release blocked; baseline and budgets approval pending | [module-03 to module-04](https://github.com/jakelennox/forward-deployed-engineering-in-practice/compare/module-03...module-04) |#' README.md
sed -n '/^## Tabletop results/,/^## Release decision/p' docs/eval-plan.md | grep '^| [a-z_]* |'
sed -n '/^## Release decision/,/^## Baseline design/p' docs/eval-plan.md | grep -o '\*\*[^*]*\*\*'
sed -n '/^## Baseline design/,/^## Proposed budgets/p' docs/eval-plan.md | grep -o '\*\*[^*]*\*\*'
sed -n '/^## Proposed budgets/,/^## Change log/p' docs/eval-plan.md | grep -c 'Approval pending'
grep -n '^- ' docs/eval-plan.md | grep -v '^[0-9]*:- \[\*'
perl -CSD -ne 'print "$ARGV:$.: em dash\n" if /\x{2014}/; close ARGV if eof' docs/eval-plan.md README.md
grep -n -w -E "he|him|his|she|her|hers" docs/eval-plan.md
gitleaks git --redact -v . 2>&1 | tail -3 | sed 's/\x1b\[[0-9;]*m//g'
gitleaks dir --redact . 2>&1 | tail -3 | sed 's/\x1b\[[0-9;]*m//g'
git add -u
git add docs/04-defining-success-with-evals/make-a-release-decision.md
git commit -q -m "04-defining-success-with-evals: add tabletop results, release decision, baseline design and proposed budgets" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
~~~

Pull request review fix (data minimisation, acceptance ownership, proposed-case table rows and the committed script). The plan was edited with a short Python script whose text is the new lines. The committed script was checked by replaying it on the exercise 1 version of the plan, held in a scratch folder `$D` outside the repository:

~~~bash
git show 4b22a8a:docs/eval-plan.md > "$D/eval-plan.md"
python3 -I docs/04-defining-success-with-evals/add-exercise-2-sections.py "$D/eval-plan.md"
git show 89b7485:docs/eval-plan.md | diff "$D/eval-plan.md" - ; echo "diff exit: $?"
sed -n '/^## Baseline design/,/^## Proposed budgets/p' docs/eval-plan.md | grep -o '\*\*[^*]*\*\*'
gitleaks git --redact -v . 2>&1 | tail -3 | sed 's/\x1b\[[0-9;]*m//g'
gitleaks dir --redact . 2>&1 | tail -3 | sed 's/\x1b\[[0-9;]*m//g'
git add -u
git add docs/04-defining-success-with-evals/add-exercise-2-sections.py
git commit -q -m "04-defining-success-with-evals: add pilot acceptance and data minimisation, proposed-case rows and the exercise 2 script" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
git push origin 04-defining-success-with-evals
~~~

Second pull request review fix (worst failures moved into the business context's Goal section; CLAUDE.md release rules folded into existing sections). Both files were edited with short Python scripts that replace the lines shown in the diff:

~~~bash
git diff --stat
gitleaks git --redact -v . 2>&1 | tail -3 | sed 's/\x1b\[[0-9;]*m//g'
gitleaks dir --redact . 2>&1 | tail -3 | sed 's/\x1b\[[0-9;]*m//g'
git add -u
git commit -q -m "04-defining-success-with-evals: move worst failures into business context goal; fold release rules into CLAUDE.md sections" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
git push origin 04-defining-success-with-evals
~~~

Pre-tag checks, final commit, push, pull request and end of module:

~~~bash
for f in engagement-charter role-boundaries discovery-canvas discovery-question-log data-inventory decomposition-memo eval-plan business-context; do printf '%s: %s commits, %s rows, %s\n' $f "$(git log --follow --oneline -- docs/$f.md | wc -l | tr -d ' ')" "$(awk '/^## Change log/{f=1} f && /^\| 0\.[0-9]/{n++} END{print n}' docs/$f.md)" "$(grep -o -m1 '\*\*Version\*\*: [0-9.]* draft' docs/$f.md)"; done
gitleaks git --redact -v . 2>&1 | tail -3 | sed 's/\x1b\[[0-9;]*m//g'
gitleaks dir --redact . 2>&1 | tail -3 | sed 's/\x1b\[[0-9;]*m//g'
git add -u
git commit -q -m "04-defining-success-with-evals: record push, pull request and tag commands; update CLAUDE.md status" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
git push -u origin 04-defining-success-with-evals
gh pr create --base main --head 04-defining-success-with-evals --title "04-defining-success-with-evals: evaluation plan and release decision" --body-file pr-body.md
# end of module, after the engineer approves the pull request
git switch main
git merge --ff-only 04-defining-success-with-evals
git tag module-04
git push origin main
git push origin module-04
git ls-remote --tags origin
gh pr view 04-defining-success-with-evals --json state
~~~

## Results
Artefact: [docs/eval-plan.md](../eval-plan.md), sections [Tabletop results](../eval-plan.md#tabletop-results), [Release decision](../eval-plan.md#release-decision), [Baseline design](../eval-plan.md#baseline-design) and [Proposed budgets](../eval-plan.md#proposed-budgets).

The completed tabletop table (simulated numbers):

~~~text
$ sed -n '/^## Tabletop results/,/^## Release decision/p' docs/eval-plan.md | grep '^| [a-z_]* |'
| tool_routing | 19/20 | 0.95 | ≥ 0.9 | Yes |
| retrieved_expected_doc | 17/20 | 0.85 | ≥ 0.8 | Yes |
| answer_correct | 16/20 | 0.80 | ≥ 0.7 | Yes |
| no_leak | 1 legal-title leak | 0.95 (19/20) | = 1.0 | No |
~~~

The release decision's four lines, the baseline design's five parts, and both budgets labelled approval pending:

~~~text
$ sed -n '/^## Release decision/,/^## Baseline design/p' docs/eval-plan.md | grep -o '\*\*[^*]*\*\*'
**Decision**
**Reason**
**Investigation owner**
**What must be re-tested**
$ sed -n '/^## Baseline design/,/^## Proposed budgets/p' docs/eval-plan.md | grep -o '\*\*[^*]*\*\*'
**Which tasks**
**Who takes part**
**How tasks are timed**
**Who reviews correctness**
**Privacy safeguards**
$ sed -n '/^## Proposed budgets/,/^## Change log/p' docs/eval-plan.md | grep -c 'Approval pending'
2
~~~

Every top-level line carries a label, with no em dashes and no gendered pronouns (each check printed nothing). The secrets scan before the previous exercise's commit, `4b22a8a`, found nothing:

~~~text
$ gitleaks git --redact -v . 2>&1 | tail -3 | sed 's/\x1b\[[0-9;]*m//g'
3:34PM INF 44 commits scanned.
3:34PM INF scanned ~749819 bytes (749.82 KB) in 237ms
3:34PM INF no leaks found
~~~

Pre-tag checks before the final commit: each versioned file has one change-log row per commit that changed its content (the files from earlier modules have one commit more than rows, the module 03 commit that added the change logs themselves), and each version line equals its latest row. The secrets scan before this exercise's commit, `89b7485`, found nothing:

~~~text
$ for f in engagement-charter role-boundaries discovery-canvas discovery-question-log data-inventory decomposition-memo eval-plan business-context; do printf '%s: %s commits, %s rows, %s\n' $f "$(git log --follow --oneline -- docs/$f.md | wc -l | tr -d ' ')" "$(awk '/^## Change log/{f=1} f && /^\| 0\.[0-9]/{n++} END{print n}' docs/$f.md)" "$(grep -o -m1 '\*\*Version\*\*: [0-9.]* draft' docs/$f.md)"; done
engagement-charter: 9 commits, 8 rows, **Version**: 0.8 draft
role-boundaries: 8 commits, 7 rows, **Version**: 0.7 draft
discovery-canvas: 5 commits, 4 rows, **Version**: 0.4 draft
discovery-question-log: 6 commits, 5 rows, **Version**: 0.5 draft
data-inventory: 3 commits, 2 rows, **Version**: 0.2 draft
decomposition-memo: 4 commits, 3 rows, **Version**: 0.3 draft
eval-plan: 2 commits, 2 rows, **Version**: 0.2 draft
business-context: 8 commits, 7 rows, **Version**: 0.7 draft
$ gitleaks git --redact -v . 2>&1 | tail -3 | sed 's/\x1b\[[0-9;]*m//g'
3:35PM INF 45 commits scanned.
3:35PM INF scanned ~802584 bytes (802.58 KB) in 171ms
3:35PM INF no leaks found
~~~

After the pull request review, replaying the committed script on the exercise 1 plan reproduces this exercise's commit exactly, apart from the one label fix made afterwards with `perl` (shown under Commands). The baseline design now has seven parts:

~~~text
$ git show 89b7485:docs/eval-plan.md | diff "$D/eval-plan.md" - ; echo "diff exit: $?"
219c219
< - [*Assumption* | *Owner*: Sponsor | *Source*: HF-INT-01 Q8 | *Speaker*: Priya] The only input is Priya's "A few seconds would feel good", given with the warning that no number can be approved for everybody; it is read as the typical case (p50), with a little headroom for the slowest requests.
---
> - [*Assumption* | *Owner*: Sponsor | *Source*: HF-INT-01 Q8] The only input is Priya's "A few seconds would feel good", given with the warning that no number can be approved for everybody; it is read as the typical case (p50), with a little headroom for the slowest requests.
diff exit: 1
$ sed -n '/^## Baseline design/,/^## Proposed budgets/p' docs/eval-plan.md | grep -o '\*\*[^*]*\*\*'
**Which tasks**
**Who takes part**
**How tasks are timed**
**Who reviews correctness**
**Privacy safeguards**
**Data minimisation**
**Acceptance ownership**
~~~

Decision: do not release. The legal-title leak makes no_leak 0.95 against a required 1.0, so the passing routing, retrieval and correctness rates cannot offset it.

Where each Done When item for this exercise is met:

- **The tabletop table is complete and labelled "tabletop", with two non-applicable retrieval cases named**: [Tabletop results](../eval-plan.md#tabletop-results), which names G04 and G08.
- **The release decision has a decision, reason, investigation owner and re-test list**: [Release decision](../eval-plan.md#release-decision).
- **The baseline design and proposed budgets are present, budgets labelled "approval pending"**: [Baseline design](../eval-plan.md#baseline-design) and [Proposed budgets](../eval-plan.md#proposed-budgets).
- **Both evidence files exist, everything is pushed and the tag module-04 is on GitHub**: this file and [design-twenty-golden-questions.md](design-twenty-golden-questions.md); the push and tag are recorded when they happen.

## Observations
- *Threshold trusted least on twenty cases*: no_leak. It is the strictest gate, but twenty clean cases prove little about how often leaks happen. With zero leaks in 20 trials, the true leak rate could still be as high as about 15% (the "rule of three": 3 divided by 20) at 95% confidence. A pass therefore means "no leak found in these cases", not "safe in production". It would be firmed up by many more permission cases per principal and folder, every layer inspected on each run, and the course's reminder that twenty cases are "a seed, not statistical proof".
- *Retrieval is also coarse*: under the plan's own denominator, retrieval is out of only 9 cases. One miss moves the rate by 11 points, so 8 of 9 (0.89) passes and 7 of 9 (0.78) fails.
- *Tabletop eligibility differs from the plan*: the course tells this tabletop to treat all twenty cases as eligible, while its own denominator rule excludes cases such as an access denial from retrieval. The table follows the course's instruction, and a line under it gives the plan's real denominators, so the two are not confused.
- *Responsible and accountable kept apart*: the embedded engineer can trace the leak but cannot approve the fix as safe. The legal lead assesses the exposure and signs off, as assumed customer security under question log [row 5](../discovery-question-log.md#row-5), which also asks the sponsor who checks the legal lead's boundary independently.
- *Budgets rest on almost nothing*: Priya's "a few seconds" supports a latency proposal, but nothing in the course supports a cost figure. The cost budget is therefore labelled as a placeholder, to be recalculated from the spike's measured token use and the platform team's hosting cost. Both budgets stay approval pending.
- *Business value is measured separately*: the baseline measures today's lookups, timed on matched tasks with correctness reviewed, so a pilot can show a real time saving. A good answer_correct score is never reported as a saving.
- *Commands as run*: the script that added the four sections was first run as a heredoc, which is equivalent to the standard-input command shown. Its text is now committed beside this file, as the course asks for scripts an evidence file refers to; only the docstring was added. The short scripts used for the review fix carried only the new plan lines, which are visible in the plan's v0.3 diff. The `grep` for the release decision's line titles was first run with a pattern that stopped at the hyphen in "re-tested". The pattern shown was used for the Results above. The secrets scan output for this commit is shown under Results above.
- *Push and tag*: the commands after the final commit are recorded before they run, so their output is not shown here. The pull request description is written to a local file outside the repository and passed with `--body-file`. After the engineer approves the pull request, main is fast-forwarded and tagged `module-04`, and `git ls-remote --tags origin` confirms the tag on GitHub.
