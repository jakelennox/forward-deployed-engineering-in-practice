# Prepare and submit your course repository

## Goal
Make the repository reviewable from a fresh clone: a README that says what it contains, its prerequisites and the three submission checks, with a table of each module's evidence folder and tag; a `.gitignore` that keeps build output, dependencies and local `.env` files out; then pass the three checks, tag `module-07` and submit the repository URL.

## Steps taken
1. Updated the [README](../../README.md): prerequisites (Git, a Markdown viewer and gitleaks), the three submission checks as commands, and a "Modules and tags" table linking each module's evidence folder and `module-NN` tag; the review index already links the fourteen documents.
2. Added build output, dependency and tool-cache entries to `.gitignore` (`build/`, `dist/`, `node_modules/`, `__pycache__/`, `*.pyc`, `.venv/`, `venv/`, `.ruff_cache/`); local `.env` files were already ignored, with `.env.example` allowed. No tracked file matches the new entries.
3. Ran the three submission checks from the repository root (see [Results](#results)).
4. Narrowed the repository's Summary rule in CLAUDE.md: the "Decision needed" line names the release stage it blocks only where the readiness plan's staged release gives one; otherwise "no deadline has been agreed yet" is enough. The course does not ask for a stage, so no artefact changed.
5. Switched the Exercise 2 clone (`../fdeip-review-clone`) from the module branch to `main` and ran `git pull` on 2026-12-10, which fast-forwarded it from 3b46741 to db23226 (see [Results](#results)). The embedded engineer then followed only the README on GitHub, from the review index to each of the fourteen documents: every link, every table and the Mermaid diagram in the decomposition memo worked, and the question log row links jumped to their rows. The candidate slices were the hardest thing to follow; see [Observations](#observations).
6. Added a "Candidate slices in brief" section above the comparison table in the [expansion recommendation](../expansion-recommendation.md#candidate-slices-in-brief) (v0.3), with one plain line per candidate: what it would let staff do, its verdict and the main reason.
7. Brought the other evidence up to date before the tag: the Exercise 1 runbook heading count (9) and gaps 16 and 17, now resolved, and the Exercise 2 Observations prefix; the [charter](../engagement-charter.md) (v0.15) now ties the pilot to the handling SOP only, as the Exercise 2 audit decided (C3).
8. Ran the module's two independent pre-tag reviews, one with the course text and one with only the README, the evidence and the commit history, and a planning review that walked every gate, stop rule and owner against the three worst failures. Applied the confirmed findings as earlier-module revisions, each with a change-log row (see [Pre-tag review fixes](#pre-tag-review-fixes)).
9. Added the third module 07 row to the README review index, the check script command with its owner-name option and a link to CLAUDE.md; reworded the `.gitignore` comment for local assistant files; added a CLAUDE.md rule that the course's requirements and criteria win over the repository's own rules.
10. Ran the pre-tag checklist at 9fb40a6: compared every module 07 commit with the change logs it should have added a row to, checked each version line against its last change-log row, searched `docs/` for stale denominators and golden-case ranges, re-ran the three submission checks and checked the repository's visibility (see [Results](#results)).
11. Opened pull request #7 from this branch and fast-forwarded `main` to its head, c141670, which closed it as merged on 2026-12-13; the tag waited for the final review in step 12.
12. Ran a final pre-tag review of the whole repository against every module's Done When items and expected outcomes, and applied its confirmed findings on a new branch, `07-handover-operations-and-expansion-fixes` (see [Final review fixes](#final-review-fixes)); then re-ran the counts and the three submission checks.
13. Pending: open pull request #8 from the fixes branch into `main`, fast-forward `main` and tag with the commands recorded under [Commands](#commands), re-run the tag check, confirm the repository is public in a private browser window and submit its URL on the course page.

## Commands
~~~bash
git ls-files | grep -E '(^|/)(build|dist|node_modules|__pycache__|\.venv|venv)/|\.pyc$'
git ls-remote --tags origin 'module-*'
for f in docs/[0-9][0-9]-*/*.md; do
  for h in "## Goal" "## Steps taken" "## Commands" "## Results" "## Observations"; do
    grep -q "^$h" "$f" || echo "$f is missing: $h"
  done
done
gitleaks git .
export HALYARD_OWNER_NAME="$(git config user.name)"
python3 -I docs/checks/halyard_checks.py . --module 7 --owner-name "$HALYARD_OWNER_NAME"
# Exercise 2 clone, updated for the fresh-clone read
git -C ../fdeip-review-clone switch main
git -C ../fdeip-review-clone pull
git -C ../fdeip-review-clone reflog -3 --date=iso
gh pr view 6 --json state,mergedAt,headRefOid
# Pre-tag checklist (step 10)
gh repo view --json visibility,defaultBranchRef
git rev-list --reverse module-06..HEAD   # each commit's artefact diffs checked for one added change-log row
# Pull request #7 (step 11)
gh pr create --base main --head 07-handover-operations-and-expansion --title "07-handover-operations-and-expansion: pre-tag review fixes and submission" --body-file -
git switch main
git merge --ff-only 07-handover-operations-and-expansion
git push origin main
gh pr view 7 --json state,mergedAt
# Final review fixes (step 12)
git switch -c 07-handover-operations-and-expansion-fixes
# Recorded before they run (step 13)
gh pr create --base main --head 07-handover-operations-and-expansion-fixes --title "07-handover-operations-and-expansion: final review fixes" --body-file -
git switch main
git merge --ff-only 07-handover-operations-and-expansion-fixes
git tag module-07
git push origin main
git push origin module-07
gh pr view 8 --json state
git ls-remote --tags origin
~~~

## Results
Re-run on the branch `07-handover-operations-and-expansion-fixes` on the working tree of the final review fix commit, whose parent is c141670; the gitleaks history scan ran before that commit, so it covers the 99 commits up to c141670. The pre-tag checklist was taken at 9fb40a6 and its version check re-run here. The tag check is re-run after the tag.

- **Tracked files matching the new ignore entries**: none (the `git ls-files` filter prints nothing).
- **Tag listing**: six tags, `module-01` to `module-06`; `module-07` is added at the end of this exercise, and the check is re-run then.

~~~
9698ee9b6e3c82ccac30d4a5a91134a0d44840d7	refs/tags/module-01
3cd111c619c8d44b4e6ef1efa96399806e44f99f	refs/tags/module-02
9ad349d1c867ccf0057cac178b62d17198967090	refs/tags/module-03
b46b5c29f3caba1f98daeafab0c5913834d5b0b3	refs/tags/module-04
9dcad7db6208a2da6652d13e145a080eea340581	refs/tags/module-05
3b4674123d49badf8d3b2dea4d6ca916a1608230	refs/tags/module-06
~~~

- **Heading loop**: prints nothing; all evidence files have the five headings, this one included.
- **gitleaks**: no leaks found.

~~~
INF 99 commits scanned.
INF scanned ~2056166 bytes (2.06 MB) in 361ms
INF no leaks found
~~~

- **Check script**: 0 fail, 0 warn.
- **Repository visibility**: public, with `main` as the default branch.

~~~
{"defaultBranchRef":{"name":"main"},"visibility":"PUBLIC"}
~~~

- **Pre-tag checklist**: every version line equals its last change-log row. Every module 07 commit that changed an artefact added one row, except three commits: 32f7f9f changed only the change-log lead lines, which is not a version, and later rows record 0ba8b9d (Summary sections) and bef52c0 (label placement). The search for stale denominators and golden-case ranges found none.
- **Pull request #7**: merged by the fast-forward push of `main`.

~~~
{"mergedAt":"2026-12-13T08:54:38Z","state":"MERGED"}
~~~

- **Exercise 2 clone**: on `main` at db23226, the same commit as `origin/main`, with a clean working tree.

~~~
db23226 HEAD@{2026-12-10 10:39:11 +0000}: pull: Fast-forward
3b46741 HEAD@{2026-12-10 10:39:10 +0000}: checkout: moving from 07-handover-operations-and-expansion to main
e4d0034 HEAD@{2026-12-09 15:43:17 +0000}: clone: from https://github.com/jakelennox/forward-deployed-engineering-in-practice.git
~~~

- **Pull request #6**: merged before this exercise finished.

~~~
{"headRefOid":"db23226ecbfb1963b7ca24a2e84a2c82b88b1cd7","mergedAt":"2026-12-10T10:38:59Z","state":"MERGED"}
~~~

### Pre-tag review fixes
Each fix changed an earlier artefact; the versions are those after the fix.
- **Leak tests with nothing to leak**: the pilot's test index held no sales-only document and no injection PDF, so G07 and G10 could not fail. Both files now sit in the test index as test samples never cited in an answer ([data inventory](../data-inventory.md#11-search-index-derived-postgresql-store) v0.9, [evaluation plan](../eval-plan.md#pilot-release-set) v0.15).
- **G06 answer score**: G06 was scored on answer_correct from a finance file the inventory keeps for permission tests only. It keeps its routing, retrieval and no_leak checks, answer_correct is n/a, and the answer_correct denominator is 8 in the pilot release set and 11 in the full set (evaluation plan v0.15, data inventory v0.9). G11 and G13 take their gold from question log [row 1](../discovery-question-log.md#row-1), not row 2.
- **Stage 3 could not be entered**: the Freshness row needs proposed G21 and G26, which run only once GS-0.2 is reviewed, and no file named that review. Stage 3 entry now needs GS-0.2 reviewed and frozen, with its reviewers named, plus the training and approved budgets ([readiness plan](../production-readiness-plan.md#staged-release) v0.13).
- **Approving one's own work**: after handover, the platform duty role both restored the service and approved reopening, and no role approved a change going ahead. The ops lead now approves reopening after a service incident and each change's release-set results, and the legal lead signs the no_leak results ([role boundaries](../role-boundaries.md) v0.15, [runbook](../runbook.md) v0.6, readiness plan v0.13). The embedded engineer does incident work during stages 1 and 2 only.
- **Rollbacks**: the stage rollbacks and the readiness plan tabletop restored the configuration without re-applying current access records, the deletion list and the approved-version list; each now runs the runbook's full configuration rollback (readiness plan v0.13).
- **Stage conditions outside their home**: the secrets store (row 22), the ops lead backup (row 23) and the debts marked "Blocks shadow evaluation" are now stage 2 entry conditions, and the boundary tests are signed with the row 5 reviewer (readiness plan v0.13); the baseline risk is due before stage 2 ([handover pack](../handover-pack.md) v0.7).
- **Smaller fixes**: eval manifests are kept in each release run record, with its security line (handover pack v0.7); the exposure review is assigned to customer security, checked by the row 5 reviewer (runbook v0.6); capacity reduction keeps the handling SOP only and the Evidence gate tension names the ops lead as decider (role boundaries v0.15); the memo's only source includes the superseded version, labelled history (memo v0.10); the limitations statement links further policies to the expansion slice (limitations v0.8); the expansion's start conditions and gate approvers (expansion recommendation v0.4); owner strings, the "duty role (before the pilot)" qualifier and the 7-day link (handover pack v0.7, readiness plan v0.13, runbook v0.6).
- **No way for a pilot user to report**: the tabletop starts with Ana reporting a legal filename, but no file said how a pilot user reports, and the escalation channels were closed to users. Users now report to their team's policy contact with the request ID, the policy contact posts it in the platform incident channel, and the runbook names who sends each message ([handover pack](../handover-pack.md#responsibilities-and-coverage) v0.8, [runbook](../runbook.md#rules-for-every-scenario) v0.7).
- **Reopening before hand scoring**: the release set that gates reopening includes answer_correct, which the operations SME scores by hand, and no file said whether reopening waited for it. Reopening now waits for every check, and the recovery time objective includes that scoring; SME cover is asked in question log [row 10](../discovery-question-log.md#row-10) (runbook v0.7, readiness plan v0.14, question log v0.17).
- **Outside coverage hours**: the handover pack limited use to coverage hours with no owner, message or test. The platform duty role sets the hours, the evaluation plan adds an outside-service-hours placeholder, and the readiness plan's Ownership row adds a test request sent outside the hours (evaluation plan v0.16, readiness plan v0.14, question log [row 13](../discovery-question-log.md#row-13)).
- **Canvas sections**: the module 02 Done When says the canvas "has eight sections", but the Summary and About headings had raised it to ten plus the change log. Both are now bold label lines ([discovery canvas](../discovery-canvas.md) v0.13).

### Final review fixes
A final pre-tag review read every module's Done When items against the repository at c141670. Its confirmed findings changed these files; the versions are those after the fix.
- **Row 10 let the pilot run without it**: question log row 10 said the pilot would report correctness and abstention only, while the readiness plan's stage 2 entry needs the operations SME named there; row 10 now says stage 2 does not start. Row 13 now says no pilot, matching the handover pack ([question log](../discovery-question-log.md#row-10) v0.18).
- **Ops lead backup**: the handover pack's row 23 risk said only that approvals wait when the ops lead is away; it now says stage 2 does not start, matching the readiness plan ([handover pack](../handover-pack.md#open-risks) v0.9).
- **GS-0.2 denominators**: the pilot release set and its denominators were defined for GS-0.1 only, while stage 3 needs GS-0.2; freezing GS-0.2 now fixes both, approved by its reviewers ([evaluation plan](../eval-plan.md#dataset-freeze) v0.17).
- **Same doer and approver**: five work packages named one role in both columns without saying why; a line now says the work in each is that owner's own approval or decision ([decomposition memo](../decomposition-memo.md#dependencies-and-owners) v0.11).
- **Evidence**: the Exercise 1 version mentions and counts, the Exercise 2 re-run line, two Exercise 1 Observations on items met differently from the course wording, and the README status of this exercise, which no longer says "pending" at the tagged commit.
- **CLAUDE.md**: the `.claude/rules/` folder it names is described as local assistant rules, not part of the portfolio, because a reviewer cannot open it, and "the learner" now reads "the embedded engineer, played by the course participant".

### Done When items this exercise covers
- **README.md links every document and every module folder and tag**: the [review index](../../README.md#review-index) links the fourteen documents, and [Modules and tags](../../README.md#modules-and-tags) links each evidence folder and tag; the `module-07` link resolves after the tag.
- **All three evidence files exist in docs/07-handover-operations-and-expansion/**: this file, [build-and-rehearse-the-handover-pack.md](build-and-rehearse-the-handover-pack.md) and [recommend-evidence-led-expansion.md](recommend-evidence-led-expansion.md).
- **The three checks succeed, seven tags are on GitHub and the URL is submitted**: pending until the tag; the heading loop and gitleaks succeed now.

## Observations
- *Hardest thing for a reviewer to follow*: the candidate slices in the expansion recommendation. The document opened straight into a seven-column table whose cells each hold several facts, never said what a candidate slice is, and left each verdict in the last column. The fix adds a short section above the table that defines the term and gives each candidate, its verdict and the main reason in one line; the table, which follows the course starter, is unchanged.
- **Main merged before this exercise finished**: on 2026-12-10, before the fresh-clone read, main was fast-forwarded from 3b46741 to db23226 and pull request #6 closed as merged, so that the README on GitHub's default branch showed what a reviewer sees. The course asks only to commit, push and tag, so no course step changed; the repository's routine merges only together with the tag. The rest of this exercise went through pull request #7 and then pull request #8 for the final review fixes, and `module-07` goes on the head of #8 once main is fast-forwarded to it.
- **G06 without an answer score**: module 03 keeps finance documents for the one-way permission test ("legal may read finance"), so G06 cannot be scored on an answer the pilot never gives. Dropping the case instead would remove a permission test, which a scope cut never does; it stays in the release set on its routing, retrieval and no_leak checks.
- **Course over repository rules**: CLAUDE.md now says every module's requirements and criteria win over the repository's own rules. One artefact changed under it: the repository rule that every artefact opens with a Summary heading gave the canvas more than the module 02 Done When item's "eight sections", so module 02 wins, the canvas uses bold Summary and About lines, and CLAUDE.md records the exception.
- **"Label every line" read as every claim line**: modules 02 to 07 say "Label every line", and module 01 says "every line you write says how you know it". The [evidence labels](../evidence-labels.md) rule narrowed in module 06 leaves lines that only describe the document unlabelled, such as Summary bullets and how-to-read lines. Under the course-over-repository rule this narrowing was checked again and kept: a label says how a claim is known, and a line about the document's own layout states no claim, so a label there would carry no information.
- **Eight lines in one canvas section**: module 02 asks for "three to six labelled lines" per canvas section but also places the "two-paragraph scope recommendation" under First slice and exclusions, so that section holds six labelled lines plus the two labelled paragraphs, eight in all. The two instructions cannot both be met word for word; the canvas follows the more specific one.
- **Tag check before the tag**: the course expects seven tags, but `module-07` can only exist after this exercise's last commit, so the tag listing above shows six and is re-run after the tag. The listing after the tag and the URL submission are recorded in the module's pull request description, not in a new commit, because a commit after the tag would leave `module-07` off the module's last commit; any reviewer can repeat the listing with the README's tag check.
