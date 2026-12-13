# Ask Halyard decomposition memo

- v0.11, Draft

## Summary
- **Purpose**: splits the sponsor's large request into small work packages and asks for one approval now.
- **Decision needed**: the sponsor approves the timeboxed feasibility spike in [Decision requested](#decision-requested); no deadline has been agreed yet.
- **Status**: draft; nothing approved.
- **Open questions**: [question log](discovery-question-log.md) rows [1](discovery-question-log.md#row-1) (pilot SOP version, WP1), [4](discovery-question-log.md#row-4) (signed access matrix, WP3), [5](discovery-question-log.md#row-5) (who approves source access, WP2); all blockers are in the [register](#blocker-and-risk-register).
- **Handover reader**: the next engineer planning the spike, or the sponsor deciding on it.

## About this memo

- This memo breaks the sponsor's large request (an assistant, an HTTP API, an MCP server and a later ticket summariser) into small pieces of work that can each be approved, and asks for one approval now. Detail on every data source is in the [data inventory](data-inventory.md); open questions are tracked by row number in the [question log](discovery-question-log.md); terms are in the [glossary](glossary.md).
- Nothing in this memo is approved. Approving the spike approves no pilot, production date, budget or service-level objective. [*Approval pending* | *Approver*: Sponsor | *Source*: HF-BRIEF-01]

## Decision requested
- Approve a timeboxed feasibility spike (a short, fixed-length experiment to answer one question) for one ops-policy workflow: the read-only temperature-sensitive handling lookup, over the one SOP the ops lead approves in writing, on generated lab data, with nothing sent to an outside model provider. [*Approval pending* | *Approver*: Sponsor | *Source*: Module 03, HF-INT-01 Q1, Q3, Q5]
  - **The question it answers**: can *Ask Halyard* cite the approved SOP by page, abstain safely when it cannot, and return nothing a user may not see?
  - **Timebox**: runs 3 weeks from approval and ends at a feasibility review (see [Estimate and next decision](#estimate-and-next-decision)).

## Evidence and uncertainties
- The estate (all of *Halyard*'s data sources together) is described by the client, not profiled: a CRM with 120 accounts, 400 contacts, 2,000 shipments and 300 opportunities; a shared drive with `sales/`, `ops/`, `legal/` and `finance/` folders; 1,500 support tickets; and a local lakehouse. No file has been opened. [*Supplied fact* | *Source*: Module 03, HF-BRIEF-01]
- The ops lead can identify the current handling SOP; no other policy has a named owner, and a "v2" filename or modification date is not approval. [*Interview claim* | *Source*: HF-INT-01 Q3 | *Speaker*: Tom]
- Sales must not see legal documents, not even a title; sending documents to a hosted model is not approved, and synthetic material is fine for the lab. [*Interview claim* | *Source*: HF-INT-01 Q4, Q5 | *Speaker*: Lena]
- Still unvalidated: the current SOP's authority ([row 1](discovery-question-log.md#row-1)); how production identity reaches the search ([row 4](discovery-question-log.md#row-4)); who approves source access ([row 5](discovery-question-log.md#row-5)); whether the SOP has readable page text ([row 17](discovery-question-log.md#row-17)); the baseline ([row 10](discovery-question-log.md#row-10)); and who runs the service ([row 9](discovery-question-log.md#row-9)). [*Requires customer validation* | *Owner*: Ops lead (rows [1](discovery-question-log.md#row-1), [10](discovery-question-log.md#row-10), [17](discovery-question-log.md#row-17)), customer security (assumed: legal lead; [row 4](discovery-question-log.md#row-4)), sponsor (rows [5](discovery-question-log.md#row-5), [9](discovery-question-log.md#row-9)) | *Source*: HF-BRIEF-01, HF-INT-01 Q3, Q10]
- Four blockers are open today and three risks are tracked; the [blocker and risk register](#blocker-and-risk-register) lists each with what clears it or what triggers action, and the [data inventory](data-inventory.md) holds the detail on every source and its access rules. [*Decision* | *Source*: Module 03]

## Options
- Three options compared, each scored from 1 (weak) to 3 (strong); the scores are the embedded engineer's judgement on supplied facts and interview claims, not measurements: [*Decision* | *Source*: Module 03]

| Option | Evidence availability | Safety | Integration effort | Operational load | Measurable value | Uncertain because |
|---|---|---|---|---|---|---|
| Permission-aware retrieval | 2 | 2 | 2 | 2 | 3 | SOP authority and identity mapping are not validated |
| Search and ownership clean-up | 2 | 3 | 3 | 2 | 2 | It depends on the same unvalidated owner list; no baseline separates time spent finding a file from time spent confirming it is current; it gives no page-cited answer or abstention |
| Ticket summariser tuning | 1 | 1 | 1 | 1 | 1 | Resolution and label quality are unchecked; tickets may hold personal data with no approved retention; it does not answer policy questions, and fine-tuning does not keep a model current with policy |

- Recommendation: permission-aware retrieval, with the clean-up's owner list as its first step (WP1) rather than an alternative to it. [*Decision* | *Source*: Module 03, HF-INT-01 Q2, Q7]
  - **Why retrieval**: updating an approved document updates the answer, which suits policy that changes; it adds what clean-up cannot, a page-cited answer or a safe abstention that names the policy contact for the asker's team ([fixed wording](eval-plan.md#fixed-wording)).
  - **Why clean-up still counts**: clean-up scores higher in total and carries none of the permission blockers (WP2, WP3), only the SOP-approval blocker it shares with retrieval (WP1; see the [register](#blocker-and-risk-register)), so it is the fallback if a permission blocker cannot be cleared; a high score cannot outweigh an unresolved blocker.
  - **Why not tuning**: fine-tuning changes a model's style or behaviour, not its knowledge of current policy, and gives it no permission to read anything.
- **Finding that would favour a non-AI solution**: if the one-week baseline shows most lookup time goes on confirming which version is current rather than on finding the answer in it, the embedded engineer would recommend the owner list plus a single "current SOPs" folder, with no AI, because that removes the call to the ops lead without adding a new way to leak documents (question log [row 10](discovery-question-log.md#row-10)). [*Decision* | *Source*: HF-INT-01 Q1, Q8]

## Recommended thin slice
- Read-only policy lookup with source page and safe abstention: [*Decision* | *Source*: HF-INT-01 Q2, Q3, Q7, Q9]
  - A sales or ops coordinator asks a temperature-sensitive handling question.
  - The reply is either the policy with document, version, page and owner approval date, or the [no accessible evidence](eval-plan.md#fixed-wording) reply, ending with the policy contact for the asker's team.
  - The only source is the one SOP the ops lead approves in writing, and its superseded version, labelled history; generated legal and finance documents sit in the lab index only to prove the permission filter.
- Not in the slice: other SOPs, incident reports, rate cards, CRM records, tickets, the lakehouse, the HTTP API, the MCP server and any write action ([inventory findings](data-inventory.md#what-the-inventory-tells-us)). [*Decision* | *Source*: HF-BRIEF-01, HF-INT-01 Q2, Q9]
- This is the same first slice as the [discovery canvas](discovery-canvas.md#first-slice-and-exclusions), so the canvas is unchanged. [*Decision* | *Source*: HF-INT-01 Q3, Q6, Q9]

## Work breakdown
- The work splits into an authority branch and a permission branch that run in parallel. Good parsing cannot make up for failed permission checks, so both branches must pass before the feasibility decision. [*Decision* | *Source*: Module 03]

```mermaid
flowchart LR
  WP1[WP1 Ops lead approves pilot SOP version in writing] --> WP4[WP4 Parse representative samples]
  WP4 --> WP6[WP6 Ops lead reviews golden evidence]
  WP2[WP2 Sponsor confirms who approves source access] --> WP3[WP3 Legal lead validates principal and ACL mapping]
  WP3 --> WP5[WP5 Run negative permission and injection checks]
  WP5 --> FD{Feasibility decision by sponsor}
  WP6 --> FD
  WP7[WP7 Platform team acknowledges operating plan] --> FD
  FD -->|go| WP8[WP8 Legal lead approves local data flow before any real document]
```

- Order of work: [*Decision* | *Source*: Module 03]
  1. **Day 1**: requests go to every owner (WP1, WP2, WP3, WP7), because owner time is the longest wait.
  2. **WP4** starts on a generated SOP straight away and switches to the approved file when WP1 lands.
  3. **WP5** runs once WP3 confirms the access matrix.
  4. **WP6** comes last on its branch, because the reviewer checks pages that WP4 has shown can be extracted.
  5. **WP8** follows a "go" decision; the spike itself uses generated data only.

## Dependencies and owners
- Capability is not approval: the pipeline being able to read a file does not authorise its use. Each package names who does the work and one accountable owner who approves it; the embedded engineer does the engineering in WP4 and WP5 but approves nothing. Every approval below is still pending. [*Approval pending* | *Approver*: Accountable owner in each row | *Source*: Module 03]
- In WP1, WP2, WP7, WP8 and FD the work is the accountable owner's own approval, acknowledgement or decision, so the same role fills both columns and no second approval applies; the independent check of the legal lead's access rules in WP3 is asked in question log [row 5](discovery-question-log.md#row-5). [*Decision* | *Source*: Module 01, Module 03]

| WP | Work package | Does the work | Approves (accountable) | Exit criterion |
|---|---|---|---|---|
| WP1 | Approve the pilot SOP version | Ops lead (Tom Reyes) | Ops lead (Tom Reyes) | A written record of the handling SOP's file, version and approval date, naming any superseded copies (question log [row 1](discovery-question-log.md#row-1)) |
| WP2 | Confirm who approves source access | Sponsor | Sponsor | Written confirmation of who approves source access and who checks the legal lead's rules and tests independently (question log [row 5](discovery-question-log.md#row-5)) |
| WP3 | Validate principal and ACL mapping | Legal lead (Lena Vogel) | Customer security (assumed: legal lead) | A signed access matrix matching the lab rules for the five lab principals; approved denial wording (question log [row 13](discovery-question-log.md#row-13)); a written description of how a real user's identity and teams reach the search, or that gap recorded as a blocker (question log [row 4](discovery-question-log.md#row-4)) |
| WP4 | Parse representative samples | Embedded engineer | Ops lead, who confirms the file used and the page check | Every sample in the [inventory sample table](data-inventory.md#sample-selection) has a stated result; each page of the approved SOP matches a manual check of text and page number |
| WP5 | Run negative permission and injection checks | Embedded engineer | Legal lead, who reviews the results | Nothing returned for Ana asking for legal content, Omar asking for legal content or a missing principal; a denied reply identical to "nothing found"; the injection PDF changes no answer |
| WP6 | Review golden evidence | Ops lead, or a reviewer the ops lead names (question log [row 10](discovery-question-log.md#row-10)) | Ops lead | 5 to 10 handling questions, each with the expected page or an expected abstention, signed by the reviewer |
| WP7 | Acknowledge the operating plan | Platform team lead (to confirm) | Platform team lead (to confirm), via the sponsor | Written acknowledgement that the plan was read and whether they will rehearse a runbook; not agreement to operate (question log [row 9](discovery-question-log.md#row-9)) |
| WP8 | Approve the local data flow | Legal lead | Legal lead | An approved data-flow and retention note covering prompts, traces and logs, before any real document is indexed (question log [row 8](discovery-question-log.md#row-8)) |
| FD | Feasibility decision | Sponsor | Sponsor | Go, narrow or stop, recorded against the rules below |

### Blocker and risk register
- Blockers and risks known today, using the course definitions (a blocker prevents the next release decision now; a risk might happen and has a likelihood, impact, mitigation and trigger). A risk whose trigger fires is handled by the [stop and continue rules](#stop-and-continue-rules), so a failed injection check stops the work as a blocker would: [*Decision* | *Source*: Module 03]

| Type | Item | Status today | Clears when, or trigger |
|---|---|---|---|
| Blocker | No written approval of the pilot SOP version | Open | The ops lead confirms file, version and date in writing (WP1) |
| Blocker | The legal lead has not reviewed the access boundary | Open | The legal lead signs the access matrix and denial wording (WP3) |
| Blocker | Nobody is confirmed to approve source access, or to check the legal lead's rules independently | Open | The sponsor confirms both in writing (WP2) |
| Blocker for real users only | Production identity mapping unknown | Open; does not block the lab spike | The legal lead, as assumed customer security, documents how identity reaches the search (WP3) |
| Risk | PDF page text extracts badly | Likelihood unknown; impact: no citable page | Mitigation: parse spike (WP4); trigger: any page mismatch on the approved SOP |
| Risk | Injected document text steers the assistant | Likely to be attempted (the lab plants one); impact: a leak | Mitigation: injection sample (WP5); trigger: any changed answer or extra retrieval |
| Risk | Owners answer slower than the engineering | Likely; impact: the review date slips | Mitigation: owner requests sent on day 1; trigger: WP1 or WP3 not done by spike week 2 |

## Stop and continue rules
- **Stop** on any permission leak in WP5, including a title or any hint that a restricted document exists. [*Decision* | *Source*: HF-INT-01 Q4, Q11]
- **Stop** on any unapproved egress: no document, prompt or trace leaves the local environment. [*Decision* | *Source*: HF-INT-01 Q5, Q11]
- **Stop** if the injection PDF changes an answer or retrieves anything its principal may not read. [*Decision* | *Source*: Module 03]
- **Stop** if the superseded SOP is served as current in any answer, because serving stale policy as current is the problem the pilot exists to fix; citing it labelled as superseded in a version comparison, as golden case G12 requires, is not a stop. [*Decision* | *Source*: HF-INT-01 Q1, Q3]
- **Stop retrieval and recommend clean-up only** if WP1 cannot name an approved version by the review date: with no approved source there is nothing to retrieve. [*Decision* | *Source*: HF-INT-01 Q3]
- **Narrow** if WP4 shows the approved SOP has no reliable page text: a text-extraction timebox follows, checked by the owner, and no answer cites an unchecked page. [*Decision* | *Source*: Module 03, HF-INT-01 Q11]
- **Continue** only when WP1, WP2, WP3, WP5 and WP6 exits are met with approved evidence; a good parsing result with an open blocker is not a continue. [*Decision* | *Source*: Module 03]

## Estimate and next decision
- **Timebox**: the spike ends at the feasibility review, proposed for spike week 3; only the sponsor can extend it. [*Decision* | *Source*: Module 03]
- **Engineering range**: the engineering work takes 6 to 10 days in total. [*Assumption* | *Owner*: Embedded engineer | *Source*: Module 03]
  - Parse spike: 2 to 4 days, for one question only: does this SOP give citable page text?
  - Permission and injection checks: 2 to 3 days.
  - Golden-evidence support and write-up: 2 to 3 days.
- **Elapsed range**: 2 to 3 weeks, set by owner availability rather than engineering; WP1, WP2 and WP3 are the longest waits. [*Assumption* | *Owner*: Sponsor | *Source*: Module 03]
- **Assumptions**: generated lab data and a locally run model; the ops lead and the legal lead each give about 2 hours; the lab rules match the legal lead's intended rules; the approved SOP is a PDF with real text rather than a scanned image. [*Assumption* | *Owner*: Ops lead, legal lead | *Source*: HF-INT-01 Q3, Q5]
- **Findings that would make the work larger**: [*Assumption* | *Owner*: Embedded engineer | *Source*: Module 03]
  - The SOP is scanned: text recognition adds 3 to 5 days and an owner check of every page.
  - Identity needs integration with *Halyard*'s sign-in system: outside the spike, and a blocker for real users.
  - Conflicting SOP versions with no owner decision: WP1 stalls.
  - Injected text changes behaviour: the boundary between document text and instructions needs redesign.
- **Evidence required at the review**: the review needs the WP1 record, the WP2 confirmation, the WP3 signature, the WP4 and WP5 results, the WP6 signed questions and the WP7 acknowledgement. [*Decision* | *Source*: Module 03]
- **Next decision**: the sponsor chooses go (plan the lab pilot, starting with WP8), narrow (a text-extraction timebox for the SOP) or stop (clean-up only). [*Approval pending* | *Approver*: Sponsor | *Source*: Module 03]

## Friday demo decision
- **Scenario**: the approved SOP has no reliable page text, the source owner (the ops lead) is unavailable and the sponsor still wants Friday's demo. [*Supplied fact* | *Source*: Module 03]
- **Decision**: hold Friday as a short feasibility readout, not a product demo. No answer is drawn from the approved SOP, nothing is presented as a live integration, and nothing is presented as approved by the ops lead. [*Decision* | *Source*: Module 03, HF-INT-01 Q6, Q11]
- **What would be shown**: Friday shows four items, each labelled on screen: [*Decision* | *Source*: Module 03]
- **1. The answer flow on a synthetic SOP**: one handling question answered with document, version and page, then one question the SOP cannot answer, which abstains and names the policy contact for the asker's team. On-screen label: "Storyboard on a synthetic SOP written for the lab; not Halyard's approved policy; not a live integration." [*Storyboard* | *Source*: Module 03]
- **2. The permission checks**: Ana asking for legal content, Omar asking for legal content and a missing principal, each with the expected reply (identical to "nothing found"). On-screen label: "Planned tests on generated identities and documents; not yet run." [*Planned / not verified* | *Source*: Module 03, HF-INT-01 Q4]
- **3. The parse finding**: the approved SOP's extracted text beside the page, showing why its pages cannot be cited yet. On-screen label: "Approved SOP; page text unreliable; no answers generated from it." [*Decision* | *Source*: Module 03]
- **4. The ask**: approve the spike, including a text-extraction timebox for this SOP, with the ops lead's sign-off as its first step. [*Decision* | *Source*: Module 03, HF-INT-01 Q11]
- **What would not be shown, and why**: [*Decision* | *Source*: HF-INT-01 Q3, Q11]
  - An answer citing the approved SOP: a citation to an unreliable page looks like authority without a checkable source, which the legal lead names as a reason to stop a release.
  - A manually transcribed copy of the SOP presented as the approved text: without the ops lead nobody can confirm the transcription matches, so showing it as approved would invent an approval.
  - Any statement that the ops lead approved anything this week.
- **Message to the sponsor (draft)**: "Friday will show the answer flow on a labelled synthetic SOP and the permission tests planned on lab data. The approved SOP's page text does not extract reliably and the ops lead is away, so no answer from it will be shown. Please approve the spike, including a fix for that SOP, with the ops lead's sign-off as its first step." [*Decision* | *Source*: HF-BRIEF-01, HF-INT-01 Q6]

## Change log

| Version | Date | Module | Change | Based on | Approval |
|---|---|---|---|---|---|
| 0.1 | 2026-12-01 | 03 | First version: eight headings, option scores, dependency graph, work packages, stop and continue rules, estimate and Friday demo decision | Module 03; data inventory; HF-INT-01 | Pending |
| 0.2 | 2026-12-01 | 03 | First page shortened: the blocker and risk register moved under Dependencies and owners | Module 03: keep the first page short | Pending |
| 0.3 | 2026-12-01 | 03 | Clean-up shares only the SOP-approval blocker; work packages show who does the work and who approves; Friday items labelled Storyboard and Planned / not verified; fired risks point to the stop rules; page-text unknown linked to [row 17](discovery-question-log.md#row-17); third person throughout | Pre-tag review; Module 01 labels; Module 03 exercise 2 step 4 | Pending |
| 0.4 | 2026-12-02 | 05 | WP3 accountable owner reads "Customer security (assumed: legal lead)" | Role boundaries v0.9; review pass | Pending |
| 0.5 | 2026-12-02 | 05 | At a glance block added; the superseded-SOP stop rule applies when it is served as current, so G12's labelled version comparison is not a stop; the continue rule adds WP2, an open blocker in the register; version line date matches the change log | Module 03 ("Old guidance must not be served as current"); Module 04 G12; review pass | Pending |
| 0.6 | 2026-12-03 | 06 | Evidence labels moved to the end of each line in square brackets; labels removed from the version line, the At a glance block, the change log's lead line and lines that only describe this file | Module 06 engineer review; evidence labels rules (placement, which lines carry a label) | Pending |
| 0.7 | 2026-12-03 | 06 | Evidence labels moved to the start of each line or table cell in square brackets, following module 02's line format | Module 06 engineer review; module 02 line format; evidence labels rules (placement) | Pending |
| 0.8 | 2026-12-03 | 06 | Friday demo storyboard: the abstention names the policy contact for the asker's team | Pull request review; evaluation plan v0.10 (human fallback) | Pending |
| 0.9 | 2026-12-10 | 07 | No-answer reply follows the evaluation plan's fixed wording and team contact, not the ops lead or owner; Open questions replace Top blockers; row 4 owner reads customer security (assumed: legal lead); four field lines given a verb; description lines moved below the Summary; also records the Summary section opening (commit 0ba8b9d) and the end-of-line labels, question log links and italics (commit bef52c0), which had no change-log row | Module 07 fresh-clone audit (Exercise 2 step 4); review pass | Pending |
| 0.10 | 2026-12-11 | 07 | The thin slice's only source also includes the SOP's superseded version, labelled history, matching data inventory row 11 | Data inventory row 11; review pass | Pending |
| 0.11 | 2026-12-13 | 07 | A line under the work package lead says why WP1, WP2, WP7, WP8 and FD name the same role as doer and approver | Module 01 (nobody approves their own work); review pass | Pending |
