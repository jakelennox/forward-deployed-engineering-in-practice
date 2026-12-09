# Write and rehearse the demo

## Goal
Write a ten-minute, decision-focused demo for *Ask Halyard* that shows a normal answer, a permission boundary and a degraded service, with every screen, response and timing marked as a storyboard, and rehearse it aloud with a timer so the record shows what was actually said, how long it took and what changed.

## Steps taken
1. Recorded the review-pass revisions made to earlier artefacts after the module-05 tag (see [Earlier-module revisions](#earlier-module-revisions) under Results).
2. Added the module's ten key terms to the [glossary](../glossary.md), three rule lines to the [evidence labels](../evidence-labels.md) and five course facts to the [business context](../business-context.md) (v0.10); see [Reference document changes](#reference-document-changes).
3. Chose one audience, the sponsor, and one decision, approval of the timeboxed feasibility spike already requested in the [decomposition memo](../decomposition-memo.md#decision-requested), and wrote both at the top of the [demo script](../demo-script.md).
4. Wrote the stop condition near the top of the script (in "Before you start" from v0.4), linking the incident route in the [role boundaries](../role-boundaries.md).
5. Scripted the seven segments of the course's timing table, each with the starter's fields in the starter's order (the question later moved after the presenter script; see Observations) and each marked "Storyboard".
6. Linked every user-facing reply to the evaluation plan's [fixed wording](../eval-plan.md#fixed-wording) and every gate to its home, instead of restating values.
7. Added the two new artefacts to the check script's list, so their version lines, labels and links are checked.
8. After the engineer's review of the script, applied one label standard across every artefact (see [Label standard](#label-standard)): labels moved to the end of each line in square brackets (later moved to the start, step 10), and lines that only describe a file no longer carry one.
9. Rewrote the script for its reader after the engineer's review (v0.4; see [Script review](#script-review)): a section on how the script is used, the before-you-start rules, and one labelled purpose line per segment with the starter's fields beneath it.
10. After the independent review of the pull request, moved every label to the start of its line or table cell, following module 02's line format (see [Label placement](#label-placement)).
11. Applied the independent pull request review's fixes (see [Pull request review fixes](#pull-request-review-fixes)).
12. Marked the spoken fields in each segment, so the briefing and the words said aloud are told apart (v0.7; see [Pull request review fixes](#pull-request-review-fixes)).
13. Rewrote segment 4 to show its two replies one after the other, as two paths, in place of left and right panels that the screens never show (v0.8).
14. Renamed the spoken fields "Presenter script" and "Question for audience" and placed them next to each other in every segment (v0.9).
15. Made each segment's fields top-level bullets, sharing the purpose line's label under a new evidence labels rule, and named the three paths the demo shows in "What it shows" (v0.10).
16. Rehearsed demo script v0.10 aloud with a timer, alone, as a self-review on 2026-12-04, then raised three questions in role and answered each aloud (see [Rehearsal](#rehearsal)).
17. Applied the changes the questions raised: demo script v0.11, evaluation plan v0.11 (proposed G25 and a shorter degraded-service message) and limitations statement v0.5.
18. Added a rule to `CLAUDE.md` that artefact bullets stay top level unless a course criterion defines the nesting, the rule applied in step 15.

## Commands
~~~bash
for r in main origin/main module-05; do git rev-parse --short "$r"; done
gh pr view 4 --json state,mergedAt,mergeCommit
git switch -c 06-demos-trade-offs-and-expectations
git log --format=%h module-05..780729f -- docs/engagement-charter.md
git diff module-05 780729f --stat
grep -c '^## Segment' docs/demo-script.md
grep -c 'Status\*\*: Storyboard' docs/demo-script.md
grep -c '^- \[\*Storyboard\*[^]]*\] \*\*Purpose\*\*' docs/demo-script.md
grep -o '^## Segment [0-9]: .*' docs/demo-script.md
export HALYARD_OWNER_NAME="$(git config user.name)"
python3 -I docs/checks/halyard_checks.py . --module 06 --owner-name "$HALYARD_OWNER_NAME"
gitleaks git --redact -v .
gitleaks dir --redact .
python3 -I docs/06-demos-trade-offs-and-expectations/move-labels.py . docs/06-demos-trade-offs-and-expectations/labels-removed.txt docs/engagement-charter.md docs/role-boundaries.md docs/discovery-canvas.md docs/discovery-question-log.md docs/data-inventory.md docs/decomposition-memo.md docs/eval-plan.md docs/production-readiness-plan.md docs/adr/0001-permission-aware-policy-pilot.md docs/limitations-statement.md docs/06-demos-trade-offs-and-expectations/communicate-limits-and-negotiate-scope.md
python3 -I docs/06-demos-trade-offs-and-expectations/move-labels.py . docs/06-demos-trade-offs-and-expectations/labels-removed.txt docs/demo-script.md
python3 -I docs/06-demos-trade-offs-and-expectations/labels-to-start.py . docs/06-demos-trade-offs-and-expectations/communicate-limits-and-negotiate-scope.md docs/adr/0001-permission-aware-policy-pilot.md docs/data-inventory.md docs/decomposition-memo.md docs/demo-script.md docs/discovery-canvas.md docs/discovery-question-log.md docs/engagement-charter.md docs/eval-plan.md docs/evidence-labels.md docs/limitations-statement.md docs/production-readiness-plan.md docs/role-boundaries.md
~~~

The move script ran in two passes from a scratch folder, each with its own removal list, and was then committed with both lists merged into one file; only its usage line and a rule that skips the list's comment line changed.

## Results
Taken from: demo script v0.1, v0.3, v0.4, v0.10 and v0.11 (as each section says); evaluation plan v0.11 and limitations statement v0.5 (Rehearsal); evaluation plan v0.12, limitations statement v0.6, question log v0.14, readiness plan v0.10 and discovery canvas v0.11 (Pre-tag review fixes); business context v0.10; decomposition memo v0.5; evaluation plan v0.7; ADR 0001 v0.4; role boundaries v0.10.

### Starting point
~~~text
$ for r in main origin/main module-05; do git rev-parse --short "$r"; done
780729f
780729f
9dcad7d
$ gh pr view 4 --json state,mergedAt,mergeCommit
{"mergeCommit":{"oid":"780729f1f85871bf24fc49c2ec85572c2c62bd46"},"mergedAt":"2026-12-02T16:04:37Z","state":"MERGED"}
~~~
The module branch starts from main at 780729f, not from the module-05 tag, because the review pass ([PR #4](https://github.com/jakelennox/forward-deployed-engineering-in-practice/pull/4)) was merged after the tag.

### Earlier-module revisions
Based on: review pass. Seven commits, 57df497 to 780729f, each starting "review-pass:", changed these files after the module-05 tag; the tag keeps the original versions.

| File | Version at module-05 | Version now | Commits |
|---|---|---|---|
| [Engagement charter](../engagement-charter.md) | 0.10 | 0.11 | a4c1bc5 |
| [Role boundaries](../role-boundaries.md) | 0.9 | 0.10 | a4c1bc5 |
| [Discovery canvas](../discovery-canvas.md) | 0.6 | 0.7 | 2a90bae |
| [Discovery question log](../discovery-question-log.md) | 0.8 | 0.10 | 39ccc48, a4c1bc5 |
| [Data inventory](../data-inventory.md) | 0.4 | 0.5 | bdf85c7 |
| [Decomposition memo](../decomposition-memo.md) | 0.4 | 0.5 | 57df497 |
| [Evaluation plan](../eval-plan.md) | 0.6 | 0.7 | d27a566 |
| [Production readiness plan](../production-readiness-plan.md) | 0.6 | 0.7 | 39ccc48 |
| [ADR 0001](../adr/0001-permission-aware-policy-pilot.md) | 0.3 | 0.4 | d27a566 |
| [README](../../README.md) | n/a | n/a | 780729f: names the helper and check scripts |
| [Check script](../checks/halyard_checks.py) | n/a | n/a | 57df497: checks that each version line's date matches its last change-log row |

Each file's change log states what changed. Every changed artefact now opens with an At a glance block.

The module 05 evidence graded "Owners and separation" as "Met" in the [record-the-architecture-decision](../05-from-prototype-to-production/record-the-architecture-decision.md) checklist. After the review pass that grade reads "Met, risk open ([row 5](../discovery-question-log.md#row-5))": owner strings follow one vocabulary, but the legal lead, as assumed customer security, still both sets and approves access until question log [row 5](../discovery-question-log.md#row-5) names an independent reviewer. The module 05 evidence file is not edited; the grade is recorded here.

### Reference document changes
- **Glossary**: added the key terms Storyboard, Tabletop, Recorded fallback, Degraded, Trade-off, Revisit trigger, Local inference, Throughput, Lexical search and Limitation, verbatim. "Degraded" agrees with the existing "Degraded status", so neither is listed under terms with more than one meaning.
- **Evidence labels**: no new label. Added rules that the course's "storyboard" and "tabletop" markings use the Storyboard and Tabletop labels; that "self-review" and "peer" are rehearsal statuses, not labels; and that no recorded fallback exists. The provisional-rules re-check now covers module 06. In v0.10 of the demo script, a rule that a segment's fields, written as top-level bullets as in the course starter, share the label on the segment's purpose line.
- **Business context** (v0.10): the expanded-pilot challenge; one message for missing and denied evidence; outage is not absence; ticket-model work as later scope; a demo never changes an acceptance threshold.

### Label standard
Based on: the engineer's review of demo script v0.2 on 2026-12-03. Three rule changes, each recorded in [evidence labels](../evidence-labels.md) and `CLAUDE.md`:
- **Which lines carry a label**: only claims, meaning lines about *Halyard*, its people, data, systems or approvals, or the engagement's plans, decisions, results or simulated numbers. Applied course rules and lines mixing a pointer with a claim keep theirs. The course asks to "Label every line" and gives the purpose as "every line you write says how you know it"; a version line or a "how to read this table" line has nothing to know, so its label told the reader nothing.
- **One placement**: the label ends the line in square brackets in every artefact (superseded: labels now start the line; see [Label placement](#label-placement)). The course set two forms (module 01: "End every line with a label in brackets"; module 02: a "line format" with the label first, for the canvas); the engineer chose one form so reviewers and stakeholders read the claim first and find its evidence in the same place in every file. The module tags keep the earlier forms.
- **Artefact**: "the document you would hand the client" (module 01); labels apply to artefacts and to Results answers with no artefact of their own, such as the scope response and decision note.

A line-by-line audit of the 408 labelled lines outside the demo script found 320 claims, 17 applied course rules, 12 mixed lines, 22 metadata lines and 37 that only describe the file. Of those 59 (22 metadata lines and 37 description lines), three were not changed: two show label syntax as examples in the evidence labels file and one introduces course definitions. Labels were removed from the remaining 56, from the four At a glance lines in the module 01 files that the audit had counted as claims, and from three lines in the demo script; [labels-removed.txt](labels-removed.txt) lists all 63. The [move script](move-labels.py) moved every other label. The check script now checks each label's name, source and position, and no longer warns on unlabelled bullets, because whether a line is a claim is a judgement; the pre-tag checklist checks that by hand.

| File | Version before | Version now |
|---|---|---|
| [Engagement charter](../engagement-charter.md) | 0.11 | 0.12 |
| [Role boundaries](../role-boundaries.md) | 0.10 | 0.11 |
| [Discovery canvas](../discovery-canvas.md) | 0.7 | 0.8 |
| [Discovery question log](../discovery-question-log.md) | 0.10 | 0.11 |
| [Data inventory](../data-inventory.md) | 0.5 | 0.6 |
| [Decomposition memo](../decomposition-memo.md) | 0.5 | 0.6 |
| [Evaluation plan](../eval-plan.md) | 0.7 | 0.8 |
| [Production readiness plan](../production-readiness-plan.md) | 0.7 | 0.8 |
| [ADR 0001](../adr/0001-permission-aware-policy-pilot.md) | 0.4 | 0.5 |
| [Limitations statement](../limitations-statement.md) | 0.1 | 0.2 |
| [Demo script](../demo-script.md) | 0.2 | 0.3 |

The Exercise 2 evidence's scope response and decision note were moved to the same form. No claim's wording, label or source changed; three lines that described where labels sit (charter, canvas, data inventory) now say they end the line.

~~~text
$ python3 -I docs/06-demos-trade-offs-and-expectations/move-labels.py . docs/06-demos-trade-offs-and-expectations/labels-removed.txt docs/engagement-charter.md ... (first pass)
docs/engagement-charter.md: moved 42, removed 10
docs/role-boundaries.md: moved 36, removed 10
docs/discovery-canvas.md: moved 48, removed 4
docs/discovery-question-log.md: moved 6, removed 4
docs/data-inventory.md: moved 156, removed 5
docs/decomposition-memo.md: moved 40, removed 4
docs/eval-plan.md: moved 120, removed 8
docs/production-readiness-plan.md: moved 27, removed 6
docs/adr/0001-permission-aware-policy-pilot.md: moved 18, removed 4
docs/limitations-statement.md: moved 1, removed 5
docs/06-demos-trade-offs-and-expectations/communicate-limits-and-negotiate-scope.md: moved 32, removed 0
$ python3 -I docs/06-demos-trade-offs-and-expectations/move-labels.py . docs/06-demos-trade-offs-and-expectations/labels-removed.txt docs/demo-script.md
docs/demo-script.md: moved 71, removed 3
~~~
The charter and role boundaries each show 10 removed: 8 from the audit and 2 At a glance lines.

### Label placement
Based on: the independent review of the pull request on 2026-12-03, which found that module 02 sets the canvas "line format" with the label first, and the engineer's decision that every artefact follows it. The label now starts each line in square brackets, after the bullet and before any field name, or starts its table cell: `- [*Decision* | *Source*: Module 06] Text.` The rule is in [evidence labels](../evidence-labels.md) (Placement) and `CLAUDE.md`. The [placement script](labels-to-start.py) moved every label and changed no claim's wording, label or source; the three lines that describe where labels sit (charter, canvas, data inventory) now say they start the line. The check script now warns on a label at the end of a line, in round brackets, or with text before it.

| File | Version before | Version now |
|---|---|---|
| [Engagement charter](../engagement-charter.md) | 0.12 | 0.13 |
| [Role boundaries](../role-boundaries.md) | 0.11 | 0.12 |
| [Discovery canvas](../discovery-canvas.md) | 0.8 | 0.9 |
| [Discovery question log](../discovery-question-log.md) | 0.11 | 0.12 |
| [Data inventory](../data-inventory.md) | 0.6 | 0.7 |
| [Decomposition memo](../decomposition-memo.md) | 0.6 | 0.7 |
| [Evaluation plan](../eval-plan.md) | 0.8 | 0.9 |
| [Production readiness plan](../production-readiness-plan.md) | 0.8 | 0.9 |
| [ADR 0001](../adr/0001-permission-aware-policy-pilot.md) | 0.5 | 0.6 |
| [Demo script](../demo-script.md) | 0.4 | 0.5 |
| [Limitations statement](../limitations-statement.md) | 0.2 | 0.3 |

~~~text
$ python3 -I docs/06-demos-trade-offs-and-expectations/labels-to-start.py . docs/06-demos-trade-offs-and-expectations/communicate-limits-and-negotiate-scope.md ... docs/role-boundaries.md
docs/06-demos-trade-offs-and-expectations/communicate-limits-and-negotiate-scope.md: moved 32
docs/adr/0001-permission-aware-policy-pilot.md: moved 18
docs/data-inventory.md: moved 156
docs/decomposition-memo.md: moved 40
docs/demo-script.md: moved 14
docs/discovery-canvas.md: moved 48
docs/discovery-question-log.md: moved 6
docs/engagement-charter.md: moved 42
docs/eval-plan.md: moved 120
docs/evidence-labels.md: moved 4
docs/limitations-statement.md: moved 1
docs/production-readiness-plan.md: moved 27
docs/role-boundaries.md: moved 36
~~~
The demo script moved 14, not 71, because the v0.4 rewrite left the segment fields under each labelled purpose line unlabelled. The evidence labels file moved its four provisional rule lines; its rule examples in inline code were edited by hand.

### Script review
Based on: the engineer's review of demo script v0.2 on 2026-12-03, before the rehearsal. The review found the script hard to follow: it was written for three readers at once (the presenter, the sponsor and a reviewer tracing evidence), and every field carried its own label, so each segment read as nine separate claims.
- **Audience and decision kept**: the sponsor, asked to approve the spike. The script now says that its own reader is the presenter, and that the sponsor only sees the screens and hears the quoted words.
- **Structure**: "How this script is used" (what it is, who reads it, what it is for, how to run it), "Before you start" (stop condition, opening, thresholds, reply wording, recordings), then seven segments. Each opens with a labelled purpose line taken from the course's timing table, followed by the starter's fields in the starter's order, unlabelled, as the course's "complete starter for one demo segment" shows them.
- **Wording**: presenter words are plainer and shorter, and segment questions are written as the presenter asks them. The recorded fallback rule now says the presenter calls a recording a recording, never "running now"; it previously said a recording "is never called live".
- **What did not change**: segment headings and time windows, inputs, expected outputs, evidence links, stop rules and the stop condition.

### Demo script checks
Taken from demo script v0.10.
~~~text
$ grep -c '^## Segment' docs/demo-script.md
7
$ grep -c 'Status\*\*: Storyboard' docs/demo-script.md
7
$ grep -c '^- \[\*Storyboard\*[^]]*\] \*\*Purpose\*\*' docs/demo-script.md
7
$ grep -o '^## Segment [0-9]: .*' docs/demo-script.md
## Segment 1: User problem and scope (0:00–1:00)
## Segment 2: Normal lookup (1:00–3:00)
## Segment 3: Permission boundary (3:00–4:30)
## Segment 4: Missing evidence or outage (4:30–6:00)
## Segment 5: Evaluation evidence (6:00–7:30)
## Segment 6: Trade-off and limitation (7:30–9:00)
## Segment 7: Decision and questions (9:00–10:00)
~~~

### Pull request review fixes
Based on: an independent review of the pull request on 2026-12-03, at e878ac5. Each finding was checked against the course text and the files; the engineer approved these fixes.
- **Owner referral could disclose a hidden document**: the human fallback named "the owner to ask for that policy", which, for a denied request, is the owner of the document the user may not see. The course says the assistant "never confirms that a hidden legal document exists… the user sees the same message for both", and HF-INT-01 Q4 adds "Even confirming that a litigation note exists can be a disclosure". The [human fallback](../eval-plan.md#fixed-wording) now names the policy contact for the asker's own team, chosen before any search runs; G04, G05, G07 and G09 forbid any other referral, and G03, G13, G21, G23 and G24 expect the team contact. The [limitations statement](../limitations-statement.md), question log [row 13](../discovery-question-log.md#row-13), the canvas, the memo's Friday demo and segment 4 of the [demo script](../demo-script.md) now say the same.
- **Segment 2 and G02**: G02 is the ops lead asking "What is the current handling SOP?"; segment 2 keeps Priya's question from the interview and now says it is adapted from G02, with the same approved-version check, and is not itself a golden case.
- **First owner answers**: the demo's At a glance block, the decision note and option 1 now cite the memo's set ([row 1](../discovery-question-log.md#row-1), [row 5](../discovery-question-log.md#row-5) and WP3, the legal lead's signed access matrix), as segment 7 already did; the decision note lists the data flow approval ([row 8](../discovery-question-log.md#row-8)) as the week 2 blocker.
- **Exact-word search**: [ADR 0001](../adr/0001-permission-aware-policy-pilot.md) now names the probe set's title, version and section lookups as the slice's exact-word (lexical) cases; the course's code example, an account number, is a rate-card lookup (G03) outside the slice. Segment 6 no longer says the experiment covers code lookups.
- **Smaller fixes**: step 4 above names the stop condition's current place; the scope response splits the "no pilot date" line into a supplied fact and a reading; `CLAUDE.md` lists both one-off label scripts as never to be rerun.
- **Briefing and spoken words**: the review suggested saying aloud that approving the spike approves no pilot; the script said it only in the presenter's briefing. Each segment's spoken fields are now "Presenter (say aloud)" and "Question (ask aloud)", the run rule says only their quoted words are said, and segment 7's spoken words carry the sentence (demo script v0.7). In v0.9 the engineer renamed the two fields "Presenter script" and "Question for audience" and placed them next to each other.

| File | Version before | Version now |
|---|---|---|
| [Evaluation plan](../eval-plan.md) | 0.9 | 0.10 |
| [Limitations statement](../limitations-statement.md) | 0.3 | 0.4 |
| [Discovery question log](../discovery-question-log.md) | 0.12 | 0.13 |
| [Discovery canvas](../discovery-canvas.md) | 0.9 | 0.10 |
| [Decomposition memo](../decomposition-memo.md) | 0.7 | 0.8 |
| [ADR 0001](../adr/0001-permission-aware-policy-pilot.md) | 0.6 | 0.7 |
| [Demo script](../demo-script.md) | 0.5 | 0.7 |

### Rehearsal
Based on: the embedded engineer's self-review rehearsal of [demo script](../demo-script.md) v0.10. Each field records what was done and said; nothing below was said by anyone else.
- **Status**: self-review, spoken aloud, held alone with a timer on 2026-12-04; no peer.
- **Duration**: 9:30 for segments 1 to 7, against the ten minutes planned. Segments were not timed one by one, so no overrun is recorded. The three questions came after the timed run and are not included in it.
- **Questions**: raised by the embedded engineer in the role of each person after the timed run, one per role the course suggests, the first being the supplied challenge; each was answered aloud, untimed.
- **Question 1, sponsor (supplied challenge)**: "Can we include every team, shipment updates and ticket-model training in the same pilot date?" Answer given: weighed which changes in scope could allow some of the additions before answering, cautious that any change in scope would probably move the timeline.
- **Question 2, legal lead**: "Segment 3 shows a mock-up. How will you know that a cached answer, a trace or a log never shows Ana a legal title once something is actually running?" Answer given: permission-based access and leaks are at the top of the analysis for this product, and more than twenty eval cases are designed around them; nothing can be promised, but every effort will be made to implement the security the client requires.
- **Question 3, platform operator**: "If search is slow rather than down, what does Ana see, and who gets the alert?" Answer given: in place of an answer, the engineer questioned whether the degraded message needs "This is a service problem, not a missing document".
- **Changed after the rehearsal**: each change below was raised by a question, not by the timed run.
  - Question 1: segment 7's "If unexpected output appears" now answers a request to widen the scope with option 1 from the [scope response](communicate-limits-and-negotiate-scope.md#scope-response).
  - Question 2: segment 3's evidence line now names log and cache checks, the readiness plan rows that require them and proposed G24.
  - Question 3: segment 4 names the platform duty role for the alert and adds a slow-search answer; the [evaluation plan](../eval-plan.md#proposed-cases) adds proposed G25 (a search that responds only after the time limit) and the degraded-service check covers a timeout as well as an outage; the degraded-service placeholder is shortened to "Ask Halyard cannot search the policy sources right now. Please try again later or contact:" followed by the team contact, and segment 4's presenter script and the [limitations statement](../limitations-statement.md)'s degraded service row follow it.

| File | Version before | Version now |
|---|---|---|
| [Demo script](../demo-script.md) | 0.10 | 0.11 |
| [Evaluation plan](../eval-plan.md) | 0.10 | 0.11 |
| [Limitations statement](../limitations-statement.md) | 0.4 | 0.5 |

- **Segment most likely to go wrong**: Segment 4, unchanged from before the rehearsal; see Observations.

### Pre-tag review fixes
Based on: two independent reviews on 2026-12-04, at e2a7fd1: one against the course text, one for consistency between files. Neither found a blocker. Each finding was checked against the files; the engineer approved these fixes.
- **Decision note blockers**: the data flow approval ([row 8](../discovery-question-log.md#row-8)) comes after a go at the feasibility review, before any real document is indexed (WP8 in the memo), not in spike week 2; [row 8](../discovery-question-log.md#row-8)'s "week 2" counts from the start of discovery.
- **Scope response and owners**: the cut items cite their own rows (users rows [4](../discovery-question-log.md#row-4) and [5](../discovery-question-log.md#row-5), not [row 17](../discovery-question-log.md#row-17)); the legal lead owns the data flow in their own right ([row 8](../discovery-question-log.md#row-8)), not as assumed customer security.
- **Limitations statement**: the degraded service row gives a removal condition; the line mapping the rows to the course's list carries a label.
- **Owner vocabulary**: "ops SME" reads "operations SME", as the role boundaries' owner vocabulary spells it.
- **Labels and sources**: the degraded-service placeholder and the canvas scope recommendation cite Module 06; the decision note's "one page" line, which only describes the note, carries no label.
- **Evidence**: step 5, the push lines, the label audit's arithmetic, the rehearsal Observations, the command order and the release commands now match what happened.

| File | Version before | Version now |
|---|---|---|
| [Evaluation plan](../eval-plan.md) | 0.11 | 0.12 |
| [Limitations statement](../limitations-statement.md) | 0.5 | 0.6 |
| [Discovery question log](../discovery-question-log.md) | 0.13 | 0.14 |
| [Production readiness plan](../production-readiness-plan.md) | 0.9 | 0.10 |
| [Discovery canvas](../discovery-canvas.md) | 0.10 | 0.11 |

### Done When
- **One audience and one decision, seven timed segments marked "storyboard", a stop condition**: [demo script](../demo-script.md), At a glance (Audience, Decision requested), Before you start (Stop condition) and Segments 1 to 7, each with its time window, a Duration line and a Status line reading "Storyboard"; How this script is used (What it shows) names the normal, permission-boundary and degraded paths in segments 2, 3 and 4. Met.
- **Rehearsal duration, at least three questions, peer or self-review**: [Rehearsal](#rehearsal): self-review, 9:30, three questions with the role and answer for each. Met.

## Observations
- *Segment most likely to go wrong in front of a real audience*: Segment 4, missing evidence or outage. Its two replies differ only in wording, and the difference is the point: if a live outage is ever shown, a timeout that falls through to an empty result would read as "no policy exists", one of *Halyard*'s three worst failures, in front of the sponsor. Segment 3 carries the higher stakes, but its expected reply is a single fixed message and its stop rule is unambiguous. The rehearsal kept this view: the platform operator's question added a third state, a slow search, that the script did not cover. The view rests on the questions and the script, not on anything that went wrong in the timed run.
- *Audience and decision differ from the course's sponsor example*: the course suggests asking the sponsor to "Fund a limited policy pilot after source and security approval". The memo says approving the spike "approves no pilot", so the demo asks for the spike, which is the first step on that path; the pilot stays gated on source and security approval.
- *Abstention wording*: the course reports the reply as "the assistant cannot answer from accessible sources". The script links the evaluation plan's fixed wording, which already chose one of the course's two earlier wordings, so a third version is not introduced.
- *Normal lookup on a synthetic SOP*: no SOP is approved (question log [row 1](../discovery-question-log.md#row-1)), so the normal lookup uses a synthetic SOP, labelled as such on screen, as the memo's Friday demo did.
- *Follow-up date*: given as "Proposed: spike week 3 feasibility review", from the memo's timebox, because no course text or question log row gives a calendar date and an invented date would read as agreed.
- *Label rules differ from the course text*: module 01 says "End every line with a label in brackets: (assumption)"; module 02, the later module, gives a "line format" with the label first, for the canvas, so its placement wins, and the engineer applies it to every artefact for one standard across the project. Module 06 says "Label every line", but its own segment starter shows Duration, Status and the other fields unlabelled; the engineer narrowed the rule to claims, so each segment carries one labelled purpose line and its fields stay as the starter shows them.
- *Spoken fields*: the course starter names the fields "Presenter" and "Question", with "If unexpected output appears" between them. The script names them "Presenter script" and "Question for audience" and places the question straight after the presenter script, so the words said to the sponsor sit together and are told apart from the stage directions; every other field keeps the starter's name and order. Each segment also opens with a labelled Purpose line, and segment 7 adds a Follow-up date field, because the course's timing table lists "follow-up date" for that segment.
- *Rehearsal answers*: the answer to question 1 looked for room to add scope, while the recommendation keeps the date by narrowing scope; segment 7 now gives the presenter that answer. The answer to question 2 was a general commitment that did not name the planned checks (G04 across every layer, no_leak 16 of 16, caches and logs behind the permission filter), which is where a legal lead would press; segment 3's evidence line now names G04, the readiness plan's ACLs and Change control rows and proposed G24. The spoken "more than twenty eval cases" overstated the design: nine cases have the no-leak pass type (G04, G05, G07 to G10, G21, G23, G24; see the [golden cases](../eval-plan.md#golden-cases)), although no_leak is scored on every case.
- *Degraded message shortened*: the course requires an outage reply that differs from an empty or denied search ("An outage does not show that the policy does not exist") but sets no words. The engineer judged the sentence "This is a service problem, not a missing document" unnecessary; "right now" and the referral keep the reply apart from the no accessible evidence reply, and the ops lead still approves the final wording (question log [row 13](../discovery-question-log.md#row-13)).
- *No invented peer*: the course says to rehearse alone with a timer if no peer is available and not to invent one, so the three questions are recorded as the engineer's own, raised in each role after the timed run.
- *Owner referral*: segment 4 names the policy contact for Ana's team, not "which owner can supply approved evidence" as the course words it; the reason is in the Exercise 2 evidence's Observations ("Owner referral names the team contact").
- *Push*: the course asks for a push after each exercise; this repository pushes only with the engineer's explicit permission, so the branch was pushed for [PR #5](https://github.com/jakelennox/forward-deployed-engineering-in-practice/pull/5) on the engineer's instruction; only the merge and the module-06 tag remain.
