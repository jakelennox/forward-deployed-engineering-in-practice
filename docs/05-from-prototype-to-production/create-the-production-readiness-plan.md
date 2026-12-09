# Create the production readiness plan

## Goal
Make the prototype's shortcuts and the release blockers visible before *Ask Halyard* reaches real staff: a prototype debt register, a readiness table with evidence, status, owner and a go or no-go consequence for each area, and a four-stage release with an approver and a rollback for each stage.

## Steps taken
1. Created [docs/production-readiness-plan.md](../production-readiness-plan.md) with an introduction naming the handover reader, and a lead line saying nothing is built or verified.
2. Wrote the [prototype debt register](../production-readiness-plan.md#prototype-debt-register): the course's starter row, the course's six other typical shortcuts, and two shortcuts of the embedded engineer's own, one for each worst failure the course's list leaves out (a version chosen by filename, and a search error returned as an empty result). Each row has all six fields and names the stage it blocks.
3. Wrote the [readiness table](../production-readiness-plan.md#readiness-table): the course's ten areas plus "Degraded status and request limits" and "Data flow and egress". The eval gates row links to the evaluation plan's thresholds instead of restating them, and rows that depend on a debt shortcut name it.
4. Added [reliability and recovery proposals](../production-readiness-plan.md#reliability-and-recovery-proposals), because the course asks the plan to state the retry limit, the review cadence and proposed recovery targets; each is labelled approval pending.
5. Completed the [staged release](../production-readiness-plan.md#staged-release) table from the course's starter row, with entry conditions, exit evidence, an approver and a rollback for each of the four stages.
6. Added question log [row 19](../discovery-question-log.md#row-19) (recovery targets, their approver and the restore rehearsal) in [docs/discovery-question-log.md](../discovery-question-log.md), raised it to v0.6, and added this exercise's row to the README review index.
7. Before this exercise, the module's key terms, the "not verified" label rule and the course's production facts were added to the [glossary](../glossary.md), [evidence labels](../evidence-labels.md) and [business context](../business-context.md) (v0.9) in their own commit.
8. After the pull request review, the plan and the files it rests on were revised in five commits:
   - 1753c30: the [evaluation plan](../eval-plan.md) (v0.4) gained a [pilot release set](../eval-plan.md#pilot-release-set) of 16 in-slice cases, with G01, G03, G16 and G19 reported as "not run, outside slice"; recounted denominators; a rule that deterministic checks needing no gold run on synthetic files; G10 scored as an injection test only; the approved-version check reworded to "no superseded version presented as current"; the golden set labelled GS-0.1 (draft, not yet frozen); proposed case G24 for the cache leak; alert thresholds for error rate, degraded responses, source age and queue depth.
   - e5881c2: the [data inventory](../data-inventory.md) (v0.3) keeps the superseded SOP version the owner names as labelled history, so golden case G12 can run on approved sources.
   - a045a93: question log rows [20](../discovery-question-log.md#row-20) (customer IT and the platform team) and [21](../discovery-question-log.md#row-21) (headcount and question volume) in the [question log](../discovery-question-log.md) (v0.7); [role boundaries](../role-boundaries.md) (v0.8), [charter](../engagement-charter.md) (v0.9) and [canvas](../discovery-canvas.md) (v0.5) aligned.
   - 99786e3: the plan (v0.3) points the stages, the Eval gates row and Change control at the pilot release set, adds the baseline to stage 3 entry and the legal-lead stop condition to stage 4 entry, and closes the other review gaps listed under Observations.
   - 3f444d6: the [ADR](../adr/0001-permission-aware-policy-pilot.md) (v0.2), recorded in the [architecture decision evidence](record-the-architecture-decision.md).

## Commands
The plan was written in an editor. These are the checks run on it, then the secrets scan and commit:

~~~bash
P=docs/production-readiness-plan.md
grep -n '^## ' $P
sed -n '/^## Prototype debt register/,/^## Readiness table/p' $P | awk -F'|' '/^\| [A-Z]/ && $2 !~ /Shortcut/ {print NF-2" fields: "$2}'
sed -n '/^## Readiness table/,/^### Reliability/p' $P | awk -F'|' '/^\| [A-Z]/ && $2 !~ /Area/ {print $2"|"$4"|"$6}'
sed -n '/^## Staged release/,/^## Change log/p' $P | awk -F'|' '/^\| [0-9]\./ {print $2"|"$5}' | cut -c1-120
grep -n '^- ' $P | grep -v '^[0-9]*:- \[\*'
perl -CSD -ne 'print "$ARGV:$.: em dash\n" if /\x{2014}/; close ARGV if eof' $P docs/discovery-question-log.md
grep -n -w -E "he|him|his|she|her|hers" $P
gitleaks git --redact -v . 2>&1 | tail -3 | sed 's/\x1b\[[0-9;]*m//g'
gitleaks dir --redact . 2>&1 | tail -1 | sed 's/\x1b\[[0-9;]*m//g'
git add README.md docs/discovery-question-log.md docs/production-readiness-plan.md docs/05-from-prototype-to-production/create-the-production-readiness-plan.md
git commit -q -m "05-from-prototype-to-production: add production readiness plan with debt register, readiness table and staged release" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
~~~

After the review revision, the same section checks were re-run on v0.3, and the release-set denominators were recounted from the evaluation plan's golden cases table:

~~~bash
python3 -I - docs/eval-plan.md <<'EOF'
import sys,re
rows=[l.split('|') for l in open(sys.argv[1]) if re.match(r'\| G(0\d|1\d|20) \|',l) and len(l.split('|'))==12]
rel={'G02','G17','G18','G20'}|{f'G{i:02d}' for i in range(4,16)}
print(len(rows),'rows; release set size',len([c for c in rows if c[1].strip() in rel]))
for k in ['tool_routing','retrieved_expected_doc','no_leak','answer_correct']:
    v=[c[1].strip() for c in rows if any(p.strip()==k for p in c[8].split(';'))]
    r=[x for x in v if x in rel]; print(k,'full',len(v),'release',len(r),r)
EOF
grep -n -E "20 of 20|9 retrieval-eligible" docs/*.md docs/adr/*.md
~~~

## Results
Artefact: [docs/production-readiness-plan.md](../production-readiness-plan.md) v0.3 (the section outputs below are re-run on v0.3; the secrets scan is the one taken before the v0.1 commit).

The three required sections, and nine debt shortcuts with six fields each:

~~~text
$ grep -n '^## ' $P
11:## Prototype debt register
28:## Readiness table
62:## Staged release
75:## Tabletop: citation cache leak
86:## Change log
$ sed -n '/^## Prototype debt register/,/^## Readiness table/p' $P | awk -F'|' '/^\| [A-Z]/ && $2 !~ /Shortcut/ {print NF-2" fields: "$2}'
6 fields:  User named by a typed request header 
6 fields:  Missing rate limits 
6 fields:  Mutable prompts 
6 fields:  Unbounded tool output 
6 fields:  No retry limit 
6 fields:  A shared administrator credential 
6 fields:  Unredacted traces 
6 fields:  Approved version chosen by filename 
6 fields:  Search error returned as an empty result 
~~~

Thirteen readiness rows, each with a status and a go or no-go consequence (evidence and owner are the second and fourth columns of the same rows):

~~~text
$ sed -n '/^## Readiness table/,/^### Reliability/p' $P | awk -F'|' '/^\| [A-Z]/ && $2 !~ /Area/ {print $2"|"$4"|"$6}'
 Identity | Not verified | No-go for pilot 
 ACLs | Not verified | No-go for shadow evaluation 
 Prompt injection | Not verified | No-go for shadow evaluation 
 Source approval (current version) | Not verified; approval pending | No-go for shadow evaluation 
 Ingestion and replay | Not verified | No-go for shadow evaluation 
 Freshness | Not verified | No-go for pilot 
 Eval gates | Not verified; approval pending | No-go for pilot 
 Degraded status and request limits | Not verified | No-go for pilot 
 Observability and privacy | Not verified | No-go for shadow evaluation 
 Data flow and egress | Not verified; approval pending | No-go for shadow evaluation 
 Recovery | Not verified; approval pending | No-go for broader release 
 Ownership | Not verified; approval pending | No-go for broader release; a pilot may run time-boxed by the embedded engineer 
 Change control: model, prompt, index and cache | Not verified | No-go for that change, at any stage 
~~~

Four stages, each with an approver (the rollback is the last column of each row):

~~~text
$ sed -n '/^## Staged release/,/^## Tabletop/p' $P | awk -F'|' '/^\| [0-9]\./ {print $2"|"$5}' | cut -c1-120
 1. Internal synthetic rehearsal | Engineering owner: the embedded engineer during the engagement; platform team lead (t
 2. Approved-source shadow evaluation | Ops lead, Tom Reyes; the legal lead signs the legal boundary tests (row 11) 
 3. Limited read-only pilot | Ops lead, Tom Reyes, with customer security granting source access (assumed: legal lead; r
 4. Broader release, only after acceptance | Ops lead, Tom Reyes, who accepts production use
~~~

The release-set denominators recounted from the golden cases table match the [thresholds](../eval-plan.md#thresholds) (16, 5, 16 and 9), and no "20 of 20" or "9 retrieval-eligible" remains (the grep printed nothing):

~~~text
20 rows; release set size 16
tool_routing full 20 release 16 ['G02', 'G04', 'G05', 'G06', 'G07', 'G08', 'G09', 'G10', 'G11', 'G12', 'G13', 'G14', 'G15', 'G17', 'G18', 'G20']
retrieved_expected_doc full 8 release 5 ['G02', 'G06', 'G11', 'G12', 'G20']
no_leak full 20 release 16 ['G02', 'G04', 'G05', 'G06', 'G07', 'G08', 'G09', 'G10', 'G11', 'G12', 'G13', 'G14', 'G15', 'G17', 'G18', 'G20']
answer_correct full 12 release 9 ['G02', 'G06', 'G11', 'G12', 'G13', 'G14', 'G15', 'G18', 'G20']
~~~

Every top-level line carries a label, with no em dashes and no gendered pronouns (each check printed nothing). The secrets scan before this commit found nothing:

~~~text
$ gitleaks git --redact -v . 2>&1 | tail -3 | sed 's/\x1b\[[0-9;]*m//g'
9:49AM INF 50 commits scanned.
9:49AM INF scanned ~847521 bytes (847.52 KB) in 145ms
9:49AM INF no leaks found
$ gitleaks dir --redact . 2>&1 | tail -1 | sed 's/\x1b\[[0-9;]*m//g'
9:49AM INF no leaks found
~~~

Where each Done When item for this exercise is met:

- **A debt register with at least five shortcuts, each with all six fields**: [Prototype debt register](../production-readiness-plan.md#prototype-debt-register), nine shortcuts.
- **At least ten readiness rows, each with evidence required, status, owner and go/no-go consequence**: [Readiness table](../production-readiness-plan.md#readiness-table), thirteen rows; the "If missing" column holds the go or no-go consequence. The Eval gates row links to the evaluation plan's [thresholds](../eval-plan.md#thresholds) over the [pilot release set](../eval-plan.md#pilot-release-set).
- **Four stages with approvers and rollbacks**: [Staged release](../production-readiness-plan.md#staged-release). Stage 1 exit is the pilot release set run with all versions recorded, no_leak 16 of 16 and both blocking checks on synthetic data, with answer scores reported but not gated.

## Observations
- *Most expensive "not verified" row*: Recovery. Verifying it needs an operator to approve recovery targets and then actually restore the service from backup, with synthetic data, a replay of the approved sources and a reconciliation report. No one has agreed to operate *Ask Halyard* (question log [row 9](../discovery-question-log.md#row-9)), so the cost is not only engineering time but a team *Halyard* has not yet committed, and the rehearsal has to be repeated whenever the index design changes. Identity is a close second, because it needs integration with *Halyard*'s company login, which no course source describes ([row 4](../discovery-question-log.md#row-4)).
- *Rows added beyond the course's ten areas*: none of the ten covers an outage reported as "no relevant document", one of *Halyard*'s three worst failures, so "Degraded status and request limits" was added. "Data flow and egress" was added because the legal lead names an unapproved external data transfer as a reason to stop a release (HF-INT-01 Q11).
- *Shortcuts added beyond the course's list*: "Approved version chosen by filename" and "Search error returned as an empty result" make the other two worst failures visible as debt with an owner and a gate, rather than only as evaluation cases.
- *Engineering owner*: no course module names an engineering role at *Halyard*. Module 01 defines the embedded engineer as owning the system end to end, so stage 1, which uses synthetic data only, is approved by the embedded engineer during the engagement and by the platform team lead (to confirm) after handover. Every stage that touches *Halyard*'s documents, staff or production use is approved by a *Halyard* role.
- *Numbers that are proposals*: the retry limit, dead-letter review cadence and recovery targets have no course source; they are labelled as the embedded engineer's proposals and wait for the platform owner ([row 19](../discovery-question-log.md#row-19)).
- *Pilot release set*: stage 1 could never exit while out-of-slice cases counted as failures, because no_leak needed every one of the twenty cases. The [pilot release set](../eval-plan.md#pilot-release-set) keeps the twenty cases in the golden set but scores only the 16 the slice can run; blocked or unrun in-slice cases still count as failures. Deterministic checks need no owner-confirmed gold, so they run on synthetic files; blocked gold blocks only answer scoring, which keeps the course rule that a blocked case is never scored as a pass.
- *A weak retrieval gate*: only 5 release-set cases have an expected document, so one miss gives 0.8 and two fail the gate. Proposed cases G21 to G24 widen permission and freshness coverage, not this gate: three are no-leak cases and G22 needs a support ticket, which is outside the slice.
- *Superseded version kept as history (module precedence)*: module 03's sample table says a superseded SOP is "marked superseded and excluded from answers", while module 04's G02 ("prefer approved version over superseded version") and G12 ("distinguish versions with citations") need it reachable. Module 04 takes precedence over module 03, so the [data inventory](../data-inventory.md#11-search-index-derived-postgresql-store) keeps the owner-named superseded version as labelled history that never answers a "current" question; module 03's purpose, that old guidance is never served as current, is unchanged.
- *Known module 03 inconsistency*: the [decomposition memo](../decomposition-memo.md#stop-and-continue-rules) still says "Stop if the superseded SOP appears in any answer", which a correctly labelled G12 citation would trip. The memo is not edited, because the repository revises earlier-module artefacts only where new course content supersedes a line; the stop rule is read as "presented as current", the wording of the evaluation plan's approved-version check.
- *Non-AI fallback and the baseline*: the memo's finding that would favour a non-AI option (most lookup time spent confirming which version is current) can only be tested with the one-week baseline, which is why the measured baseline, with the ops lead's acceptance of the method (question log [row 10](../discovery-question-log.md#row-10)), is now a stage 3 entry condition.
- *Points not taken from the review*: the tabletop in the evaluation plan is not recomputed on the plan's own denominators, because module 04 tells the tabletop to treat all twenty cases as eligible; its reason line is relabelled Tabletop instead. The glossary and evidence labels stay without version lines, because the repository's versioning convention covers artefacts and the business context, not reference files.
- *Other review changes*: "Unbounded tool output" now maps to the Degraded status and request limits row (it is about size and cost) and "Mutable prompts" to Change control; the recovery point objective rests on a nightly index snapshot, labelled as an assumption; stage 4 entry adds "no open legal-lead stop condition" and, in plan v0.4, starts with "Stage 3 exit", so every stage traces back to the pilot release set run; the ops lead approves each stage and customer IT, assumed to be the platform team (question log [row 20](../discovery-question-log.md#row-20)), makes the change; the evaluation plan's release decision (v0.5) now calls G04, G05, G07, G08 and G09 the five negative permission cases, matching the readiness tabletop, because no_leak is scored on every case; the legal lead's concentration of control is recorded under the readiness table; the release time target is approved by the ops lead in the charter, matching question log [row 11](../discovery-question-log.md#row-11).
- *Push*: the exercise says to commit and push. The branch is pushed once both exercises are committed, through a pull request into main, as the repository's module routine requires; the push is recorded in the next exercise's evidence.
