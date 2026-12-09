# Communicate limits and negotiate scope

## Goal
State *Ask Halyard*'s first-slice limits so that each one has a user impact, a mitigation, an owner and a condition for removing it, then answer the sponsor's request to widen the pilot with three scope options that keep the permission and evaluation gates fixed, and a one-page decision note.

## Steps taken
1. Created the [limitations statement](../limitations-statement.md) from the course starter: ten rows covering source coverage, freshness, formats, excluded legal advice, read-only tools, production identity, lab load limits, expected abstention, degraded service and human review, each linking the question log row or evaluation plan section that holds its value.
2. Read the sponsor's challenge and checked each addition against the question log: every team (access rules and permission tests per team), shipment updates ([row 14](../discovery-question-log.md#row-14) for changes, [row 15](../discovery-question-log.md#row-15) for status lookups) and ticket-model training ([row 16](../discovery-question-log.md#row-16)).
3. Wrote the [scope response](#scope-response) with three options, each with a line confirming the gates are unchanged, and recommended one.
4. Wrote the [decision note](#decision-note) with the course's seven headings.
5. Kept the [decomposition memo](../decomposition-memo.md) recommendation, because it has not changed: the read-only handling-policy slice, reached through the spike.
6. Linked the limitations statement from segment 6 of the [demo script](../demo-script.md#segment-6-trade-off-and-limitation-730900) (v0.2).
7. Applied the independent pull request review's fixes, recorded in the Exercise 1 evidence's [Pull request review fixes](write-and-rehearse-the-demo.md#pull-request-review-fixes): the limitations statement's referral rows, the decision note's blockers, option 1's consequence and the split "no pilot date" line.
8. After the demo rehearsal, updated the limitations statement's degraded service row to the shorter degraded-service message and proposed G25 (v0.5), as recorded in the Exercise 1 evidence's [Rehearsal](write-and-rehearse-the-demo.md#rehearsal); the scope response and decision note are unchanged.

## Commands
~~~bash
awk -F' \\| ' '/^\| [A-Z][a-z]/ && !/^\| Limitation/ && !/^\| Version/ {print NF}' docs/limitations-statement.md | sort | uniq -c
grep -c '^#### ' docs/06-demos-trade-offs-and-expectations/communicate-limits-and-negotiate-scope.md
python3 -I docs/checks/halyard_checks.py . --module 06 --owner-name "$HALYARD_OWNER_NAME"
gitleaks git --redact -v .
gitleaks dir --redact .
git push -u origin 06-demos-trade-offs-and-expectations
gh pr create --draft --base main --head 06-demos-trade-offs-and-expectations --title "..." --body-file "..."
gh pr view 5 --json number,isDraft,baseRefName,headRefName,state,createdAt
~~~

## Results
Taken from: limitations statement v0.6; demo script v0.11; evaluation plan v0.12; production readiness plan v0.10; question log v0.14; decomposition memo v0.8 (recommendation unchanged).

### Limitations statement
The [limitations statement](../limitations-statement.md) has ten rows, each with all five starter columns filled plus a label.

~~~text
$ awk -F' \\| ' '/^\| [A-Z][a-z]/ && !/^\| Limitation/ && !/^\| Version/ {print NF}' docs/limitations-statement.md | sort | uniq -c
  10 6
~~~
Ten table rows, each splitting into six fields: the five starter columns and the label.

### Scope response
- **The challenge**: "Can we include every team, shipment updates and ticket-model training in the same pilot date?" [*Supplied fact* | *Source*: Module 06]
- **No pilot date is set yet**: no production date is approved. [*Supplied fact* | *Source*: HF-BRIEF-01]
- **Reading of "the same pilot date"**: whichever date the sponsor sets for the first pilot; the response holds for any date. [*Decision* | *Source*: Module 06]
- **The value**: each addition answers a real need. Every team means legal and finance staff get the same help as sales and ops; shipment updates would save the step that often follows a policy lookup; a ticket summariser would shorten the time spent reading old cases. None of these is a bad idea. [*Decision* | *Source*: Module 06, HF-INT-01 Q1, Q9]
- **Why each needs its own evidence and approval**: [*Decision* | *Source*: Module 06, HF-INT-01 Q4, Q9]
  - **Every team**: each new team brings its own documents and access rules; legal and finance users need their own permission tests and owners' approval of what they may see (rows [5](../discovery-question-log.md#row-5), [17](../discovery-question-log.md#row-17)), and finance and legal documents have no approved owner list.
  - **Shipment updates**: reading shipment status needs the CRM, which has no named data owner ([row 15](../discovery-question-log.md#row-15)) and whose case, G16, is outside the current slice; making changes breaks the read-only boundary the ops lead set, and is already its own discovery item ([row 14](../discovery-question-log.md#row-14)).
  - **Ticket-model training**: tickets have no named owner or approved retention ([row 16](../discovery-question-log.md#row-16)); fine-tuning changes a model's style, not its knowledge of current policy, and needs curated data, privacy controls, held-out evaluation and rollback, so the course treats it as later scope unless feasibility evidence and customer approval say otherwise.
- **Fixed in every option**: the permission and evaluation gates stay exactly as written: the [thresholds](../eval-plan.md#thresholds) and both [blocking checks](../eval-plan.md#scoring) in the evaluation plan, and the stage gates in the [readiness plan](../production-readiness-plan.md#staged-release). No option lowers a threshold, drops a permission or leak test, or counts a blocked case as passed. [*Decision* | *Source*: Module 04, Module 05, Module 06]

#### Option 1: Keep the date and narrow the scope
- The pilot keeps the date and delivers the current slice: a read-only handling-policy lookup over the one approved SOP, for ops and sales coordinators, with cited answers, safe abstention and the degraded message. [*Decision* | *Source*: Module 01, Module 03]
- What is cut, told to the sponsor in writing: legal and finance users, shipment status lookups, shipment changes and ticket summaries; each stays open in the question log (users: rows [4](../discovery-question-log.md#row-4) and [5](../discovery-question-log.md#row-5); status lookups: [row 15](../discovery-question-log.md#row-15); changes: [row 14](../discovery-question-log.md#row-14); ticket summaries: [row 16](../discovery-question-log.md#row-16)). [*Decision* | *Source*: Module 01, Module 06]
- Permission and eval gates: unchanged. [*Decision* | *Source*: Module 06]
- Consequence: the date is realistic only if the spike's first owner answers arrive ([row 1](../discovery-question-log.md#row-1), [row 5](../discovery-question-log.md#row-5) and WP3 in the [memo](../decomposition-memo.md#dependencies-and-owners)); if they do not, the date moves, not the gates. [*Decision* | *Source*: Module 06]

#### Option 2: Expand the scope and re-estimate after discovery
- Run discovery for each addition first (team access rules and owners, the CRM data owner, the ticket owner and retention, the write-capability assessment), then re-estimate the pilot with all of them in it. [*Decision* | *Source*: Module 03, Module 06]
- Permission and eval gates: unchanged. The pilot release set grows to include each addition's cases (for example G16 and G19, now reported as not run, outside slice), and every one of them must meet the same thresholds and blocking checks. [*Decision* | *Source*: Module 04, Module 06]
- Consequence: no date can be given until discovery reports, so the sponsor's date is given up; three or more new owners must answer before anything is estimated. [*Decision* | *Source*: HF-BRIEF-01, Module 06]

#### Option 3: Run a separate timeboxed experiment
- Keep the pilot as in option 1, and run one addition as its own timeboxed experiment on synthetic data, for example a prompted (not fine-tuned) ticket summary on generated tickets, with its own question, timebox, owner and stop rule. [*Decision* | *Source*: Module 03, Module 06]
- Permission and eval gates: unchanged for the pilot; the experiment's results never count towards the pilot's release decision, and it needs its own owner and data rules ([row 16](../discovery-question-log.md#row-16)) before it touches real data. [*Decision* | *Source*: Module 06]
- Consequence: the date holds, but the experiment competes with the spike for the same owners' time and the embedded engineer's days. [*Decision* | *Source*: Module 06]

#### Recommendation
- **Recommend option 1**: keep the date and narrow the scope to the current slice. It keeps the user outcome (a current, approved, cited answer) and is the only option where every gate can be met with evidence that can exist by the date. Option 3 is the natural next step after the spike's feasibility review, once the pilot slice has passed its gates and an owner exists for the addition chosen; running it now would split the owners' time that the spike is already waiting on. [*Decision* | *Source*: Module 01, Module 03, Module 06]

### Decision note
- One page for the sponsor, standing on its own.

#### Requested approval
- Approve option 1: the pilot keeps the date and covers only the read-only handling-policy lookup for ops and sales coordinators, reached through the timeboxed feasibility spike in the [memo](../decomposition-memo.md#decision-requested); every team, shipment updates and ticket-model training stay open as separate items. [*Approval pending* | *Approver*: Sponsor | *Source*: Module 03, Module 06]

#### Evidence shown
- The [demo script](../demo-script.md): a normal lookup, a permission boundary, missing evidence and an outage, all storyboards on synthetic data. [*Storyboard* | *Source*: Module 06]
- The evaluation plan's [tabletop release decision](../eval-plan.md#release-decision), with simulated numbers: no-go on one legal-title leak. [*Tabletop* | *Source*: Module 04]
- The [readiness plan](../production-readiness-plan.md), the [ADR](../adr/0001-permission-aware-policy-pilot.md) and the [limitations statement](../limitations-statement.md), all designed and none verified. [*Planned / not verified* | *Source*: Module 05, Module 06]

#### What it proves
- The design states, before anything is built, what each of the three worst failures looks like, which test catches it and that any one of them blocks release. [*Decision* | *Source*: Module 04, Module 06]
- Every limitation has an owner and a condition for lifting it, so the narrowed scope is a list of open decisions, not silent cuts. [*Decision* | *Source*: Module 06]

#### What it does not prove
- That anything works: no system has run, no case has been scored and every case is blocked gold. [*Planned / not verified* | *Source*: Module 06]
- That a real user can log in, that the pilot SOP is approved, or that anyone will operate the service (rows [1](../discovery-question-log.md#row-1), [4](../discovery-question-log.md#row-4), [9](../discovery-question-log.md#row-9)). [*Requires customer validation* | *Owner*: Sponsor | *Source*: Module 06]
- Anything about the three additions, which have no evidence yet. [*Decision* | *Source*: Module 06]

#### Unresolved blockers
- First, in spike week 1: written approval of the pilot SOP version ([row 1](../discovery-question-log.md#row-1)); who approves source access and checks the legal lead independently ([row 5](../discovery-question-log.md#row-5)); the legal lead's signed access matrix (WP3 in the [memo](../decomposition-memo.md#dependencies-and-owners)). Then, after a go at the feasibility review and before any real document is indexed: the legal lead's data flow approval (WP8 in the memo, [row 8](../discovery-question-log.md#row-8)). The full list is in the [readiness plan](../production-readiness-plan.md#staged-release) and the memo's [register](../decomposition-memo.md#blocker-and-risk-register). [*Requires customer validation* | *Owner*: Ops lead ([row 1](../discovery-question-log.md#row-1)), sponsor ([row 5](../discovery-question-log.md#row-5)), legal lead (WP3, [row 8](../discovery-question-log.md#row-8)) | *Source*: Module 03, Module 05]

#### Owners
- Scope and date: the sponsor. [*Approval pending* | *Approver*: Sponsor | *Source*: Module 01, Module 06]
- Pilot SOP approval and pilot acceptance: the ops lead, Tom Reyes. [*Approval pending* | *Approver*: Ops lead | *Source*: Module 01]
- Access boundary and data flow: the legal lead, Lena Vogel, for the access boundary as assumed customer security ([row 5](../discovery-question-log.md#row-5)) and for the data flow in their own right ([row 8](../discovery-question-log.md#row-8)). [*Approval pending* | *Approver*: Legal lead | *Source*: Module 02, HF-INT-01 Q4]
- The evidence for each gate: the embedded engineer, who approves nothing on *Halyard*'s behalf. [*Decision* | *Source*: Module 01]

#### Next review date
- Proposed: spike week 3 feasibility review (the memo's timebox); no calendar date is set until the sponsor approves the spike. [*Assumption* | *Owner*: Sponsor | *Source*: Module 03]

The scope response and decision note use level-four headings: three options, the recommendation and the seven decision-note headings.

~~~text
$ grep -c '^#### ' docs/06-demos-trade-offs-and-expectations/communicate-limits-and-negotiate-scope.md
11
~~~

### Pre-tag check summary
Run on 2026-12-04, after the pre-tag review fixes; the owner name comes from the shell, never a file.
~~~text
$ python3 -I docs/checks/halyard_checks.py . --module 06 --owner-name "$HALYARD_OWNER_NAME"
Owner/approver strings in use (merge near-duplicates): (list omitted; 31 lines)

0 fail, 0 warn
$ gitleaks git --redact -v .
83 commits scanned.
no leaks found
$ gitleaks dir --redact .
no leaks found
~~~

### Release
The branch was pushed and the draft pull request opened on the engineer's instruction on 2026-12-03; later commits were pushed to it the same way.
~~~text
$ gh pr view 5 --json number,isDraft,baseRefName,headRefName,state,createdAt
{"baseRefName":"main","createdAt":"2026-12-03T12:12:47Z","headRefName":"06-demos-trade-offs-and-expectations","isDraft":true,"number":5,"state":"OPEN"}
~~~
Planned, on the engineer's "tag", and recorded before they run:
~~~bash
git switch main
git merge --ff-only 06-demos-trade-offs-and-expectations
git tag module-06
git push origin main
git push origin module-06
gh pr view 5 --json state
git ls-remote --tags origin
~~~

### Done When
- **At least eight limitations, each with user impact, mitigation, owner and removal condition**: [limitations statement](../limitations-statement.md), ten rows. Met.
- **The scope response with three options and a recommendation, and the decision note with seven headings**: [Scope response](#scope-response) (options 1 to 3 and [Recommendation](#recommendation)) and [Decision note](#decision-note) (Requested approval, Evidence shown, What it proves, What it does not prove, Unresolved blockers, Owners, Next review date). Met.
- **Permission and eval gates are unchanged in every option**: the "Fixed in every option" line, and a "Permission and eval gates: unchanged" line in each option. Met.
- **Everything is pushed and the tag module-06 is on GitHub**: the branch is pushed for [PR #5](https://github.com/jakelennox/forward-deployed-engineering-in-practice/pull/5); the merge and the module-06 tag wait for the engineer's "tag" (see [Release](#release)).

## Observations
- *Limitation a user is most likely to be surprised by*: expected abstention, because a denied request gets the same "cannot answer" reply as an empty search. A user who knows a document exists will read the reply as the assistant failing, not as the boundary working; the reply naming the policy contact for the user's own team is what keeps that user moving.
- *Owner referral names the team contact*: the course asks a missing-source reply to "say which owner can supply approved evidence", and also that a denial and an empty search look the same. A referral chosen from the search result would differ between the two, so the reply names the policy contact for the asker's own team, which is the same in both cases and still reaches a person who can find approved evidence.
- *The memo's recommendation is unchanged*: the course says to update the memo "If your recommendation has changed". It has not: the memo already recommends the read-only handling-policy slice through the spike, and option 1 keeps it; v0.8 changed only the Friday demo's referral wording.
- *"Shipment updates" read two ways*: as reading shipment status (needs the CRM, [row 15](../discovery-question-log.md#row-15)) and as making changes ([row 14](../discovery-question-log.md#row-14)); the response covers both, because the challenge does not say which.
- *Label column*: the course starter has five columns; a sixth gives each row its own evidence label, because the rows rest on different kinds of evidence and the course asks to "Label every line".
- *Degraded service as a tenth row*: not in the course's list, but users meet it as a state separate from abstention, and an outage shown as an empty search is one of *Halyard*'s three worst failures.
- *Next review date*: the course asks to "recommend one with owners and next review date". No course text or question log row gives a calendar date, and the spike is not yet approved, so the date is the memo's proposed week 3 feasibility review; an invented date would read as agreed. The demo's follow-up date follows the same rule.
- *Degraded service removal condition*: the course asks each limitation for "the condition for removing it". Outages cannot be removed outright, so the row is lifted as a limitation once recovery targets are approved, the restore is rehearsed and G18 and proposed G25 pass, while the degraded reply itself stays.
