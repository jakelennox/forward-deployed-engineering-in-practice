# Create the production readiness plan

## Goal
Make the prototype's shortcuts and the release blockers visible before Ask Halyard reaches real staff: a prototype debt register, a readiness table with evidence, status, owner and a go or no-go consequence for each area, and a four-stage release with an approver and a rollback for each stage.

## Steps taken
1. Created [docs/production-readiness-plan.md](../production-readiness-plan.md) with an introduction naming the handover reader, and a lead line saying nothing is built or verified.
2. Wrote the [prototype debt register](../production-readiness-plan.md#prototype-debt-register): the course's starter row, the course's six other typical shortcuts, and two shortcuts of the embedded engineer's own, one for each worst failure the course's list leaves out (a version chosen by filename, and a search error returned as an empty result). Each row has all six fields and names the stage it blocks.
3. Wrote the [readiness table](../production-readiness-plan.md#readiness-table): the course's ten areas plus "Degraded status and request limits" and "Data flow and egress". The eval gates row links to the evaluation plan's thresholds instead of restating them, and rows that depend on a debt shortcut name it.
4. Added [reliability and recovery proposals](../production-readiness-plan.md#reliability-and-recovery-proposals), because the course asks the plan to state the retry limit, the review cadence and proposed recovery targets; each is labelled approval pending.
5. Completed the [staged release](../production-readiness-plan.md#staged-release) table from the course's starter row, with entry conditions, exit evidence, an approver and a rollback for each of the four stages.
6. Added question log row 19 (recovery targets, their approver and the restore rehearsal) in [docs/discovery-question-log.md](../discovery-question-log.md), raised it to v0.6, and added this exercise's row to the README review index.
7. Before this exercise, the module's key terms, the "not verified" label rule and the course's production facts were added to the [glossary](../glossary.md), [evidence labels](../evidence-labels.md) and [business context](../business-context.md) (v0.9) in their own commit.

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

## Results
Artefact: [docs/production-readiness-plan.md](../production-readiness-plan.md) v0.1.

The three required sections, and nine debt shortcuts with six fields each:

~~~text
$ grep -n '^## ' $P
11:## Prototype debt register
28:## Readiness table
58:## Staged release
70:## Change log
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

Twelve readiness rows, each with a status and a go or no-go consequence (evidence and owner are the second and fourth columns of the same rows):

~~~text
$ sed -n '/^## Readiness table/,/^### Reliability/p' $P | awk -F'|' '/^\| [A-Z]/ && $2 !~ /Area/ {print $2"|"$4"|"$6}'
 Identity | Not verified | No-go for pilot 
 ACLs | Not verified | No-go for shadow evaluation 
 Prompt injection | Not verified | No-go for shadow evaluation 
 Source approval | Not verified; approval pending | No-go for shadow evaluation 
 Ingestion and replay | Not verified | No-go for shadow evaluation 
 Freshness | Not verified | No-go for pilot 
 Eval gates | Not verified; approval pending | No-go for pilot 
 Degraded status and request limits | Not verified | No-go for pilot 
 Observability and privacy | Not verified | No-go for shadow evaluation 
 Data flow and egress | Not verified; approval pending | No-go for shadow evaluation 
 Recovery | Not verified; approval pending | No-go for broader release 
 Ownership | Not verified; approval pending | No-go for broader release; a pilot may run time-boxed by the embedded engineer 
~~~

Four stages, each with an approver (the rollback is the last column of each row):

~~~text
$ sed -n '/^## Staged release/,/^## Change log/p' $P | awk -F'|' '/^\| [0-9]\./ {print $2"|"$5}' | cut -c1-120
 1. Internal synthetic rehearsal | Engineering owner: the embedded engineer during the engagement; platform team lead (t
 2. Approved-source shadow evaluation | Ops lead, Tom Reyes; the legal lead signs the legal boundary tests (row 11) 
 3. Limited read-only pilot | Ops lead, Tom Reyes, with customer security granting source access (assumed: legal lead; r
 4. Broader release, only after acceptance | Ops lead, Tom Reyes, who accepts production use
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
- **At least ten readiness rows, each with evidence required, status, owner and go/no-go consequence**: [Readiness table](../production-readiness-plan.md#readiness-table), twelve rows; the "If missing" column holds the go or no-go consequence.
- **Four stages with approvers and rollbacks**: [Staged release](../production-readiness-plan.md#staged-release).

## Observations
- *Most expensive "not verified" row*: Recovery. Verifying it needs an operator to approve recovery targets and then actually restore the service from backup, with synthetic data, a replay of the approved sources and a reconciliation report. No one has agreed to operate Ask Halyard (question log row 9), so the cost is not only engineering time but a team Halyard has not yet committed, and the rehearsal has to be repeated whenever the index design changes. Identity is a close second, because it needs integration with Halyard's company login, which no course source describes (row 4).
- *Rows added beyond the course's ten areas*: none of the ten covers an outage reported as "no relevant document", one of Halyard's three worst failures, so "Degraded status and request limits" was added. "Data flow and egress" was added because the legal lead names an unapproved external data transfer as a reason to stop a release (HF-INT-01 Q11).
- *Shortcuts added beyond the course's list*: "Approved version chosen by filename" and "Search error returned as an empty result" make the other two worst failures visible as debt with an owner and a gate, rather than only as evaluation cases.
- *Engineering owner*: no course module names an engineering role at Halyard. Module 01 defines the embedded engineer as owning the system end to end, so stage 1, which uses synthetic data only, is approved by the embedded engineer during the engagement and by the platform team lead (to confirm) after handover. Every stage that touches Halyard's documents, staff or production use is approved by a Halyard role.
- *Numbers that are proposals*: the retry limit, dead-letter review cadence and recovery targets have no course source; they are labelled as the embedded engineer's proposals and wait for the platform owner (row 19).
- *Push*: the exercise says to commit and push. The branch is pushed once both exercises are committed, through a pull request into main, as the repository's module routine requires; the push is recorded in the next exercise's evidence.
