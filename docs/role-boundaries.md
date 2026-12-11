# Ask Halyard role boundaries

- v0.15, Draft

## Summary
- **Purpose**: Separates the doer (responsible) from the approver (accountable) for 5 activities, so nobody approves their own work.
- **Decision needed**: The sponsor confirms who approves source access and who checks the legal lead independently (question log [row 5](discovery-question-log.md#row-5)), and which team makes production changes ([row 20](discovery-question-log.md#row-20)); no deadline has been agreed yet.
- **Status**: Draft; every row approval pending.
- **Open questions**: [question log](discovery-question-log.md) rows [5](discovery-question-log.md#row-5) (source access approver), [9](discovery-question-log.md#row-9) (operating team), [20](discovery-question-log.md#row-20) (customer IT and the platform team).
- **Handover reader**: Anyone at *Halyard* or on the next team asking who signs what.

## Who does the work and who approves it

- **What this file is**: Who does the work (responsible) and who approves it (accountable) for the 5 activities module 01 names: discovery, source approval, deployment, incident response and acceptance. Labels and sources are explained in [evidence-labels.md](evidence-labels.md).
- **Job titles**: The titles in brackets in the table show who holds each role; a made-up title is allowed, a made-up approval is not. [*Supplied fact* | *Source*: Module 01]
  - The ops lead is Tom Reyes, named in the course's list of *Halyard* people. [*Supplied fact* | *Source*: Module 02]
  - Customer security is assumed to be the legal lead, Lena Vogel, because they set the access and data-transfer boundary (question log [row 5](discovery-question-log.md#row-5)). [*Assumption* | *Owner*: Sponsor | *Source*: Module 02, HF-INT-01 Q4]
  - "Head of operations" and "senior operations coordinator" are placeholders invented for this file, because no course source names those roles. [*Assumption* | *Owner*: Sponsor | *Source*: Module 01]
  - Customer IT, which makes deployment changes and restores infrastructure, is assumed to be the platform team that may operate the service after handover; the course names the platform team but no separate IT group (question log [row 20](discovery-question-log.md#row-20)). [*Assumption* | *Owner*: Sponsor | *Source*: Module 01, HF-INT-01 Q10]
- **Owner vocabulary**: Every artefact spells each owner one way: sponsor; ops lead, Tom Reyes; legal lead, Lena Vogel; customer security (assumed: legal lead); customer IT (assumed: platform team); platform team lead (to confirm); operations SME; embedded engineer; finance lead, sales lead, CRM data owner and support data owner, each (to confirm); from module 07, platform duty role (the operating team's on-call role, filled by the platform team lead (to confirm) until question log [row 9](discovery-question-log.md#row-9) names it), AI service maintainer (the embedded engineer during the engagement, then the platform team lead (to confirm)), and the backups sponsor backup, ops lead backup, customer security backup and platform backup duty role, each (to confirm). The first use in a file gives the role then the name, later uses the short role; the assumptions are in the lines above. [*Decision* | *Source*: Module 01, Module 02, Module 05]
- **Approvals**: No approval below has happened, so every row is approval pending. [*Approval pending* | *Approver*: Sponsor | *Source*: Module 01]

| Activity | Responsible (does the work) | Accountable (approves) | Status |
|---|---|---|---|
| Discovery | Embedded engineer interviews staff, keeps the question log, times the baseline and drafts the evaluation questions | Sponsor (head of operations) | Approval pending |
| Source approval (access) | Embedded engineer prepares the access request for each source; each source owner confirms which version is current | Customer security (assumed: legal lead, Lena Vogel) | Approval pending |
| Deployment | Embedded engineer prepares the release and its evidence; customer IT (assumed: platform team; question log [row 20](discovery-question-log.md#row-20)) makes the change | Ops lead (accepts production use), with customer security able to block on access grounds | Approval pending |
| Incident response | Embedded engineer pauses the affected path and gathers evidence during stages 1 and 2; from handover, the platform duty role does this work (question log [row 9](discovery-question-log.md#row-9)); customer IT (assumed: platform team) restores infrastructure | Customer security for access-control incidents; for service incidents, the ops lead, who approves reopening, because the platform duty role does the work and nobody approves their own work. Reopening after an access-control incident needs customer security and the independent reviewer named through question log [row 5](discovery-question-log.md#row-5) together, because customer security also owns the incident ([runbook](runbook.md#scenario-5-suspected-permission-leak)) | Approval pending |
| Acceptance (production use) | Embedded engineer presents the evidence; operations SME (senior operations coordinator) scores the question set | Ops lead, Tom Reyes | Approval pending |

## Duties that remain with customer security and operations

- **Customer security**: These duties stay with *Halyard*'s security function, even where the embedded engineer could do them technically. [*Approval pending* | *Approver*: Customer security | *Source*: Module 01]
  - Granting and revoking source access. [*Supplied fact* | *Source*: Module 01]
  - Applying the access boundary that the legal lead sets (who may see what); if the legal lead is customer security, as assumed, an independent check of that boundary is needed (question log [row 5](discovery-question-log.md#row-5)). [*Assumption* | *Owner*: Sponsor | *Source*: Module 02, HF-INT-01 Q4]
  - Leading access-control incidents. [*Approval pending* | *Approver*: Customer security | *Source*: No source]
  - Signing off that the permission tests cover every user group before each release. [*Approval pending* | *Approver*: Customer security | *Source*: No source]
  - No course source names a security person, team or job title; "customer security" appears only as a function in module 01, and the legal lead is assumed to fill it until the sponsor confirms (question log [row 5](discovery-question-log.md#row-5)). [*Requires customer validation* | *Owner*: Sponsor | *Source*: Module 01, Module 02]
- **Operations**: These duties stay with *Halyard*'s operations function. [*Approval pending* | *Approver*: Ops lead | *Source*: Module 01]
  - Naming source owners and resolving conflicting versions; the ops lead can name the current handling SOP for the pilot, and the other policies need an owner list. [*Interview claim* | *Source*: HF-INT-01 Q3 | *Speaker*: Tom]
  - Accepting production use. [*Supplied fact* | *Source*: Module 01]
  - Providing SME time for the question set. [*Approval pending* | *Approver*: Ops lead | *Source*: Module 01]
  - Owning the service after handover is not agreed: the platform team may run it but has not agreed, and must rehearse the runbook before handover is accepted (question log [row 9](discovery-question-log.md#row-9)). [*Interview claim* | *Source*: HF-INT-01 Q10 | *Speaker*: Tom]
- **Embedded engineer, by contrast**: Does the work and produces the evidence. [*Supplied fact* | *Source*: Module 01]
  - Can stop a release on a failed gate. [*Approval pending* | *Approver*: Sponsor | *Source*: No source]
  - Approves nothing on *Halyard*'s behalf. [*Supplied fact* | *Source*: Module 01]

## Tensions

- **Sponsor wants speed**: Pushes against the Evidence gate line (release before SME review and leak tests finish); the ops lead decides, customer security can block on access grounds, and the permission tests are not waived. [*Assumption* | *Owner*: Sponsor | *Source*: Module 01, HF-BRIEF-01]
- **Legal wants confidentiality**: Pushes against the First users line (keep sales off until legal documents, titles included, are proven hidden from them); the legal lead sets that boundary and, as the assumed customer security authority, decides. [*Assumption* | *Owner*: Legal lead | *Source*: Module 01, Module 02, HF-INT-01 Q4]
- **Operations wants reliability**: Pushes against the Outcome line (a speed measure can reward fast but wrong answers); the ops lead decides at acceptance. [*Assumption* | *Owner*: Ops lead | *Source*: Module 01, HF-INT-01 Q8]

## Capacity reduction

If delivery capacity halves, the user outcome stays (a current, approved, cited answer, faster than today) for a narrower workflow. The embedded engineer stops these first, in order: [*Approval pending* | *Approver*: Sponsor | *Source*: Module 01]

1. **Old support tickets as a source**: They are the most version-mixed material and the most likely to hold customer details. [*Approval pending* | *Approver*: Sponsor | *Source*: HF-BRIEF-01]
2. **The customer records system as a source**: The pilot answers from the handling SOP only. [*Approval pending* | *Approver*: Sponsor | *Source*: HF-BRIEF-01]
3. **Sales staff onboarding**: Operations staff pilot first; sales follow once their access rules are mapped and tested. [*Approval pending* | *Approver*: Sponsor | *Source*: No source]
4. **Polish**: Covers answer formatting and usage reporting beyond what the evidence gate needs. [*Approval pending* | *Approver*: Sponsor | *Source*: No source]

What stays, unchanged: [*Approval pending* | *Approver*: Sponsor | *Source*: Module 01]

- Permission tests for every user group in the pilot, including checks that legal documents and their titles stay hidden. [*Approval pending* | *Approver*: Customer security | *Source*: Module 01]
- The SME-reviewed question set and expected behaviour. [*Approval pending* | *Approver*: Ops lead | *Source*: Module 01]
- A citation on every answer, or abstention. [*Approval pending* | *Approver*: Ops lead | *Source*: Module 01]
- The degraded-mode message with a human fallback when search is unavailable. [*Approval pending* | *Approver*: Ops lead | *Source*: Module 01]
- **The escalation line**: An access-control failure pauses the release. [*Approval pending* | *Approver*: Customer security | *Source*: Module 01]

The reduced scope goes to the sponsor for sign-off; nothing is cut silently. If the narrower scope still cannot meet the date, the date moves, not the permission tests. [*Approval pending* | *Approver*: Sponsor | *Source*: Module 01]

## Change log

| Version | Date | Module | Change | Based on | Approval |
|---|---|---|---|---|---|
| 0.1 | 2026-11-24 | 01 | First draft: responsibility matrix for five activities, duties kept by customer security and operations, approvals register (all pending) and the capacity-halving decision | Module 01 | Pending |
| 0.2 | 2026-11-24 | 01 | Capacity reduction list expanded with the outcome link, cost, risk and ordering reason for each item | Module 01 capacity exercise | Pending |
| 0.3 | 2026-11-26 | 01 | Reworked to the current module 01 text: responsible and accountable table, retained duties, tensions and capacity reduction, every line labelled | Module 01 | Pending |
| 0.4 | 2026-11-26 | 01 | Line titles formatted in bold | Repo writing rules | Pending |
| 0.5 | 2026-11-30 | 02 | Brought to the module 02 label rules: duties split into labelled sub-lines; the legal lead sets the access boundary; post-handover owner not agreed; job titles in sentence case | HF-INT-01 Q4, Q10; question log [row 9](discovery-question-log.md#row-9) | Pending |
| 0.6 | 2026-11-30 | 02 | Customer security assumed to be the legal lead; the operations lead named as Tom Reyes; independent check asked for | HF-INT-01 Q4; Module 02 list of people; question log [row 5](discovery-question-log.md#row-5) | Pending |
| 0.7 | 2026-12-01 | 03 | Gendered pronouns replaced with role names | Repo writing rule: no gendered pronouns unless the course states them | Pending |
| 0.8 | 2026-12-02 | 05 | Customer IT assumed to be the platform team (Deployment and Incident response rows); "Source approval" renamed "Source approval (access)" to separate it from the readiness plan's version approval | Module 05 readiness plan and ADR; HF-INT-01 Q10; question log [row 20](discovery-question-log.md#row-20); pull request review | Pending |
| 0.9 | 2026-12-02 | 05 | Owner vocabulary added; the acceptance row and prose use "ops lead" | Module 01, Module 02, Module 05; review pass | Pending |
| 0.10 | 2026-12-02 | 05 | At a glance block added; Deployment accountable is the ops lead, who accepts production use, so customer IT no longer both makes and approves the change; the five activities are named here, since the charter does not list them | Module 01 ("The operations lead accepts production use"; five activities); readiness plan v0.7; review pass | Pending |
| 0.11 | 2026-12-03 | 06 | Evidence labels moved to the end of each line in square brackets; labels removed from the version line, the At a glance block, the change log's lead line and lines that only describe this file | Module 06 engineer review; evidence labels rules (placement, which lines carry a label) | Pending |
| 0.12 | 2026-12-03 | 06 | Evidence labels moved to the start of each line or table cell in square brackets, following module 02's line format | Module 06 engineer review; module 02 line format; evidence labels rules (placement) | Pending |
| 0.13 | 2026-12-07 | 07 | Acceptance row named "Acceptance (production use)", because the handover pack also records the sponsor's business acceptance; owner vocabulary adds platform duty role, AI service maintainer and four backup roles | Module 07; Module 01; handover pack v0.1 | Pending |
| 0.14 | 2026-12-10 | 07 | Summary section followed by its own heading for the table and job titles; Incident response names the platform duty role for service incidents once the platform team agrees to operate, and the two approvers who reopen after an access-control incident; two capacity lines given a verb; also records the Summary section opening (commit 0ba8b9d) and the end-of-line labels, question log links and italics (commit bef52c0), which had no change-log row | Module 07 fresh-clone audit (Exercise 2 step 4); review pass | Pending |
| 0.15 | 2026-12-11 | 07 | Incident response: the embedded engineer does the work during stages 1 and 2 and the platform duty role from handover; the ops lead approves reopening after a service incident; the Evidence gate tension names the ops lead as decider with customer security able to block; capacity item 2 names the handling SOP | Module 07 ("Service operation"; handover); Module 02 first slice; review pass | Pending |
