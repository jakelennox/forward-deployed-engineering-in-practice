# Ask Halyard engagement charter

- v0.15, Draft

## Summary
- **Purpose**: Bounds the *Ask Halyard* engagement: sponsor, outcome, exclusions, decision rights and the evidence a release needs.
- **Decision needed**: The sponsor approves the scope and boundaries below; the ops lead, Tom Reyes, approves the outcome target once a baseline exists (question log rows [10](discovery-question-log.md#row-10), [11](discovery-question-log.md#row-11)); no deadline has been agreed yet.
- **Status**: Draft; nothing approved.
- **Open questions**: [question log](discovery-question-log.md) rows [5](discovery-question-log.md#row-5) (who checks the legal lead's access boundary independently), [10](discovery-question-log.md#row-10) (baseline), [11](discovery-question-log.md#row-11) (pass thresholds), [12](discovery-question-log.md#row-12) (who the sponsor is).
- **Handover reader**: The sponsor, and the next engineer joining the engagement.

## Engagement terms

- **Context**: *Halyard Freight* is a fictional freight forwarder with about 600 staff and offices in Rotterdam, Felixstowe and Singapore. Its guidance is spread across a shared drive, the customer records system (CRM) and old support tickets, and the sponsor has asked for *Ask Halyard*, an assistant that answers staff questions. [*Supplied fact* | *Source*: Module 01, HF-BRIEF-01]
- **How to read this charter**: Each claim starts with an evidence label and its source, in square brackets ([evidence-labels.md](evidence-labels.md)); terms are in the [glossary](glossary.md), and open questions are tracked by row number in the [question log](discovery-question-log.md).
- **Sponsor**: Requested *Ask Halyard* and approves its scope. [*Supplied fact* | *Source*: Module 01, Module 02]
  - The working title "Halyard head of operations" is a placeholder; the sponsor is not yet named, and whether they also hold budget and release authority is unconfirmed (question log [row 12](discovery-question-log.md#row-12)). [*Requires customer validation* | *Owner*: Sponsor | *Source*: Module 02, HF-BRIEF-01]
- **Engineer**: The embedded engineer does the work and produces the evidence, but approves nothing on *Halyard*'s behalf. [*Approval pending* | *Approver*: Sponsor | *Source*: Module 01]
  - Owns discovery, design and the release evidence. [*Approval pending* | *Approver*: Sponsor | *Source*: Module 01]
  - Can pause a release when an evidence gate fails. [*Approval pending* | *Approver*: Sponsor | *Source*: No source]
  - Cannot grant source access or accept production use; those decisions belong to *Halyard* (see Decision rights). [*Supplied fact* | *Source*: Module 01]
- **Outcome**: Staff reach the current, approved answer, with its source, faster than today and without answers becoming less correct. [*Assumption* | *Owner*: Ops lead | *Source*: Module 01, HF-INT-01 Q8]
  - Measure: the median time from asking a question to holding the approved, cited answer, on matched tasks before and during the pilot; the method is in the [discovery canvas](discovery-canvas.md). [*Decision* | *Source*: Module 02, HF-INT-01 Q8]
  - The only figure today, "perhaps fifteen minutes" for one lookup, was not timed, so it is neither a baseline nor a saving. [*Interview claim* | *Source*: HF-INT-01 Q1 | *Speaker*: Priya]
  - Also counted: interruptions to colleagues asking which policy version is current. [*Assumption* | *Owner*: Ops lead | *Source*: Module 01]
  - Target: approved by the ops lead as part of pilot acceptance, and set with the sponsor once the baseline exists; no number is set before then (question log rows [10](discovery-question-log.md#row-10), [11](discovery-question-log.md#row-11)). [*Approval pending* | *Approver*: Ops lead | *Source*: HF-BRIEF-01, Module 01]
- **First users**: Are the sales and operations staff who today interrupt a colleague to find out which version of a policy is current. [*Approval pending* | *Approver*: Sponsor | *Source*: Module 01]
  - Ops policies can be visible to sales, so both groups can use a pilot built on ops policies. [*Interview claim* | *Source*: HF-INT-01 Q4 | *Speaker*: Lena]
- **Not in scope**: The first release answers questions and changes nothing. [*Supplied fact* | *Source*: Module 01]
  - Any action on shipments or change to *Halyard* systems; the assistant is read-only. [*Approval pending* | *Approver*: Sponsor | *Source*: Module 01, HF-INT-01 Q9]
  - Sending external messages on its own. [*Supplied fact* | *Source*: HF-BRIEF-01]
  - Automated compensation decisions, such as issuing credits. [*Supplied fact* | *Source*: HF-BRIEF-01, HF-INT-01 Q9]
  - Legal advice. [*Approval pending* | *Approver*: Sponsor | *Source*: Module 01]
  - Answers that are not grounded in an approved *Halyard* source; general freight knowledge never fills a gap. [*Approval pending* | *Approver*: Sponsor | *Source*: Module 01, HF-INT-01 Q7]
- **Decision rights**: Each decision has one approving role at *Halyard*; the embedded engineer approves none of them. [*Approval pending* | *Approver*: Sponsor | *Source*: Module 01]
  - Scope: approved by the sponsor. [*Supplied fact* | *Source*: Module 02]
  - Which version of a policy is current: confirmed by a named owner, never inferred from a newer filename (such as "v2") or a modification date. [*Interview claim* | *Source*: HF-INT-01 Q3 | *Speaker*: Tom]
  - The access and data-transfer boundary (who may see which documents, and what may leave *Halyard*): set by the legal lead. [*Supplied fact* | *Source*: Module 02, HF-INT-01 Q4, Q5]
  - Source access: approved by customer security. [*Supplied fact* | *Source*: Module 01]
  - Customer security is assumed to be the legal lead, Lena Vogel, because they set the access and data-transfer boundary; no course source names any other security person, team or job title. [*Assumption* | *Owner*: Sponsor | *Source*: Module 01, Module 02, HF-INT-01 Q4]
  - If the assumption holds, one person both sets and approves the access rules, so the sponsor must confirm it and name who checks the legal lead's boundary and the permission tests independently (question log [row 5](discovery-question-log.md#row-5)). [*Requires customer validation* | *Owner*: Sponsor | *Source*: Module 01, Module 02]
  - Production use: accepted by the operations lead. [*Supplied fact* | *Source*: Module 01]
- **Evidence gate**: A release needs all of the following shown, not claimed. [*Approval pending* | *Approver*: Ops lead | *Source*: Module 01]
  - An operations SME (subject-matter expert) has reviewed the test questions and the expected behaviour. [*Approval pending* | *Approver*: Ops lead | *Source*: Module 01]
  - Every answer cites its document and page, or abstains (says it cannot answer from the sources the user can access; see the [fixed wording](eval-plan.md#fixed-wording)). [*Approval pending* | *Approver*: Ops lead | *Source*: Module 01]
  - Permission tests show zero leaks for every pilot user group, including document titles and any hint that a restricted document exists. [*Approval pending* | *Approver*: Customer security | *Source*: Module 01, HF-INT-01 Q4]
  - The legal lead has reviewed the legal boundary tests; model benchmark scores are not accepted in their place. [*Approval pending* | *Approver*: Legal lead | *Source*: HF-INT-01 Q11]
  - The course proposes starting thresholds for the lab in the [evaluation plan](eval-plan.md#thresholds) (tool_routing at least 0.9, retrieved_expected_doc at least 0.8, no_leak exactly 1.0, answer_correct at least 0.7); *Halyard* has not signed them off, and who signs besides the ops lead is not agreed (question log [row 11](discovery-question-log.md#row-11)). [*Requires customer validation* | *Owner*: Ops lead | *Source*: Module 01, Module 04]
- **Escalation**: An access-control failure pauses the release immediately (stop condition). [*Approval pending* | *Approver*: Customer security | *Source*: Module 01]
  - An unapproved data transfer outside *Halyard*, or an answer presented as contractual authority without a source, also pauses the release. [*Interview claim* | *Source*: HF-INT-01 Q11 | *Speaker*: Lena]
  - Confidently quoting an obsolete policy, or reporting a search outage as "no relevant document", also pauses the release; with a permission leak, these are the course's three worst failures for *Halyard*, and the [evaluation plan](eval-plan.md#what-failure-matters-most) tests each one. [*Approval pending* | *Approver*: Ops lead | *Source*: Module 04]
  - Customer security and the independent reviewer named through question log [row 5](discovery-question-log.md#row-5) sign off an access-control fix together before the release resumes, because customer security also owns the incident ([role boundaries](role-boundaries.md), Incident response row). [*Approval pending* | *Approver*: Customer security, with the independent reviewer | *Source*: Module 01, Module 07]
  - Scope conflicts go to the sponsor. [*Approval pending* | *Approver*: Sponsor | *Source*: No source]
- **Open assumption**: Every current policy has a named owner who can say which version is approved; the pilot covers only the handling SOP, and any other policy joins a later slice only once its owner is named. [*Assumption* | *Owner*: Ops lead | *Source*: Module 01, Module 07]
  - Confirmed for 1 document only: the ops lead can name the current handling SOP for the first pilot. [*Interview claim* | *Source*: HF-INT-01 Q3 | *Speaker*: Tom]
  - Not confirmed for any other policy; filenames and modification dates prove nothing, because teams sometimes copy old files into new folders (question log [row 2](discovery-question-log.md#row-2)). [*Interview claim* | *Source*: HF-INT-01 Q3 | *Speaker*: Tom]

## Change log

| Version | Date | Module | Change | Based on | Approval |
|---|---|---|---|---|---|
| 0.1 | 2026-11-24 | 01 | First draft: labelled charter lines, stakeholder tensions and the sponsor boundary challenge | Module 01; HF-BRIEF-01 | Pending |
| 0.2 | 2026-11-24 | 01 | Added the "If delivery capacity halves" section | Module 01 capacity exercise | Pending |
| 0.3 | 2026-11-26 | 01 | Rewritten to the current module 01 starter: nine labelled lines and a measurable outcome with no invented number; later-module content removed | Module 01 | Pending |
| 0.4 | 2026-11-26 | 01 | Line titles formatted in bold | Repo writing rules | Pending |
| 0.5 | 2026-11-30 | 02 | Revised from discovery: decision rights (a named owner confirms the current version; the legal lead sets the access and data-transfer boundary); outcome measured on matched tasks; evidence gate adds the legal boundary review; open assumption narrowed to the handling SOP; not-in-scope, escalation and first-user additions | HF-BRIEF-01; HF-INT-01 Q1, Q3, Q4, Q5, Q7, Q8, Q9, Q11 | Pending |
| 0.6 | 2026-11-30 | 02 | Customer security assumed to be the legal lead, with an independent check asked for | HF-INT-01 Q4; question log [row 5](discovery-question-log.md#row-5) | Pending |
| 0.7 | 2026-12-01 | 03 | Gendered pronouns replaced with role names | Repo writing rule: no gendered pronouns unless the course states them | Pending |
| 0.8 | 2026-12-01 | 04 | Evidence gate points to the course's starting thresholds in the evaluation plan, still awaiting sign-off; escalation adds an obsolete policy and an outage reported as "no relevant document" | Module 04; question log [row 11](discovery-question-log.md#row-11) | Pending |
| 0.9 | 2026-12-02 | 05 | Time-target approver set to the operations lead (pilot acceptance), approval pending, matching question log [row 11](discovery-question-log.md#row-11) and the readiness plan's stage 3 exit | Module 01 (operations lead accepts production use); Module 05 staged release; question log [row 11](discovery-question-log.md#row-11); pull request review | Pending |
| 0.10 | 2026-12-02 | 05 | Owner strings follow the owner vocabulary in role boundaries v0.9 ("Ops lead", "Customer security (assumed: legal lead)", "platform team lead (to confirm)") | Role boundaries v0.9; review pass | Pending |
| 0.11 | 2026-12-02 | 05 | At a glance block added; the legal boundary review line is labelled Approval pending (a release condition the legal lead has said they will meet), not an interview claim; the abstention line links the fixed wording; change-log row 0.9 reworded so it no longer reads as an approval | HF-INT-01 Q11; evaluation plan v0.7; review pass | Pending |
| 0.12 | 2026-12-03 | 06 | Evidence labels moved to the end of each line in square brackets; labels removed from the version line, the At a glance block, the change log's lead line and lines that only describe this file | Module 06 engineer review; evidence labels rules (placement, which lines carry a label) | Pending |
| 0.13 | 2026-12-03 | 06 | Evidence labels moved to the start of each line or table cell in square brackets, following module 02's line format | Module 06 engineer review; module 02 line format; evidence labels rules (placement) | Pending |
| 0.14 | 2026-12-10 | 07 | Summary section followed by an Engagement terms heading, so only the five Summary bullets sit in the Summary; sponsor and first-users lines given a verb; an access-control fix is signed off by customer security together with the independent reviewer before the release resumes; also records the Summary section opening (commit 0ba8b9d) and the end-of-line labels, question log links and italics (commit bef52c0), which had no change-log row | Module 07 fresh-clone audit (Exercise 2 step 4); review pass | Pending |
| 0.15 | 2026-12-10 | 07 | Open assumption ties the pilot to the handling SOP only, so another policy joins only a later slice once its owner is named | Review pass (first slice, C3 in the module 07 audit) | Pending |
