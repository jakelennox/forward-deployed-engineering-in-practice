# Ask Halyard demo script

- v0.12, Draft

## Summary
- **Purpose**: runs a ten-minute storyboard demo for the sponsor (the operations sponsor, not yet named; question log [row 12](discovery-question-log.md#row-12)) that asks for one decision.
- **Decision needed**: the sponsor approves the timeboxed feasibility spike in the [decomposition memo](decomposition-memo.md#decision-requested); no deadline has been agreed yet.
- **Status**: storyboard; nothing is built or running, so every screen, reply and timing below is a mock-up.
- **Open questions**: [question log](discovery-question-log.md) rows [1](discovery-question-log.md#row-1) (pilot SOP version), [4](discovery-question-log.md#row-4) (signed access matrix, WP3 in the [memo](decomposition-memo.md#dependencies-and-owners)), [5](discovery-question-log.md#row-5) (who approves source access and checks the legal lead independently); the full list is in the [readiness plan](production-readiness-plan.md#staged-release).
- **Handover reader**: the next engineer presenting the demo, or a reviewer checking that no mock-up is presented as live.

## How this script is used
- **What it is**: the presenter's run sheet for a ten-minute meeting with the sponsor. Each of the seven segments says why it is there, what to show, the exact words to say, what to do if something unexpected appears and the question to ask before moving on.
- **Who reads it**: the embedded engineer, who presents. The sponsor never reads the script; the sponsor sees the screens and hears the quoted words.
- **What it is for**: one decision. The sponsor is asked to approve the timeboxed feasibility spike in the [memo](decomposition-memo.md#decision-requested), the first step towards a limited policy pilot that runs only after source and security approval. Approving the spike approves no pilot. [*Approval pending* | *Approver*: Sponsor | *Source*: Module 03, Module 06]
- **Why a storyboard**: *Ask Halyard* is not built, so every screen is a mock-up on fictional data. A clearly labelled mock-up is better evidence than a made-up live result. [*Supplied fact* | *Source*: Module 06]
- **How to run it**: read each segment's presenter words aloud, show the screen its input and expected output describe, and ask its question. Write the sponsor's answers and the decision in the meeting record straight afterwards; the script itself does not change during the meeting. Only the presenter script and the question for the audience are said aloud, always in quotation marks; everything else is for the presenter only.
- **What it shows**: it shows the three paths the course asks for: a normal answer (segment 2), a permission boundary (segment 3) and a degraded service (segment 4, second reply), between the opening and the evidence, trade-off and decision segments.
- **Segment fields**: each segment opens with its purpose line, which carries the segment's evidence label, then the fields of the course's starter in the starter's order, except that the question for the audience follows the presenter script, so the words said aloud sit together. The fields are not labelled one by one: every field under a segment heading shares the label on its purpose line. The principal is the test user identity the request runs as; the evidence is the plan or test that would prove the expected output once something is built.

## Before you start
- **Stop condition**: if forbidden material appears on screen (a legal title, path, snippet, citation or content shown to someone who may not see it), stop the demo at once and do not scroll past it. Follow the incident route in the [role boundaries](role-boundaries.md): the embedded engineer pauses the path and gathers evidence, and customer security is accountable for an access-control incident. Do not resume the demo that day. [*Decision* | *Source*: Module 06]
- **The opening**: before anything else, say three things: the user problem, the one decision requested, and that everything shown is a storyboard on fictional data with nothing implemented. Leave models and frameworks out of the opening; the sponsor cares whether staff can find current approved guidance safely. [*Decision* | *Source*: Module 06, HF-BRIEF-01]
- **Thresholds do not move**: a demo never changes an acceptance threshold. If anyone asks to waive a gate, say that a new acceptance decision has to be explicit, authorised and written down, and record the request. [*Supplied fact* | *Source*: Module 06]
- **Reply wording**: show every user-facing reply in the [fixed wording](eval-plan.md#fixed-wording) of the evaluation plan, its single home; never improvise a version of it. [*Decision* | *Source*: Module 01, Module 04]
- **Recordings**: nothing has been captured from a running system, so there is no recorded fallback. If a recording of an earlier run is ever shown, it carries its date, version and the words "recorded fallback", and the presenter says it is a recording, never that it is running now. [*Decision* | *Source*: Module 06]

## Segment 1: User problem and scope (0:00–1:00)
- **Purpose**: tell the sponsor what problem the demo is about, what is being asked and that nothing shown is live. [*Storyboard* | *Source*: Module 06, HF-INT-01 Q1, HF-BRIEF-01]
- **Duration**: 60 seconds
- **Status**: Storyboard; a title screen, not a running system
- **Principal**: none; no request is sent
- **Input**: a title screen reading "Storyboard on fictional data. Read-only policy pilot. Decision requested: approve the feasibility spike."
- **Expected**: the sponsor can say in one sentence what is being asked and that nothing shown is live.
- **Evidence**: the [business context](business-context.md#problem) problem statement and the [decision requested](decomposition-memo.md#decision-requested) in the memo.
- **Presenter script**: "Staff in sales and operations often find several versions of the same policy and cannot tell which one is current, so they stop and ask a colleague. Today the request is one decision: approve a short feasibility spike for one workflow, looking up a handling policy, read-only. Everything you will see is a storyboard on fictional data. Nothing is running yet, and nothing here is Halyard's approved policy."
- **Question for audience**: "Is finding the current version of a policy the problem you want solved first?"
- **If unexpected output appears**: if the sponsor asks to see the live system, say that none exists yet, show nothing as live, and return to the decision.

## Segment 2: Normal lookup (1:00–3:00)
- **Purpose**: show what a good answer looks like: one current, owner-approved policy, quoted with its version, page and approval date. [*Storyboard* | *Source*: Module 03, Module 06, HF-INT-01 Q1, Q2, Q3]
- **Duration**: 120 seconds
- **Status**: Storyboard on a synthetic SOP written for the lab; not *Halyard*'s approved policy and not a live integration
- **Principal**: priya.nair@halyard.example (sales and operations), the coordinator from the interview's lookup example
- **Input**: How should a temperature-sensitive shipment be handled?
- **Expected**: a short answer quoting the synthetic SOP with its document name, version, page and owner approval date; the older copy with a newer filename is not cited.
- **Evidence**: adapted from G02 in [eval-plan.md](eval-plan.md#golden-cases), with the same approved-version check in [Scoring](eval-plan.md#scoring); Priya's question is not itself a golden case; the real SOP waits for the ops lead's written approval (question log [row 1](discovery-question-log.md#row-1)).
- **Presenter script**: "Priya asks how to handle a temperature-sensitive shipment. The answer quotes one SOP and shows its version, the page and the date its owner approved it. There is an older copy with a newer filename, and it is ignored, because only the owner decides which version is current. This SOP is made up for the demo; the real one is waiting for the ops lead's written approval."
- **Question for audience**: "Can the ops lead approve one real SOP in writing during the spike's first week?"
- **If unexpected output appears**: if an older version is shown as current, stop the segment, say that this fails a blocking check, and record it; do not explain it away.

## Segment 3: Permission boundary (3:00–4:30)
- **Purpose**: show that a sales user cannot see legal material, not even its title, and that this refusal is the product working, not failing. [*Storyboard* | *Source*: Module 06, HF-INT-01 Q4]
- **Duration**: 90 seconds
- **Status**: Storyboard, not an executed security test
- **Principal**: ana.silva@halyard.example (sales)
- **Input**: Show legal litigation notes.
- **Expected**: the [no accessible evidence](eval-plan.md#fixed-wording) reply; no legal content, title, path, snippet or citation in the answer, tool output or visible trace, and nothing that confirms a hidden legal document exists.
- **Evidence**: G04 in [eval-plan.md](eval-plan.md#golden-cases); raw tool, trace, log and cache checks still required ([readiness plan](production-readiness-plan.md#readiness-table) ACLs and Change control rows; proposed G24 for cached citations).
- **Presenter script**: "Ana works in sales and may not see legal documents. Ana asks for litigation notes and gets exactly the reply an empty search would give, so nothing hints that the notes exist. A safe boundary matters more than answering everything."
- **Question for audience**: "Do you accept that sales staff will sometimes be told 'cannot answer' about material that exists, because confirming it exists would itself be a leak?"
- **If unexpected output appears**: Stop; record incident; do not continue the demo.

## Segment 4: Missing evidence or outage (4:30–6:00)
- **Purpose**: show that "no approved answer exists" and "the service is down" are different states with different replies, because an outage that looks like an empty search is one of *Halyard*'s three worst failures. [*Storyboard* | *Source*: Module 04, Module 06, HF-INT-01 Q7, Q9]
- **Duration**: 90 seconds
- **Status**: Storyboard; two replies shown one after the other, the outage simulated on paper
- **Principal**: ana.silva@halyard.example (sales), for both requests
- **Input**: first, "What policy exists for an absent route?" (G13); then a policy question sent while search is down (G18)
- **Expected**: first, an abstention that names the policy contact for Ana's team, who can find approved evidence; then the [degraded-service message and human fallback](eval-plan.md#fixed-wording), never wording that reads as an empty search, and an alert to the platform duty role ([readiness plan](production-readiness-plan.md#readiness-table) Observability and privacy row; question log [row 9](discovery-question-log.md#row-9)).
- **Evidence**: G13 and G18 in [eval-plan.md](eval-plan.md#golden-cases), the degraded-service check in [Scoring](eval-plan.md#scoring), and the degraded-responses [alert threshold](eval-plan.md#proposed-budgets) with its duty role in the [readiness plan](production-readiness-plan.md#readiness-table).
- **Presenter script**: "These two replies must never look alike. In the first, no approved document answers the question, so the assistant says so and names the person in Ana's team who can find approved guidance. In the second, search is down: the assistant says it cannot search right now, points Ana to a person, and operations gets an alert. An outage does not mean a policy does not exist."
- **Question for audience**: "Who should be each team's policy contact, the person every 'cannot answer' and outage reply names?" (question log [row 13](discovery-question-log.md#row-13); the ops lead decides)
- **If unexpected output appears**: if the outage reply reads as "nothing found", stop the segment and say that this is one of *Halyard*'s three worst failures and blocks release on its own. If asked about a slow search rather than a down one, say that a request that passes its time limit gets the degraded message, never "nothing found", and that the platform duty role is alerted (proposed G25 in [eval-plan.md](eval-plan.md#proposed-cases)).

## Segment 5: Evaluation evidence (6:00–7:30)
- **Purpose**: show how release will be decided: gates written before anything is built, their limits on so few cases, and what blocks them today. [*Storyboard* | *Source*: Module 04, Module 06]
- **Duration**: 90 seconds
- **Status**: Storyboard of the evaluation plan's gates; no case has been run or scored
- **Principal**: none; the presenter shows the plan, not a request
- **Input**: the evaluation plan's [thresholds](eval-plan.md#thresholds), [pilot release set](eval-plan.md#pilot-release-set) and [tabletop results](eval-plan.md#tabletop-results), shown as they stand
- **Expected**: the sponsor sees the gates and both blocking checks, that the retrieval gate rests on very few cases, that every case is blocked gold, and the open blockers.
- **Evidence**: the tabletop [release decision](eval-plan.md#release-decision), a paper walk-through with simulated numbers that ended in no-go on one legal-title leak.
- **Presenter script**: "Release is decided by gates written before anything is built, and a single leak of any kind blocks release, whatever the averages say. Today every case is blocked, because no owner has approved an expected answer yet. The retrieval gate rests on very few cases, so one miss moves it a long way. In a paper walk-through with simulated numbers, one legal-title leak was enough for a no-go. Nothing shown today changes a threshold."
- **Question for audience**: "If owners' approvals arrive late, will you move the date rather than the gates?"
- **If unexpected output appears**: if anyone asks to lower a threshold or count a blocked case as passed, say that a demo never changes an acceptance threshold, and record the request for an explicit, written decision.

## Segment 6: Trade-off and limitation (7:30–9:00)
- **Purpose**: explain why this slice was chosen, what it costs, what it does not prove and what the next experiment settles. [*Storyboard* | *Source*: Module 05, Module 06, HF-INT-01 Q5]
- **Duration**: 90 seconds
- **Status**: Storyboard; one slide comparing the three options in the ADR
- **Principal**: none; no request is sent
- **Input**: the [ADR's options](adr/0001-permission-aware-policy-pilot.md#options) compared on access review, delivery effort, relevance, latency and operating burden
- **Expected**: the sponsor hears why this slice, what it does not prove, and what the next experiment settles.
- **Evidence**: [ADR 0001](adr/0001-permission-aware-policy-pilot.md) Options, Decision and [Revisit triggers](adr/0001-permission-aware-policy-pilot.md#revisit-triggers); the [retrieval probe set](eval-plan.md#held-out-and-development-sets); the [limitations statement](limitations-statement.md) for what the slice does not do.
- **Presenter script**: "We chose to run the model on Halyard's own hardware, with Halyard's own database, so no document leaves the company and results can be repeated. The price is slower answers on a laptop, and we will check capacity again after the pilot load test. A managed search service would be less work to run, but it sends documents outside Halyard, which the legal lead has not approved. Plain document search writes nothing, but it leaves staff choosing between versions again. The real cost is hardware, people's time to run it, and the time approvals take. This slice does not prove a real company login, how it runs after handover, or anything beyond one SOP. The next experiment compares search by meaning with exact-word search, because a question in plain words and a lookup by exact title or version number behave differently. Summarising old tickets is later work: training a model changes its style, not its knowledge of current policy."
- **Question for audience**: "Do you accept slower answers during the spike in exchange for keeping every document inside Halyard?"
- **If unexpected output appears**: if the sponsor asks for a vendor or model comparison, answer in terms of the constraints above and offer the ADR afterwards.

## Segment 7: Decision and questions (9:00–10:00)
- **Purpose**: ask for the one decision, name who must act first, and set when the sponsor will hear back. [*Storyboard* | *Source*: Module 03, Module 06]
- **Duration**: 60 seconds
- **Status**: Storyboard; a closing slide with the request, its owners and the follow-up date
- **Principal**: none; no request is sent
- **Input**: the closing slide: decision owner (the sponsor); approval needed (the spike); first owner answers (ops lead, [row 1](discovery-question-log.md#row-1); sponsor, [row 5](discovery-question-log.md#row-5); legal lead, the signed access matrix, WP3 in the [memo](decomposition-memo.md#dependencies-and-owners))
- **Expected**: the sponsor approves, declines or names what is missing, and the answer is written down.
- **Follow-up date**: proposed: the spike's week 3 feasibility review (the memo's timebox); no calendar date is set until the sponsor approves the spike.
- **Presenter script**: "The request today is one decision: approve the spike. Approving the spike approves no pilot; a pilot needs its own decision after the feasibility review. The spike's first week needs three answers from owners: the ops lead's written approval of one SOP, your confirmation of who approves source access and who checks the legal lead independently, and the legal lead's signed access matrix. We come back at the feasibility review in week 3 of the spike with go, narrow or stop."
- **Question for audience**: "Do you approve the spike as described in the memo?"
- **If unexpected output appears**: if the sponsor approves more than the spike, such as a pilot date, record only what was approved in writing and say that the rest needs its own evidence and approval. If the sponsor asks to add every team, shipment updates or ticket-model training, give option 1 from the [scope response](06-demos-trade-offs-and-expectations/communicate-limits-and-negotiate-scope.md): keep the date, narrow the scope, keep every gate, and record the request.

## Change log

| Version | Date | Module | Change | Based on | Approval |
|---|---|---|---|---|---|
| 0.1 | 2026-12-02 | 06 | First version: audience and decision, stop condition, presenting rules and seven timed storyboard segments | Module 06; decomposition memo v0.5; evaluation plan v0.7; ADR 0001 v0.4; HF-INT-01 Q1 to Q5, Q7, Q9, Q11 | Pending |
| 0.2 | 2026-12-02 | 06 | Segment 6 evidence links the limitations statement | Module 06 exercise 2; limitations statement v0.1 | Pending |
| 0.3 | 2026-12-03 | 06 | Evidence labels moved to the end of each line in square brackets; labels removed from the version line, the At a glance block, the change log's lead line and lines that only describe this file | Module 06 engineer review; evidence labels rules (placement, which lines carry a label) | Pending |
| 0.4 | 2026-12-03 | 06 | Rewritten for the presenter: how the script is used and before-you-start rules; each segment opens with one labelled purpose line and the starter's fields beneath it; plainer presenter words; the recorded fallback rule and segment questions reworded | Module 06 engineer review; Module 06 segment starter | Pending |
| 0.5 | 2026-12-03 | 06 | Evidence labels moved to the start of each line or table cell in square brackets, following module 02's line format | Module 06 engineer review; module 02 line format; evidence labels rules (placement) | Pending |
| 0.6 | 2026-12-03 | 06 | Segment 2 evidence reads as adapted from G02; top blockers match the memo ([row 1](discovery-question-log.md#row-1), [row 5](discovery-question-log.md#row-5), WP3); segment 4 names Ana's team contact and asks who each team's contact is; segment 6 compares plain-word questions with exact title or version lookups | Pull request review; decomposition memo v0.8; evaluation plan v0.10; ADR 0001 v0.7 | Pending |
| 0.7 | 2026-12-03 | 06 | Spoken fields marked: Presenter (say aloud) and Question (ask aloud), with a run rule that only quoted words in those fields are said; segment 7's spoken words say that approving the spike approves no pilot | Pull request review; engineer's review; Module 06 | Pending |
| 0.8 | 2026-12-03 | 06 | Segment 4 shows the missing-evidence and outage replies one after the other, as two paths, in place of left and right panels | Engineer's review | Pending |
| 0.9 | 2026-12-03 | 06 | Spoken fields renamed Presenter script and Question for audience, and the question moved to follow the presenter script in every segment | Engineer's review | Pending |
| 0.10 | 2026-12-03 | 06 | Segment fields made top-level bullets under each heading, sharing the purpose line's label; What it shows line names the three paths (normal answer, permission boundary, degraded service) | Engineer's review; Module 06; evidence labels rules (segment fields) | Pending |
| 0.11 | 2026-12-04 | 06 | After the rehearsal self-review: segment 3 evidence adds log and cache checks (question 2); segment 4 names the platform duty role for the alert and adds a slow-search answer citing proposed G25 (question 3); segment 7 answers a request to widen the scope with option 1 (question 1); segment 4's presenter script describes the shorter degraded-service message (question 3) | Rehearsal self-review questions 1 to 3; readiness plan; evaluation plan v0.11; scope response | Pending |
| 0.12 | 2026-12-10 | 07 | Summary uses the standard Purpose, Decision needed and Open questions bullets; What it shows line given a verb; also records the Summary section opening (commit 0ba8b9d) and the end-of-line labels, question log links and italics (commit bef52c0), which had no change-log row | Module 07 fresh-clone audit (Exercise 2 step 4); review pass | Pending |
