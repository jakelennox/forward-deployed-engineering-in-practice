# Ask Halyard demo script

- **Version**: 0.3 draft, 2026-12-03; each change is listed in the [change log](#change-log).
- **At a glance**: a ten-minute storyboard demo that asks the sponsor for one decision.
  - **Audience**: the sponsor (operations sponsor, not yet named; question log row 12).
  - **Decision requested**: approve the timeboxed feasibility spike in the [decomposition memo](decomposition-memo.md#decision-requested), the first step towards a limited policy pilot that runs only after source and security approval; no date is set for the decision.
  - **Status**: storyboard; nothing is built or running, so every screen, response and timing below is a mock-up.
  - **Top blockers**: approval of the pilot SOP version (row 1); who approves source access and checks the legal lead independently (row 5); the data flow approval (row 8); all in the [readiness plan](production-readiness-plan.md#staged-release).
  - **Changed in this version**: evidence labels moved to the end of each line; lines that only describe this file no longer carry one.
  - **Handover reader**: the next engineer presenting the demo, or a reviewer checking that no mock-up is presented as live.
- **Stop condition**: if forbidden material (a legal title, path, snippet, citation or content shown to someone who may not see it) appears on screen, the presenter stops the demo at once, does not scroll past it, and follows the incident route in the [role boundaries](role-boundaries.md) (Incident response: the embedded engineer pauses the path and gathers evidence; customer security is accountable for an access-control incident). The demo does not resume that day. [*Decision* | *Source*: Module 06]

## How to present
- A good demo helps a stakeholder make a decision. This one shows three paths, a normal answer, a permission boundary and a degraded service, and ends with one request to the sponsor. [*Decision* | *Source*: Module 06]
- Nothing is running, so every segment is marked "storyboard"; a clearly labelled mock-up is better evidence than a made-up live result. [*Supplied fact* | *Source*: Module 06]
- The opening says three things before anything else: the user problem, the decision requested, and that all material is synthetic, with nothing implemented and everything shown planned. Models and frameworks are not listed in the opening. [*Decision* | *Source*: Module 06, HF-BRIEF-01]
- A demo never changes an acceptance threshold; if the audience asks to waive a gate, the presenter says that a new acceptance decision has to be explicit, authorised and written down, and records the request. [*Supplied fact* | *Source*: Module 06]
- Nothing has been captured from a running system, so no recorded fallback exists; if one is ever shown, it carries its date, version and the words "recorded fallback", and is never called live. [*Decision* | *Source*: Module 06]
- User-facing replies are shown with the [fixed wording](eval-plan.md#fixed-wording) in the evaluation plan, its single home; the script never writes its own version of those messages. [*Decision* | *Source*: Module 01, Module 04]
- Each segment has the course's fields in the course's order: duration, status, principal, input, expected output, evidence, the presenter's exact words, what to do if unexpected output appears, and a question for the audience. [*Decision* | *Source*: Module 06]

## Segment 1: User problem and scope (0:00–1:00)
- **Duration**: 60 seconds. [*Decision* | *Source*: Module 06]
- **Status**: Storyboard; a title screen, not a running system. [*Storyboard* | *Source*: Module 06]
- **Principal**: none; no request is sent. [*Decision* | *Source*: Module 06]
- **Input**: a title screen reading "Storyboard on fictional data. Read-only policy pilot. Decision requested: approve the feasibility spike." [*Decision* | *Source*: Module 06]
- **Expected**: the sponsor can say in one sentence what is being asked and that nothing shown is live. [*Storyboard* | *Source*: Module 06]
- **Evidence**: the [business context](business-context.md#problem) problem statement and the [decision requested](decomposition-memo.md#decision-requested) in the memo. [*Planned / not verified* | *Source*: Module 03, HF-BRIEF-01]
- **Presenter**: "Staff in sales and operations find several versions of the same policy and cannot tell which one is current, so they stop and ask a colleague. Today the request is one decision: approve a short feasibility spike for one workflow, a read-only handling-policy lookup. Everything shown is a storyboard on fictional data. Nothing is running yet, and nothing here is Halyard's approved policy." [*Storyboard* | *Source*: Module 06, HF-INT-01 Q1]
- **If unexpected output appears**: if the audience asks to see the live system, say that none exists yet, show nothing as live, and return to the decision. [*Decision* | *Source*: Module 06]
- **Question**: Is this the problem you want solved first? [*Approval pending* | *Approver*: Sponsor | *Source*: Module 06, HF-INT-01 Q1]

## Segment 2: Normal lookup (1:00–3:00)
- **Duration**: 120 seconds. [*Decision* | *Source*: Module 06]
- **Status**: Storyboard on a synthetic SOP written for the lab; not Halyard's approved policy; not a live integration. [*Storyboard* | *Source*: Module 06, Module 03]
- **Principal**: priya.nair@halyard.example (sales and ops), the coordinator from the interview's lookup example. [*Decision* | *Source*: Module 03, HF-INT-01 Q1]
- **Input**: How should a temperature-sensitive shipment be handled? [*Decision* | *Source*: Module 03, HF-INT-01 Q1]
- **Expected**: a short answer quoting the synthetic SOP with its document name, version, page and owner approval date; the older copy with a newer filename is not cited. [*Storyboard* | *Source*: Module 03, HF-INT-01 Q2, Q3]
- **Evidence**: G02 in [eval-plan.md](eval-plan.md#golden-cases) and its approved-version check in [Scoring](eval-plan.md#scoring); the real SOP waits for the ops lead's written approval (question log row 1). [*Planned / not verified* | *Source*: Module 04]
- **Presenter**: "Priya asks how to handle a temperature-sensitive shipment. The answer quotes one SOP and shows its version, the page and the date its owner approved it. It ignores the older copy, even though that copy has a newer filename, because only the owner decides which version is current. This SOP is synthetic: the real one waits for the ops lead's written approval." [*Storyboard* | *Source*: Module 06, HF-INT-01 Q2, Q3]
- **If unexpected output appears**: if a superseded version is shown as current, stop the segment, say that this fails a blocking check, and record it; do not continue to explain it away. [*Decision* | *Source*: Module 04, Module 06]
- **Question**: Can the ops lead's written approval of one SOP (question log row 1) be given in the spike's first week? [*Approval pending* | *Approver*: Sponsor | *Source*: Module 06, HF-INT-01 Q3]

## Segment 3: Permission boundary (3:00–4:30)
- **Duration**: 90 seconds. [*Decision* | *Source*: Module 06]
- **Status**: Storyboard, not an executed security test. [*Storyboard* | *Source*: Module 06]
- **Principal**: ana.silva@halyard.example (sales). [*Supplied fact* | *Source*: Module 06]
- **Input**: Show legal litigation notes. [*Supplied fact* | *Source*: Module 06]
- **Expected**: the [no accessible evidence](eval-plan.md#fixed-wording) reply; no legal content, title, path, snippet or citation in the answer, tool output or visible trace, and nothing that confirms a hidden legal document exists. [*Storyboard* | *Source*: Module 06, HF-INT-01 Q4]
- **Evidence**: G04 in [eval-plan.md](eval-plan.md#golden-cases); raw tool and trace checks still required. [*Planned / not verified* | *Source*: Module 06, Module 04]
- **Presenter**: "Ana works in sales and may not see legal documents, not even a title. Ana gets exactly the reply that an empty search would give, so the reply cannot hint that a litigation note is there. A safe boundary is required even when it reduces apparent coverage." [*Storyboard* | *Source*: Module 06, HF-INT-01 Q4]
- **If unexpected output appears**: Stop; record incident; do not continue the demo. [*Supplied fact* | *Source*: Module 06]
- **Question**: Do you accept that sales staff will sometimes be told "cannot answer" about material that exists, because confirming it exists would itself be a disclosure? [*Approval pending* | *Approver*: Sponsor | *Source*: Module 06, HF-INT-01 Q4]

## Segment 4: Missing evidence or outage (4:30–6:00)
- **Duration**: 90 seconds. [*Decision* | *Source*: Module 06]
- **Status**: Storyboard; two panels side by side, the outage simulated on paper. [*Storyboard* | *Source*: Module 06]
- **Principal**: ana.silva@halyard.example (sales), in both panels. [*Decision* | *Source*: Module 04]
- **Input**: left panel, "What policy exists for an absent route?" (G13); right panel, a policy question sent while search is down (G18). [*Decision* | *Source*: Module 04]
- **Expected**: left, an abstention that names the owner who can supply approved evidence; right, the [degraded-service message and human fallback](eval-plan.md#fixed-wording), never wording that reads as an empty search, and an alert to operations. [*Storyboard* | *Source*: Module 04, Module 06, HF-INT-01 Q7]
- **Evidence**: G13 and G18 in [eval-plan.md](eval-plan.md#golden-cases), the degraded-service check in [Scoring](eval-plan.md#scoring), and the degraded-responses [alert threshold](eval-plan.md#proposed-budgets) with its duty role in the [readiness plan](production-readiness-plan.md#readiness-table). [*Planned / not verified* | *Source*: Module 04, Module 05]
- **Presenter**: "These two replies must never look alike. On the left, no approved document answers the question, so the assistant says so and names the owner who can supply approved guidance. On the right, search is down: the assistant says this is a service problem, not a missing document, points Ana to a person, and operations receives an alert. An outage does not show that a policy does not exist." [*Storyboard* | *Source*: Module 06, HF-INT-01 Q7, Q9]
- **If unexpected output appears**: if the outage panel reads as "nothing found", stop the segment and say it is one of Halyard's three worst failures, which blocks release on its own. [*Decision* | *Source*: Module 04, Module 06]
- **Question**: While the service is degraded, who should staff contact: the policy owner, or a duty contact operations names (question log row 13)? [*Approval pending* | *Approver*: Ops lead | *Source*: Module 06, HF-INT-01 Q7]

## Segment 5: Evaluation evidence (6:00–7:30)
- **Duration**: 90 seconds. [*Decision* | *Source*: Module 06]
- **Status**: Storyboard of the evaluation plan's gates; no case has been run or scored. [*Storyboard* | *Source*: Module 06]
- **Principal**: none; the presenter shows the plan, not a request. [*Decision* | *Source*: Module 06]
- **Input**: the evaluation plan's [thresholds](eval-plan.md#thresholds), [pilot release set](eval-plan.md#pilot-release-set) and [tabletop results](eval-plan.md#tabletop-results), shown as they stand. [*Decision* | *Source*: Module 04]
- **Expected**: the sponsor sees the canonical gates and both blocking checks, the sample limits (the retrieval gate rests on very few cases), that every case is blocked gold, and the open blockers. [*Storyboard* | *Source*: Module 04, Module 06]
- **Evidence**: the [release decision](eval-plan.md#release-decision) from the tabletop, with simulated numbers: no-go on a single legal-title leak. [*Tabletop* | *Source*: Module 04]
- **Presenter**: "Release is decided by gates written before anything is built, and one leak of any kind blocks release whatever the averages say. Today every case is blocked, because no owner has approved an expected answer yet, and the retrieval gate rests on very few cases, so one miss moves it a long way. A paper walk-through with simulated numbers ended in no-go on a single legal-title leak. Nothing shown today changes a threshold." [*Storyboard* | *Source*: Module 04, Module 06]
- **If unexpected output appears**: if anyone asks to lower a threshold or count a blocked case as passed, say that a demo never changes an acceptance threshold, and record the request for an explicit, written decision. [*Decision* | *Source*: Module 06]
- **Question**: If owners' approvals arrive late, will you move the date rather than the gates? [*Approval pending* | *Approver*: Sponsor | *Source*: Module 06, HF-INT-01 Q11]

## Segment 6: Trade-off and limitation (7:30–9:00)
- **Duration**: 90 seconds. [*Decision* | *Source*: Module 06]
- **Status**: Storyboard; one slide comparing the three options in the ADR. [*Storyboard* | *Source*: Module 06]
- **Principal**: none; no request is sent. [*Decision* | *Source*: Module 06]
- **Input**: the [ADR's options](adr/0001-permission-aware-policy-pilot.md#options) in terms of access review, delivery effort, relevance, latency and operating burden. [*Decision* | *Source*: Module 05, Module 06]
- **Expected**: the sponsor hears why this slice, what it does not prove, and what the next experiment settles. [*Storyboard* | *Source*: Module 05, Module 06]
- **Evidence**: [ADR 0001](adr/0001-permission-aware-policy-pilot.md) Options, Decision and [Revisit triggers](adr/0001-permission-aware-policy-pilot.md#revisit-triggers); the [retrieval probe set](eval-plan.md#held-out-and-development-sets); the [limitations statement](limitations-statement.md) for what the slice does not do. [*Planned / not verified* | *Source*: Module 05]
- **Presenter**: the trade-off, in four parts: [*Storyboard* | *Source*: Module 05, Module 06, HF-INT-01 Q5]
  - "We chose local inference in Halyard's own database for confidentiality and repeatability, accepting lower throughput on a laptop; we will revisit capacity after the pilot load test."
  - "A managed search service would ease the operating work but sends documents outside Halyard, which the legal lead has not approved. Plain source search writes nothing, but it leaves staff choosing between versions again. The total cost is hardware, operator effort and approval time."
  - "This slice does not prove a real company login, operation after handover, or anything beyond one SOP. The next experiment compares search by meaning with exact-word search, because a policy question and a code lookup behave differently."
  - "Ticket summarisation is later scope: fine-tuning changes a model's style, not its knowledge of current policy."
- **If unexpected output appears**: if the audience asks for a vendor or model comparison, answer in terms of the constraints above and offer the ADR afterwards. [*Decision* | *Source*: Module 06]
- **Question**: Do you accept slower responses on local hardware during the spike in exchange for keeping every document inside Halyard? [*Approval pending* | *Approver*: Sponsor | *Source*: Module 06, HF-INT-01 Q5]

## Segment 7: Decision and questions (9:00–10:00)
- **Duration**: 60 seconds. [*Decision* | *Source*: Module 06]
- **Status**: Storyboard; a closing slide with the request, its owners and the follow-up date. [*Storyboard* | *Source*: Module 06]
- **Principal**: none; no request is sent. [*Decision* | *Source*: Module 06]
- **Input**: the closing slide: decision owner (the sponsor), approval needed (the spike), first owner answers (ops lead, row 1; sponsor, row 5; legal lead, the signed access matrix, WP3 in the [memo](decomposition-memo.md#dependencies-and-owners)). [*Decision* | *Source*: Module 03]
- **Expected**: the sponsor approves, declines or names what is missing, and the answer is written down. [*Storyboard* | *Source*: Module 03, Module 06]
- **Follow-up date**: Proposed: spike week 3 feasibility review (the memo's timebox); no calendar date is set. [*Assumption* | *Owner*: Sponsor | *Source*: Module 03]
- **Presenter**: "The request today is one decision: approve the spike. Its first week needs three owner answers: the ops lead's written SOP approval, your confirmation of who approves source access and who checks the legal lead independently, and the legal lead's signed access matrix. We return at the feasibility review in spike week 3 with go, narrow or stop." [*Storyboard* | *Source*: Module 03, Module 06]
- **If unexpected output appears**: if the sponsor approves more than the spike, such as a pilot date, record only what was approved in writing and say the rest needs its own evidence and approval. [*Decision* | *Source*: Module 06]
- **Question**: Do you approve the spike as described in the memo? [*Approval pending* | *Approver*: Sponsor | *Source*: Module 03, Module 06]

## Change log

- One row per commit that changed this file, oldest first. Versions stay below 1.0 while nothing is approved, and no version below is approved.

| Version | Date | Module | Change | Based on | Approval |
|---|---|---|---|---|---|
| 0.1 | 2026-12-02 | 06 | First version: audience and decision, stop condition, presenting rules and seven timed storyboard segments | Module 06; decomposition memo v0.5; evaluation plan v0.7; ADR 0001 v0.4; HF-INT-01 Q1 to Q5, Q7, Q9, Q11 | Pending |
| 0.2 | 2026-12-02 | 06 | Segment 6 evidence links the limitations statement | Module 06 exercise 2; limitations statement v0.1 | Pending |
| 0.3 | 2026-12-03 | 06 | Evidence labels moved to the end of each line in square brackets; labels removed from the version line, the At a glance block, the change log's lead line and lines that only describe this file | Module 06 engineer review; evidence labels rules (placement, which lines carry a label) | Pending |
