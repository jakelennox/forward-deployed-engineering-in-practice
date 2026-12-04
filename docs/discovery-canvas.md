# Ask Halyard discovery canvas

- **Version**: 0.11 draft, 2026-12-04; each change is listed in the [change log](#change-log).
- **At a glance**: what discovery found and what the sponsor must decide.
  - **Purpose**: one page of what discovery found about Halyard's problem, how each point is known, and the first slice it recommends.
  - **Decision needed**: the sponsor approves the first slice in [First slice and exclusions](#first-slice-and-exclusions); the ops lead, Tom Reyes, approves the baseline method (question log row 10); no date is set.
  - **Status**: draft; sponsor approval pending.
  - **Top open rows**: 1 (pilot SOP approver), 5 (source access approver), 7 (how accounts link to rate cards and contracts), 10 (baseline).
  - **Changed in this version**: the scope recommendation's team-contact rule cites Module 06 and HF-INT-01 Q4.
  - **Handover reader**: the sponsor, and the next engineer picking up discovery.

- This canvas gathers, on one page, what discovery found about Halyard's problem and how each point is known. Every claim starts with an evidence label and its source ([evidence-labels.md](evidence-labels.md)); "Conflict" lines show where two sources disagree and are kept visible on purpose. Terms are in the [glossary](glossary.md), and open questions are tracked by row number in the [question log](discovery-question-log.md).

## Users and jobs
- [*Supplied fact* | *Source*: Module 01, HF-BRIEF-01] The users are Halyard's sales and operations staff; their job is to find the current, approved guidance for a specific task, such as how to handle a shipment.
- [*Interview claim* | *Source*: HF-INT-01 Q1 | *Speaker*: Priya] A typical trigger: a customer asked which handling policy applied to a temperature-sensitive shipment, and the coordinator had to find out which policy was current.
- [*Interview claim* | *Source*: HF-INT-01 Q2 | *Speaker*: Tom] A useful answer gives the current approved policy and a page reference, and says clearly when the available document does not answer the question.
- [*Interview claim* | *Source*: HF-INT-01 Q9 | *Speaker*: Tom] Passing a question to a person is a normal part of the workflow, not a failure to hide.
- [*Decision* | *Source*: HF-INT-01 Q1, Q9] In the pilot, the coordinator's job ends at a cited policy or a named owner; any shipment change that follows is made by a person in the existing system, not by the assistant.
- [*Requires customer validation* | *Owner*: Legal lead (row 4), sponsor (row 21) | *Source*: HF-BRIEF-01] How many sales and ops staff there are, how the two teams are organised and how often each team asks these questions is not known (question log rows 4, 21).

## Current workflow and baseline
- [*Interview claim* | *Source*: HF-INT-01 Q1 | *Speaker*: Priya] Today the coordinator searches the shared drive, finds several candidates (two SOP PDFs and an incident note in the example), then asks the ops lead which one is current.
- [*Interview claim* | *Source*: HF-INT-01 Q1 | *Speaker*: Priya] One lookup took "perhaps fifteen minutes", but it was not timed; "We get several questions like that each day."
- [*Supplied fact* | *Source*: Module 02] An estimate is not a baseline: "Priya estimated fifteen minutes" is a sourced claim, while "the assistant saves fifteen minutes per question" is an untested hypothesis.
- [*Interview claim* | *Source*: HF-INT-01 Q8 | *Speaker*: Priya] Priya asks for a week of measured current searches on matched tasks, including whether each answer was right, not only whether people liked it.
- [*Decision* | *Source*: Module 02, HF-INT-01 Q8] The baseline is measured on matched tasks, recording task outcomes only:
  - The same kinds of lookup are timed before and during the pilot.
  - Every lookup follows the same start and stop timing rules.
  - A named reviewer, proposed to be the source owner, checks whether each answer was correct.
  - The sample covers users in each team and office.
  - No staff rankings or unneeded personal data are recorded.
- [*Requires customer validation* | *Owner*: Ops lead | *Source*: HF-INT-01 Q8] Which question types form the matched tasks, and who reviews correctness, is not yet agreed (question log row 10).

## Wrong-answer cost
- [*Interview claim* | *Source*: HF-INT-01 Q2 | *Speaker*: Tom] Acting on an old incident note or an outdated SOP is an operational handling error; incident records explain what happened once and are not blanket authority.
- [*Interview claim* | *Source*: HF-INT-01 Q4 | *Speaker*: Lena] Sales must not see legal documents; revealing a legal title, a snippet, or even that a litigation note exists can be a disclosure.
- [*Supplied fact* | *Source*: HF-BRIEF-01] Rates and contractual terms can have financial consequences.
- [*Decision* | *Source*: HF-INT-01 Q4, Q11, HF-BRIEF-01] Cost ranking, worst first: confidential disclosure (cannot be undone) → an answer read as contractual or financial authority → a handling error from outdated guidance → a slow lookup (today's situation, recovered by asking a person).
- [*Supplied fact* | *Source*: Module 04] The course names Halyard's three worst failures: showing someone a document they may not see, confidently quoting an obsolete policy, and reporting a search outage as "no relevant document". The [evaluation plan](eval-plan.md#what-failure-matters-most) blocks release on each of them.
- [*Interview claim* | *Source*: HF-INT-01 Q6, Q11, HF-BRIEF-01 | *Speaker*: Priya, Lena] Conflict: Priya suggests "Which rate card applies to account ACME-0042?" as a demonstration question, but rates carry financial consequences, and Lena names an answer presented as contractual authority without a source as a reason to stop a release.

## First slice and exclusions
- [*Supplied fact* | *Source*: HF-BRIEF-01] The sponsor's full proposal (an assistant, an HTTP API, an MCP server and later a fine-tuned ticket summariser) is a north star, the full product the sponsor imagines, not proof that every feature belongs in the first slice.
- [*Interview claim* | *Source*: HF-BRIEF-01, HF-INT-01 Q6 | *Speaker*: Priya] Conflict: the sponsor wants something demonstrable quickly, but Priya would "rather see one reliable workflow than ten polished guesses".
- [*Interview claim* | *Source*: HF-BRIEF-01, HF-INT-01 Q6, Q9 | *Speaker*: Priya, Tom] Conflict: the sponsor proposes an assistant, an HTTP API and an MCP server now, plus a possible later fine-tune, while the team asks for one reliable, read-only workflow.
- [*Supplied fact* | *Source*: HF-BRIEF-01] The brief lists four things as out of scope for the first concept:
  - Changing shipments.
  - Sending external messages on its own.
  - Legal advice.
  - Automated compensation decisions.
- [*Interview claim* | *Source*: Module 02, HF-BRIEF-01, HF-INT-01 Q9 | *Speaker*: Tom] Conflict: the sponsor asks for shipment changes "because the tool already knows the shipment", but the brief rules out changing shipments and the ops lead says "Read-only initially".
- [*Decision* | *Source*: HF-INT-01 Q3, Q6, Q9] First slice: one read-only lookup of approved ops policy, starting with the temperature-sensitive handling SOP that the ops lead can identify. The pilot does not read CRM shipment records, so it does not "already know the shipment" (question log row 14).

[*Decision* | *Source*: HF-INT-01 Q1, Q2, Q3, Q4, Q5, Q7, Q9, HF-BRIEF-01, Module 06] **Scope recommendation, paragraph 1.** The embedded engineer recommends starting with one read-only workflow: looking up Halyard's approved ops handling policy. A coordinator asks which handling policy applies to a shipment, such as a temperature-sensitive one, and the assistant replies in one of two ways. It either gives the current approved SOP with a page reference, or says that the sources the coordinator can access do not answer the question and names the policy contact for the coordinator's team (HF-INT-01 Q2, Q4, Q7). The workflow serves the sales and ops coordinators who handle these questions several times a day (HF-INT-01 Q1). Both teams can use it, because ops policies may be shown to sales (HF-INT-01 Q4). The assistant answers only from SOPs whose current version a named owner has confirmed, starting with the handling SOP that the ops lead can identify (HF-INT-01 Q3). The pilot leaves out rate cards, demurrage and every other financial or contractual question, along with CRM records, support tickets, the HTTP API and the MCP server. It never treats an incident report as policy (HF-INT-01 Q2), gives no legal advice and takes no action, such as changing a shipment or sending a message (HF-INT-01 Q9; HF-BRIEF-01). Everything runs on generated lab data. The permission tests include generated legal and finance documents, so the access filter can be proven without using real confidential material (HF-INT-01 Q5).

[*Decision* | *Source*: HF-INT-01 Q6, Q11, HF-BRIEF-01] **Scope recommendation, paragraph 2.** Priya's second example, "Which rate card applies to account ACME-0042?" (HF-INT-01 Q6), needs more feasibility work than the policy lookup because it depends on three things the policy lookup does not. The first is account data from the CRM. The assistant would have to match ACME-0042 to a customer account and then find the rate card linked to that account, but no source says where that link is kept or who owns it (question log row 7). The second is spreadsheet cells. Rate cards are spreadsheets, and the brief warns that the files include duplicates and superseded versions (HF-BRIEF-01). A correct answer therefore means citing the right cell in the right version, which is harder to do reliably than citing a page of a policy. Contract terms may also override a rate card, and contracts may sit in folders that sales staff are not allowed to see; no source states either, so both are assumptions for the sales lead (to confirm) to check (question log row 7). The third is the financial cost of a wrong answer. Rates have financial consequences (HF-BRIEF-01), and a quoted rate without an approved source is exactly what the legal lead names as a reason to stop a release: "an answer presented as contractual authority without a source" (HF-INT-01 Q11). Each of these three dependencies needs its own owner and its own test before the rate-card question can enter any slice (question log rows 6, 7).

## Systems and data owners
- [*Supplied fact* | *Source*: HF-BRIEF-01] Proposed sources: read-only CRM records (accounts, contacts, shipments, opportunities); team folders on a shared drive holding contracts, SOPs, incident reports, spreadsheet rate cards and policies; and historical support tickets.
- [*Supplied fact* | *Source*: HF-BRIEF-01] The documents include duplicate files (identical bytes), superseded versions and sensitive legal documents; the lab uses generated data only, and source owners must approve any sampling of real data.
- [*Interview claim* | *Source*: HF-INT-01 Q3 | *Speaker*: Tom] The ops lead can identify the current handling SOP for the pilot; every other policy needs an owner list, and a "v2" filename or modification date does not prove approval (question log row 2).
- [*Interview claim* | *Source*: HF-BRIEF-01, HF-INT-01 Q2 | *Speaker*: Tom] Conflict: the brief proposes support tickets and incident reports as sources, but the ops lead says incident records "are not blanket authority".
- [*Requires customer validation* | *Owner*: Sponsor | *Source*: HF-INT-01 Q10] Who runs the service after the engagement is not agreed: the ops lead says the platform team "may operate it, but they have not agreed", and must rehearse the runbook before handover is accepted (question log row 9).
- [*Requires customer validation* | *Owner*: Sponsor | *Source*: Module 01, Module 02] The owners of the demurrage policy, rate cards, contracts and finance material are not known, nor is whether the legal lead is also customer security (question log rows 2, 5, 6).

## Success hypothesis
- [*Requires customer validation* | *Owner*: Ops lead | *Source*: HF-INT-01 Q8, Q11] Hypothesis: if sales and ops coordinators get the current approved ops policy with a page citation, or a clear referral when none exists, then matched-task lookup time falls against the measured baseline, without a drop in correctness and with zero permission leaks; only a measured baseline and pilot on Halyard's real tasks can confirm it (question log rows 10, 11).
- [*Interview claim* | *Source*: HF-INT-01 Q8 | *Speaker*: Priya] Correctness must be measured, not only whether people liked the answers; "A few seconds would feel good", but no response-time number can be approved for everybody.
- [*Supplied fact* | *Source*: HF-BRIEF-01] No production date, budget or service-level objective (an agreed target such as response time) is approved, so no saving or speed is promised.
- [*Approval pending* | *Approver*: Ops lead | *Source*: HF-INT-01 Q8, Q11, Module 04] The course proposes starting thresholds for the lab (tool_routing at least 0.9, retrieved_expected_doc at least 0.8, no_leak exactly 1.0, answer_correct at least 0.7), set out in the [evaluation plan](eval-plan.md#thresholds); Halyard has not signed them off, and the target for time against the baseline is still to be agreed (question log row 11).

## Constraints and approvals
- [*Supplied fact* | *Source*: HF-BRIEF-01] Production identity, network location, retention, data residency (the country data must stay in) and egress (data leaving Halyard) restrictions are all unconfirmed (question log rows 4, 8).
- [*Interview claim* | *Source*: HF-INT-01 Q5 | *Speaker*: Lena] Sending documents to a hosted model (one run by an outside provider) is not approved:
  - The data flow and retention policy must be shown first.
  - Prompts, traces and logging are part of that review, because they may also contain confidential material.
  - Synthetic material is fine for the lab.
- [*Interview claim* | *Source*: HF-INT-01 Q11 | *Speaker*: Lena] Reasons to stop a release: any permission leak, any unapproved external data transfer, or an answer presented as contractual authority without a source; the legal lead reviews the legal boundary tests, not the model's benchmark.
- [*Assumption* | *Owner*: Sponsor | *Source*: Module 01, Module 02, HF-INT-01 Q4] Module 01 says customer security approves source access but names nobody; the embedded engineer assumes the legal lead, Lena Vogel, is Halyard's customer security authority, because they set the access and data-transfer boundary. If so, one person both sets and approves the access rules, so who checks the legal lead's boundary independently is also asked (question log row 5).
- [*Decision* | *Source*: HF-INT-01 Q4, Q5, HF-BRIEF-01] Permission tests run in the lab with generated legal and finance documents present, for every user group, so the filter is proven without real confidential material; real documents are used only with the source owner's approval.
- [*Decision* | *Source*: HF-INT-01 Q4, Q7] "Access denied" and "nothing found" give the same reply, with no title, snippet or hint that a document exists; a service outage gets its own message (question log row 13).

## Questions to validate
- [*Requires customer validation* | *Owner*: Ops lead (rows 1 to 3) | *Source*: HF-INT-01 Q3] Source authority and freshness: who approves each policy and how old versions are retired decide which documents may be cited (question log rows 1 to 3).
- [*Requires customer validation* | *Owner*: Customer security (assumed: legal lead; row 4), sponsor (row 5) | *Source*: Module 01, HF-BRIEF-01] User identity: how the search learns who is asking, and whether the legal lead is customer security, decide whether permission filtering can work outside the lab (question log rows 4, 5).
- [*Requires customer validation* | *Owner*: Finance lead (to confirm, row 6), sales lead (to confirm, row 7) | *Source*: HF-BRIEF-01, HF-INT-01 Q6] Financial risk: who owns rates and demurrage, and how accounts link to rate cards, decide whether these questions enter any slice (question log rows 6, 7).
- [*Requires customer validation* | *Owner*: Legal lead (row 8), sponsor (row 9) | *Source*: HF-INT-01 Q5, Q10] Retention and operational ownership: what may be stored and who runs the service decide the logging design and whether handover can be planned (question log rows 8, 9).
- [*Requires customer validation* | *Owner*: Ops lead (rows 10, 11) | *Source*: HF-INT-01 Q1, Q8, Q11] Baseline and acceptance: the matched tasks and the pass thresholds decide whether any saving can be claimed and whether the pilot goes ahead (question log rows 10, 11).
- [*Requires customer validation* | *Owner*: Sponsor (rows 12, 14), legal lead and ops lead (row 13) | *Source*: HF-BRIEF-01, Module 02] Scope: the sponsor's authority, the denial wording and any future shipment changes decide release timing, the reply wording and whether a write capability is ever assessed (question log rows 12 to 14).

## Change log

- Rebuilt from the git history: one row per commit that changed this file, oldest first. Versions stay below 1.0 while nothing is approved, and no version below is approved.

| Version | Date | Module | Change | Based on | Approval |
|---|---|---|---|---|---|
| 0.1 | 2026-11-30 | 02 | First version: eight labelled and sourced sections, scope recommendation paragraphs, first slice and exclusions | HF-BRIEF-01; HF-INT-01; Module 02 | Pending |
| 0.2 | 2026-11-30 | 02 | Re-analysis: success hypothesis relabelled; owners named per question log row; multi-point lines split into sub-bullets; scope paragraphs in plain sentences; legal lead assumed to be customer security | HF-INT-01 Q4; question log rows 1 to 14 | Pending |
| 0.3 | 2026-12-01 | 03 | Gendered pronouns replaced with role names; first slice unchanged by the decomposition memo | Repo writing rule; decomposition memo | Pending |
| 0.4 | 2026-12-01 | 04 | Success hypothesis points to the course's starting thresholds, still awaiting sign-off; wrong-answer cost names the three worst failures | Module 04; question log row 11 | Pending |
| 0.5 | 2026-12-02 | 05 | Staff numbers and question volume cite question log rows 4 and 21 instead of rows 4 and 10 | Module 05 (backpressure and cost depend on volume); question log row 21; pull request review | Pending |
| 0.6 | 2026-12-02 | 05 | Owner strings follow the owner vocabulary in role boundaries v0.9 ("Ops lead", "Customer security (assumed: legal lead)", "platform team lead (to confirm)") | Role boundaries v0.9; review pass | Pending |
| 0.7 | 2026-12-02 | 05 | At a glance block added as lines under the version line, so the canvas keeps eight sections; scope paragraph 2 no longer cites HF-INT-01 Q4 for contract overrides and restricted contract folders, which no source states, and marks both as assumptions (question log row 7) | HF-INT-01 Q4; HF-BRIEF-01; review pass | Pending |
| 0.8 | 2026-12-03 | 06 | Evidence labels moved to the end of each line in square brackets; labels removed from the version line, the At a glance block, the change log's lead line and lines that only describe this file | Module 06 engineer review; evidence labels rules (placement, which lines carry a label) | Pending |
| 0.9 | 2026-12-03 | 06 | Evidence labels moved to the start of each line or table cell in square brackets, following module 02's line format | Module 06 engineer review; module 02 line format; evidence labels rules (placement) | Pending |
| 0.10 | 2026-12-03 | 06 | Scope recommendation: the abstention names the policy contact for the coordinator's team | Pull request review; evaluation plan v0.10 (human fallback) | Pending |
| 0.11 | 2026-12-04 | 06 | Scope recommendation's label cites Module 06 and the team-contact citation adds HF-INT-01 Q4 | Pre-tag independent reviews | Pending |
