# Record the architecture decision

## Goal
Record why the first policy pilot uses permission-aware retrieval in *Halyard*'s own PostgreSQL store rather than a managed search service or plain source search, tied to *Halyard*'s constraints rather than vendor preference, and say what would reopen that choice. Then test the design through a failure: a cached citation that leaks a legal filename after a model upgrade.

## Steps taken
1. Created [docs/adr/0001-permission-aware-policy-pilot.md](../adr/0001-permission-aware-policy-pilot.md) from the course's starter, keeping its headings and its "Proposed; approval pending" status, with the approvers named.
2. Under Options, gave PostgreSQL/pgvector, managed search and non-generative source search one advantage and one drawback each, every one tied to an interview exchange (HF-INT-01 Q1, Q2, Q4, Q5, Q7, Q8, Q10).
3. Under Decision, gave the reasons for the recommendation, recorded hybrid search as the search method with its expected effect and the evaluation evidence that would change it, and named what the decision does not yet cover, including the non-generative fallback with its degraded flag.
4. Rewrote the revisit triggers so each one can be observed: a missed latency budget, retrieval below threshold, a re-index slower than the agreed retirement delay, a changed deployment constraint, and a cached citation served across principals.
5. Added the [citation cache leak tabletop](../production-readiness-plan.md#tabletop-citation-cache-leak) to the readiness plan, with the six required lines, the row that should have caught the leak and a closing outcome line.
6. Answered the design question: the ACLs row covers caches at a stage gate but nothing re-ran it after a model change, so a "Change control: model, prompt, index and cache" row was added to the [readiness table](../production-readiness-plan.md#readiness-table), and the ADR's Consequences and Revisit triggers now describe the cache design. The plan rose to v0.2, and the README review index gained this exercise's row.
7. After the pull request review, the ADR rose to v0.2 (commit 3f444d6): dense and hybrid search are compared on a stated 30-question synthetic retrieval probe set, which also carries the 0.8 revisit trigger; the hybrid example names an SOP version identifier instead of the injection file; Verification cites the [pilot release set](../eval-plan.md#pilot-release-set); Consequences say the ops lead approves each stage and customer IT (assumed: platform team; question log [row 20](../discovery-question-log.md#row-20)) makes the change. The tabletop's re-test now names the five negative permission cases and the cache case as proposed G24 in the [evaluation plan](../eval-plan.md#proposed-cases), joining in GS-0.2 after review (plan v0.3, commit 99786e3).
8. Before the tag, ran the repository's new pre-tag checks (commits a3e6250, 83eb936 and this commit): the [check script](../checks/halyard_checks.py), the written checklist and gitleaks. The checks led to one owner vocabulary in [role boundaries](../role-boundaries.md) applied to every artefact, the cost-per-request budget labelled Assumption, and a security line for the nightly index snapshot in the [readiness plan](../production-readiness-plan.md#readiness-table).

## Commands
The ADR was written in an editor. The tabletop, the change control row and the ADR's cache lines were added with a short Python script whose text is the new lines, visible in this commit's diff. These are the checks, secrets scan and commit:

~~~bash
A=docs/adr/0001-permission-aware-policy-pilot.md; P=docs/production-readiness-plan.md
grep -n '^## ' $A
sed -n '/^## Options/,/^## Decision/p' $A | grep -o -E '^  - \*\*[^*]*\*\*|^    - (Advantage|Drawback)'
sed -n '/^## Revisit triggers/,/^## Change log/p' $A | grep -o '\*\*[^*]*\*\*'
sed -n '/^## Tabletop: citation cache leak/,/^## Change log/p' $P | grep -o '\*\*[^*]*\*\*'
sed -n '/^## Readiness table/,/^### Reliability/p' $P | awk -F'|' '/^\| [A-Z]/ && $2 !~ /Area/' | wc -l
grep -n '^- ' $A $P | grep -v ':- \[\*'
perl -CSD -ne 'print "$ARGV:$.: em dash\n" if /\x{2014}/; close ARGV if eof' $A $P
gitleaks git --redact -v . 2>&1 | tail -3 | sed 's/\x1b\[[0-9;]*m//g'
gitleaks dir --redact . 2>&1 | tail -1 | sed 's/\x1b\[[0-9;]*m//g'
git add README.md docs/production-readiness-plan.md docs/adr/0001-permission-aware-policy-pilot.md docs/05-from-prototype-to-production/record-the-architecture-decision.md
git commit -q -m "05-from-prototype-to-production: add ADR 0001 and citation cache leak tabletop" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
~~~

Pre-tag check, final commit, push, pull request and end of module:

~~~bash
python3 -I docs/checks/halyard_checks.py . --module 05 --owner-name "$HALYARD_OWNER_NAME"
for f in production-readiness-plan adr/0001-permission-aware-policy-pilot discovery-question-log business-context; do printf '%s: %s commits, %s rows, %s\n' $f "$(git log --follow --oneline -- docs/$f.md | wc -l | tr -d ' ')" "$(awk '/^## Change log/{f=1} f && /^\| 0\.[0-9]/{n++} END{print n}' docs/$f.md)" "$(grep -o -m1 '\*\*Version\*\*: [0-9.]* draft' docs/$f.md)"; done
gitleaks git --redact -v . 2>&1 | tail -3 | sed 's/\x1b\[[0-9;]*m//g'
gitleaks dir --redact . 2>&1 | tail -1 | sed 's/\x1b\[[0-9;]*m//g'
git add -u
git commit -q -m "05-from-prototype-to-production: record push, pull request and tag commands; update CLAUDE.md status" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
git push -u origin 05-from-prototype-to-production
gh pr create --base main --head 05-from-prototype-to-production --title "05-from-prototype-to-production: production readiness plan and architecture decision" --body-file pr-body.md
# end of module, after the engineer approves the pull request
git switch main
git merge --ff-only 05-from-prototype-to-production
git tag module-05
git push origin main
git push origin module-05
git ls-remote --tags origin
gh pr view 05-from-prototype-to-production --json state
~~~

## Results
Artefacts: [docs/adr/0001-permission-aware-policy-pilot.md](../adr/0001-permission-aware-policy-pilot.md) v0.2 and the [tabletop section](../production-readiness-plan.md#tabletop-citation-cache-leak) of the readiness plan v0.3 (the outputs below were taken at v0.1 and v0.2; the review revision changed no heading, option, trigger name or tabletop line name).

The ADR's headings, an advantage and a drawback for each option, and five observable revisit triggers:

~~~text
$ grep -n '^## ' $A
7:## Context
14:## Options
26:## Decision
33:## Consequences
39:## Verification
45:## Revisit triggers
53:## Change log
$ sed -n '/^## Options/,/^## Decision/p' $A | grep -o -E '^  - \*\*[^*]*\*\*|^    - (Advantage|Drawback)'
  - **PostgreSQL/pgvector (permission-aware retrieval in Halyard's own store)**
    - Advantage
    - Drawback
  - **External managed search service**
    - Advantage
    - Drawback
  - **Non-generative source search (plain search with no model writing answers)**
    - Advantage
    - Drawback
$ sed -n '/^## Revisit triggers/,/^## Change log/p' $A | grep -o '\*\*[^*]*\*\*'
**Latency budget missed**
**Retrieval below threshold**
**Indexing limit**
**Deployment constraint changed**
**Cache crosses a boundary**
~~~

The tabletop's six required lines, the design answer and the closing outcome, and the readiness table now at thirteen rows:

~~~text
$ sed -n '/^## Tabletop: citation cache leak/,/^## Change log/p' $P | grep -o '\*\*[^*]*\*\*'
**Decision**
**Containment**
**Configuration rollback**
**Cache invalidation**
**Incident owner**
**Re-test required**
**Which row should have caught it**
**Outcome**
$ sed -n '/^## Readiness table/,/^### Reliability/p' $P | awk -F'|' '/^\| [A-Z]/ && $2 !~ /Area/' | wc -l
      13
~~~

Every top-level line carries a label, with no em dashes (both checks printed nothing). The secrets scan before this commit found nothing:

~~~text
$ gitleaks git --redact -v . 2>&1 | tail -3 | sed 's/\x1b\[[0-9;]*m//g'
9:51AM INF 51 commits scanned.
9:51AM INF scanned ~876690 bytes (876.69 KB) in 169ms
9:51AM INF no leaks found
$ gitleaks dir --redact . 2>&1 | tail -1 | sed 's/\x1b\[[0-9;]*m//g'
9:51AM INF no leaks found
~~~

Pre-tag check: each versioned file changed in this module has one change-log row per commit that changed its content (the older files have one commit more than rows, the module 03 commit that added the change logs), and each version line equals its latest row:

~~~text
production-readiness-plan: 2 commits, 2 rows, **Version**: 0.2 draft
adr/0001-permission-aware-policy-pilot: 1 commits, 1 rows, **Version**: 0.1 draft
discovery-question-log: 7 commits, 6 rows, **Version**: 0.6 draft
business-context: 10 commits, 9 rows, **Version**: 0.9 draft
~~~

The same check after the review revision, run on every versioned file the revision changed, before the final evidence commit:

~~~text
eval-plan: 4 commits, 4 rows, **Version**: 0.4 draft
data-inventory: 4 commits, 3 rows, **Version**: 0.3 draft
role-boundaries: 9 commits, 8 rows, **Version**: 0.8 draft
discovery-question-log: 8 commits, 7 rows, **Version**: 0.7 draft
engagement-charter: 10 commits, 9 rows, **Version**: 0.9 draft
discovery-canvas: 6 commits, 5 rows, **Version**: 0.5 draft
production-readiness-plan: 3 commits, 3 rows, **Version**: 0.3 draft
adr/0001-permission-aware-policy-pilot: 2 commits, 2 rows, **Version**: 0.2 draft
~~~

Decision: no-go. The legal filename shown from the cache is a leak, so the better average correctness after the upgrade cannot offset it.

Pre-tag checks, taken from charter v0.10, canvas v0.6, role boundaries v0.9, question log v0.8, data inventory v0.4, memo v0.4, eval plan v0.6, readiness plan v0.6 and ADR v0.3. The check script's summary (the owner and approver list it prints first is trimmed):

~~~text
0 fail, 0 warn
~~~

The change-log check on every file the pre-tag fixes changed, run before this commit (the readiness plan's sixth row lands in this commit; older files have one extra commit, the module 03 commit that added change logs):

~~~text
engagement-charter: 11 commits, 10 rows, **Version**: 0.10 draft
discovery-canvas: 7 commits, 6 rows, **Version**: 0.6 draft
role-boundaries: 10 commits, 9 rows, **Version**: 0.9 draft
discovery-question-log: 9 commits, 8 rows, **Version**: 0.8 draft
data-inventory: 5 commits, 4 rows, **Version**: 0.4 draft
decomposition-memo: 5 commits, 4 rows, **Version**: 0.4 draft
eval-plan: 6 commits, 6 rows, **Version**: 0.6 draft
production-readiness-plan: 5 commits, 6 rows, **Version**: 0.6 draft
adr/0001-permission-aware-policy-pilot: 3 commits, 3 rows, **Version**: 0.3 draft
~~~

The written checklist:
- **The three worst failures**: a permission leak has no_leak at 16 of 16 in the [pilot release set](../eval-plan.md#pilot-release-set), the legal-lead stop condition and the legal lead as incident owner; an obsolete policy quoted as current has the approved-version check on G02, G12 and G20, owned by the ops lead; an outage shown as "no relevant document" has G18's degraded-service check and the "Search error returned as an empty result" shortcut, which blocks the pilot. Met.
- **Gates can be passed**: a perfect system passes stage 1 on synthetic files (no_leak 16 of 16; answer scores reported, not gated); the release-set thresholds are reachable once owners approve gold, which stage 2 already requires; stages 2 to 4 add owner actions, not impossible scores. Met.
- **Cases in scope**: 16 cases run in the slice; G01, G03, G16 and G19 are listed as not run, outside the slice, with their sources; G10 is scored as an injection test only. Met.
- **Rules versus cases**: the approved-version check and G12 agree, because the superseded version stays as labelled history; proposed G21 to G24 join only in GS-0.2, so the freeze rule holds. Met.
- **Fact-home drift**: threshold values appear only in the evaluation plan, apart from stage 1's "16 of 16", which links the release set and matches it. Met.
- **Owners and separation**: owner and approver strings now follow the owner vocabulary. The legal lead is accountable in 8 readiness areas and both sets and approves access; the readiness plan's concentration-of-control line and question log [row 5](../discovery-question-log.md#row-5) record this. Met.
- **Term collisions**: no new terms in this revision; "Source approval (access)" and "Source approval (current version)" are qualified. Met.
- **First screen**: not met; no artefact has an At a glance block yet (see Observations).
- **Handover**: question log rows [11](../discovery-question-log.md#row-11) and [20](../discovery-question-log.md#row-20) each name an owner, evidence, a date and the consequence if unanswered. Met.
- **Security**: caches, citations and logs sit under the ACLs row; traces sit under the data-flow row; the nightly index snapshot gained its line in this commit; injection is covered by the Prompt injection row and G10. Met.
- **Stale evidence**: the script's denominator check and the change-log check above were re-run on the current files. Met.
- **Reviewer walk**: the script found every relative link and anchor resolves; the Done When items are mapped below. Met.

Where each Done When item for this exercise is met:

- **The ADR has context, three options each with an advantage and a drawback tied to a constraint, decision, consequences, verification and observable revisit triggers**: [ADR 0001](../adr/0001-permission-aware-policy-pilot.md), sections [Context](../adr/0001-permission-aware-policy-pilot.md#context), [Options](../adr/0001-permission-aware-policy-pilot.md#options), [Decision](../adr/0001-permission-aware-policy-pilot.md#decision), [Consequences](../adr/0001-permission-aware-policy-pilot.md#consequences), [Verification](../adr/0001-permission-aware-policy-pilot.md#verification) and [Revisit triggers](../adr/0001-permission-aware-policy-pilot.md#revisit-triggers).
- **The tabletop ends in no-go, names containment, rollback, cache invalidation, owner and re-test, and says which row should have caught the leak**: [Tabletop: citation cache leak](../production-readiness-plan.md#tabletop-citation-cache-leak).
- **Both evidence files exist in docs/05-from-prototype-to-production/**: this file and [create-the-production-readiness-plan.md](create-the-production-readiness-plan.md).
- **Everything is pushed and the tag module-05 is on GitHub**: the push, pull request and tag commands are recorded in the final commit; the tag follows the pull request review.

## Observations
- *The question a reader is most likely to ask in a year*: "Is the reason we rejected managed search still true?" The main drawback of a managed service is that documents leave *Halyard*, which the legal lead has not approved (HF-INT-01 Q5), and its main advantage is that someone else runs it while the platform team has not agreed to (Q10). Both are open question log rows (8 and 9), so a reader in a year should check those rows first; either answer changing is a revisit trigger.
- *The model upgrade was not the cause*: the leak came from a cache keyed without the principal, and the upgrade only exposed it. Rolling back the model would have left the leaked copy in place, which is why the tabletop keeps configuration rollback and cache invalidation as separate steps.
- *Why a row was added*: the ACLs row already asks for caches to follow the permission rules, so it would have caught the flaw at the first release. It is checked once at a stage gate, and no row tied a model, prompt or index change to cache invalidation and a re-run, so the change control row fills that gap. The fix also stops a cache from serving a superseded policy version after an update, *Halyard*'s second worst failure.
- *"Ends in no-go"*: the course's step lists Decision first among the six lines, while Done When says the section "ends in no-go". The Decision line comes first and a closing Outcome line repeats the no-go, so the section meets both readings.
- *Search method*: hybrid search is the embedded engineer's expectation, not a measured result; the ADR names the comparison that would replace it, on a 30-question synthetic retrieval probe set of development cases. The pilot release set has only 5 retrieval cases, where one miss moves the rate by 0.2, and the held-out acceptance set may not be used for tuning (the evaluation plan's [dataset freeze](../eval-plan.md#dataset-freeze)), so neither can carry the comparison.
- *The memo's option scores*: the [decomposition memo](../decomposition-memo.md#options) scores clean-up 12 and retrieval 11 in total, yet recommends retrieval. The memo itself resolves this: retrieval adds the page-cited answer and safe abstention that clean-up cannot give, and a score cannot outweigh a blocker. This ADR adds the reasons tied to *Halyard*'s constraints (permission check inside the query, nothing leaving *Halyard*). The memo's table is unchanged, because the repository revises earlier-module artefacts only where new course content supersedes a line, and module 05 compares a different set of options.
- *Pre-tag checks and their timing*: the repository adopted cross-artefact checks during this module's review. Module 05 meets the mechanical ones before its tag; the At a glance block and the two independent reviews start in module 06, because adding them now would revise every artefact again after the pull request review.
- *Earlier-module artefacts changed in the pre-tag pass*: the charter, role boundaries, canvas, question log, data inventory and memo were revised as a review pass (owner strings only), each with a change-log row; their earlier tags keep the originals. The charter's line "Production use: accepted by the operations lead" keeps that wording because it restates module 01's text, "The operations lead accepts production use".
- *Versions after 0.9*: the charter reached 0.10, because each change adds 1 to the minor number and nothing is approved, so no file reaches 1.0.
- *Glossary and label changes*: none in this revision.
- *Push and tag*: the commands after the final commit are recorded before they run, so their output is not shown here; the pull request description is passed from a local file outside the repository. The exercise says to commit, push and then tag. The branch is pushed once both exercises are committed and reviewed as a pull request into main; the tag `module-05` follows the engineer's approval, as the repository's module routine requires.
