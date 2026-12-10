# Prepare and submit your course repository

## Goal
Make the repository reviewable from a fresh clone: a README that says what it contains, its prerequisites and the three submission checks, with a table of each module's evidence folder and tag; a `.gitignore` that keeps build output, dependencies and local `.env` files out; then pass the three checks, tag `module-07` and submit the repository URL.

## Steps taken
1. Updated the [README](../../README.md): prerequisites (Git, a Markdown viewer and gitleaks), the three submission checks as commands, and a "Modules and tags" table linking each module's evidence folder and `module-NN` tag; the review index already links the fourteen documents.
2. Added build output, dependency and tool-cache entries to `.gitignore` (`build/`, `dist/`, `node_modules/`, `__pycache__/`, `*.pyc`, `.venv/`, `venv/`, `.ruff_cache/`); local `.env` files were already ignored, with `.env.example` allowed. No tracked file matches the new entries.
3. Ran the three submission checks from the repository root (see [Results](#results)).
4. Narrowed the repository's Summary rule in CLAUDE.md: the "Decision needed" line names the release stage it blocks only where the readiness plan's staged release gives one; otherwise "no deadline has been agreed yet" is enough. The course does not ask for a stage, so no artefact changed.
5. Switched the Exercise 2 clone (`~/Dev/fdeip-review-clone`) from the module branch to `main` and ran `git pull` on 2026-12-10, which fast-forwarded it from 3b46741 to db23226 (see [Results](#results)). Pending: follow only the README on GitHub, confirm every link works and every table and Mermaid diagram renders, and name and fix the one thing a reviewer would find hardest to follow.
6. Pending: tag `module-07`, push the tag, re-run the tag check, confirm the repository is public in a private browser window and submit its URL on the course page.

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
~~~

## Results
Taken from the branch `07-handover-operations-and-expansion` after commit 214512a, with the README and `.gitignore` changes of this exercise.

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
- **gitleaks**: 93 commits scanned, no leaks found.
- **Check script**: 0 fail, 0 warn.
- **Exercise 2 clone**: on `main` at db23226, the same commit as `origin/main`, with a clean working tree.

~~~
db23226 HEAD@{2026-12-10 10:39:11 +0000}: pull: Fast-forward
3b46741 HEAD@{2026-12-10 10:39:10 +0000}: checkout: moving from 07-handover-operations-and-expansion to main
e4d0034 HEAD@{2026-12-09 15:43:17 +0000}: clone: from https://github.com/jakelennox/forward-deployed-engineering-in-practice.git
~~~

### Done When items this exercise covers
- **README.md links every document and every module folder and tag**: the [review index](../../README.md#review-index) links the fourteen documents, and [Modules and tags](../../README.md#modules-and-tags) links each evidence folder and tag; the `module-07` link resolves after the tag.
- **All three evidence files exist in docs/07-handover-operations-and-expansion/**: this file, [build-and-rehearse-the-handover-pack.md](build-and-rehearse-the-handover-pack.md) and [recommend-evidence-led-expansion.md](recommend-evidence-led-expansion.md).
- **The three checks succeed, seven tags are on GitHub and the URL is submitted**: pending until the tag; the heading loop and gitleaks succeed now.

## Observations
- *Hardest thing for a reviewer to follow*: pending the fresh-clone read on GitHub (step 4).
- **Tag check before the tag**: the course expects seven tags, but `module-07` can only exist after this exercise's last commit, so the tag listing above shows six and is re-run after the tag. The listing after the tag and the URL submission are recorded in the module's pull request description, not in a new commit, because a commit after the tag would leave `module-07` off the module's last commit; any reviewer can repeat the listing with the README's tag check.
