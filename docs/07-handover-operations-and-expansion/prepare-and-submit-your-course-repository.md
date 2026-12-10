# Prepare and submit your course repository

## Goal
Make the repository reviewable from a fresh clone: a README that says what it contains, its prerequisites and the three submission checks, with a table of each module's evidence folder and tag; a `.gitignore` that keeps build output, dependencies and local `.env` files out; then pass the three checks, tag `module-07` and submit the repository URL.

## Steps taken
1. Updated the [README](../../README.md): prerequisites (Git, a Markdown viewer and gitleaks), the three submission checks as commands, and a "Modules and tags" table linking each module's evidence folder and `module-NN` tag; the review index already links the fourteen documents.
2. Added build output, dependency and tool-cache entries to `.gitignore` (`build/`, `dist/`, `node_modules/`, `__pycache__/`, `*.pyc`, `.venv/`, `venv/`, `.ruff_cache/`); local `.env` files were already ignored, with `.env.example` allowed. No tracked file matches the new entries.
3. Ran the three submission checks from the repository root (see [Results](#results)).
4. Narrowed the repository's Summary rule in CLAUDE.md: the "Decision needed" line names the release stage it blocks only where the readiness plan's staged release gives one; otherwise "no deadline has been agreed yet" is enough. The course does not ask for a stage, so no artefact changed.
5. Switched the Exercise 2 clone (`~/Dev/fdeip-review-clone`) from the module branch to `main` and ran `git pull` on 2026-12-10, which fast-forwarded it from 3b46741 to db23226 (see [Results](#results)). The embedded engineer then followed only the README on GitHub, from the review index to each of the fourteen documents: every link, every table and the Mermaid diagram in the decomposition memo worked, and the question log row links jumped to their rows. The candidate slices were the hardest thing to follow; see [Observations](#observations).
6. Added a "Candidate slices in brief" section above the comparison table in the [expansion recommendation](../expansion-recommendation.md#candidate-slices-in-brief) (v0.3), with one plain line per candidate: what it would let staff do, its verdict and the main reason.
7. Brought the other evidence up to date before the tag: the Exercise 1 runbook heading count (9) and gaps 16 and 17, now resolved, and the Exercise 2 Observations prefix; the [charter](../engagement-charter.md) (v0.15) now ties the pilot to the handling SOP only, as the Exercise 2 audit decided (C3).
8. Pending: tag `module-07`, push the tag, re-run the tag check, confirm the repository is public in a private browser window and submit its URL on the course page.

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
~~~

## Results
Taken from the branch `07-handover-operations-and-expansion` at commit 3e82850, with this exercise's uncommitted changes; the checks are re-run on the final commit before the tag.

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
INF 95 commits scanned.
INF scanned ~1987569 bytes (1.99 MB) in 276ms
INF no leaks found
~~~

- **Check script**: 0 fail, 0 warn.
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

### Done When items this exercise covers
- **README.md links every document and every module folder and tag**: the [review index](../../README.md#review-index) links the fourteen documents, and [Modules and tags](../../README.md#modules-and-tags) links each evidence folder and tag; the `module-07` link resolves after the tag.
- **All three evidence files exist in docs/07-handover-operations-and-expansion/**: this file, [build-and-rehearse-the-handover-pack.md](build-and-rehearse-the-handover-pack.md) and [recommend-evidence-led-expansion.md](recommend-evidence-led-expansion.md).
- **The three checks succeed, seven tags are on GitHub and the URL is submitted**: pending until the tag; the heading loop and gitleaks succeed now.

## Observations
- *Hardest thing for a reviewer to follow*: the candidate slices in the expansion recommendation. The document opened straight into a seven-column table whose cells each hold several facts, never said what a candidate slice is, and left each verdict in the last column. The fix adds a short section above the table that defines the term and gives each candidate, its verdict and the main reason in one line; the table, which follows the course starter, is unchanged.
- **Main merged before this exercise finished**: on 2026-12-10, before the fresh-clone read, main was fast-forwarded from 3b46741 to db23226 and pull request #6 closed as merged, so that the README on GitHub's default branch showed what a reviewer sees. The course asks only to commit, push and tag, so no course step changed; the repository's routine merges only together with the tag. The rest of this exercise goes through a second pull request, and `module-07` goes on its head once main is fast-forwarded to it.
- **Tag check before the tag**: the course expects seven tags, but `module-07` can only exist after this exercise's last commit, so the tag listing above shows six and is re-run after the tag. The listing after the tag and the URL submission are recorded in the module's pull request description, not in a new commit, because a commit after the tag would leave `module-07` off the module's last commit; any reviewer can repeat the listing with the README's tag check.
