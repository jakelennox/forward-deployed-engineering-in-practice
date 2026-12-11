# Ask Halyard expansion recommendation

- v0.4, Draft

## Summary
- **Purpose**: compares five candidate slices on user value, evidence readiness, permission complexity, operating cost and reversibility, and recommends one bounded experiment.
- **Decision needed**: the sponsor approves the experiment once the first pilot exits stage 3; the ops lead, Tom Reyes, names an owner for each added policy (question log [row 2](discovery-question-log.md#row-2)); no deadline has been agreed yet.
- **Status**: Recommendation only; nothing is built, and the first pilot has not run.
- **Open questions**: [question log](discovery-question-log.md) rows [2](discovery-question-log.md#row-2) (owner per policy), [10](discovery-question-log.md#row-10) (baseline), [11](discovery-question-log.md#row-11) (pass thresholds), [17](discovery-question-log.md#row-17) (files more restricted than their folder); the pilot's own blockers come first (see [Links to the problem and blockers](#links-to-the-problem-and-blockers)).
- **Handover reader**: the sponsor deciding what comes after the pilot, and the ops lead as source authority.

## About this recommendation

- Terms are in the [glossary](glossary.md); open questions are tracked by row number in the [question log](discovery-question-log.md).
- Expansion does not mean ingesting every folder or switching on write actions. If the first pilot did not improve matched-task outcomes, the team investigates or stops before scaling. [*Supplied fact* | *Source*: Module 07]
- **Assume no new access approvals**: the comparison counts as ready only what the approvals already planned for the pilot allow. A candidate that needs a new access approval is not recommended now. [*Decision* | *Source*: Module 07]

## Candidate slices in brief

- A candidate slice is one possible next piece of work after the first slice: a small addition to *Ask Halyard* that is built, tested and then kept or removed on its own.
- **More approved ops policies**: lets staff ask about other ops policies, not only the handling SOP; recommended once each policy has a named owner. [*Decision* | *Source*: Module 07]
- **Account-specific rate-card lookup**: would tell sales which rate card applies to a customer account; not now, because nobody owns the rate cards and it needs new access approvals. [*Decision* | *Source*: Module 07]
- **Read-only CRM tools**: would show account and shipment status next to the policy answer; not now, because the CRM has no named data owner and it needs a new access approval. [*Decision* | *Source*: Module 07]
- **Ticket summarisation**: would summarise past support cases; not now, because tickets hold personal data, have no owner or retention rule, and are not approved policy. [*Decision* | *Source*: Module 07]
- **Shipment changes**: would let staff change a live shipment from an answer; not a candidate, because changing shipments is a separate high-risk workflow. [*Decision* | *Source*: Module 07]

## Comparison

- Each candidate is judged on the course's five criteria. The question log rows named in each cell hold the open unknowns; none of them is answered. [*Decision* | *Source*: Module 03, Module 07]

| Candidate slice | User value | Evidence readiness | Permission complexity | Operating cost | Reversibility | Verdict |
|---|---|---|---|---|---|---|
| More approved ops policies | Same users, more questions answered | Needs an owner list per policy ([row 2](discovery-question-log.md#row-2)) and a file-level access check ([row 17](discovery-question-log.md#row-17)) | Same ops boundary as the pilot | Low: the same pipeline, more sources | Easy: remove the sources from the approved-version list and re-index | Recommend, after owners are named and the pilot exits stage 3 |
| Account-specific rate-card lookup | Sales could quote from the current rate card | No owner for rate cards or the demurrage policy ([row 6](discovery-question-log.md#row-6)); the link from a CRM account to its rate card is unknown ([row 7](discovery-question-log.md#row-7)) | New: per-account access, contract overrides and finance data | Medium: a CRM link plus a "this is not a quote" control | Hard: a wrong quote can reach a customer before it is withdrawn | Not now: needs new access approvals and a costed wrong-quote example |
| Read-only CRM tools | Staff could see account and shipment status beside the policy | No CRM data owner and no personal-data field list ([row 15](discovery-question-log.md#row-15)) | New: per-entity access and personal data in contact fields | Medium: a token, rate limits and outage handling for a second system | Medium: disable the tool, but cached records must also be removed | Not now: needs a CRM data owner and a new access approval |
| Ticket summarisation | Faster reading of past support cases | No ticket data owner, field description or retention rule ([row 16](discovery-question-log.md#row-16)); tickets are not authoritative policy | New: personal data in tickets and a retention decision | High: fine-tuning needs scrubbed data, frozen held-out sets and a comparison against an untuned baseline | Hard: a trained model cannot forget data it was trained on | Not now: needs a data owner, a retention rule and feasibility evidence |
| Shipment changes | Staff could act on a policy answer directly | A separate discovery has not started ([row 14](discovery-question-log.md#row-14)) | Highest: write access to live shipments | High: authorisation, audit and human control | Hard: a wrong change has already happened | Not a candidate: separate high-risk workflow |

- **User value of more ops policies**: unmeasured; the pilot's matched-task comparison is the first evidence of value for any ops policy. [*Assumption* | *Owner*: Ops lead | *Source*: Module 07]
- **User value of rate cards, CRM tools and tickets**: the brief names each as a source staff use today; no user has been asked what they would gain. [*Interview claim* | *Source*: HF-BRIEF-01]
- **Source authority**: a shipment status comes from the CRM and a policy from an approved document; support tickets help with summaries and patterns but are not authoritative policy. [*Supplied fact* | *Source*: Module 03]

## Recommendation

- **Slice**: add more approved ops policies to the pilot's service, for the same users, through the same `searchChunks` permission check. [*Decision* | *Source*: Module 07]
- **Hypothesis**: staff answer more matched-task questions with the approved, cited answer, with no additional leak, superseded version cited or outage reported as "no relevant document". [*Assumption* | *Owner*: Ops lead | *Source*: Module 02, Module 07]
- **Source owner**: the ops lead owns the slice as source authority, with one named owner for each added policy, recorded with file, version, approver and approval date (question log [row 2](discovery-question-log.md#row-2)). [*Requires customer validation* | *Owner*: Ops lead | *Source*: Module 02, Module 07]
- **Timebox**: two weeks, starting after the first pilot exits stage 3. No source gives a length; the sponsor sets it. [*Assumption* | *Owner*: Sponsor | *Source*: No source]
- **Acceptance gates**: the same four thresholds and both blocking checks as the pilot, from the [evaluation plan](eval-plan.md#thresholds), on the pilot release set plus the new cases below; the ops lead approves the results and the legal lead signs the no_leak results. [*Decision* | *Source*: Module 04, Module 07]
- **New cases**: each added policy gets cases for a grounded answer, its superseded copy and a user who may not see it. They are proposed for golden set GS-0.3 and run only after review. [*Decision* | *Source*: Module 04]
- **File-level access check**: a file can be more restricted than its folder (question log [row 17](discovery-question-log.md#row-17)). Each file's access is checked before indexing, and a narrower file is left out, because no new access approval is assumed. [*Decision* | *Source*: Module 03, Module 07]
- **Security line for each added policy file**: each file is a new input source. Its text is data, never instructions; it stays inside *Halyard*'s approved environment; only principals its access rule allows can retrieve it; retention follows question log [row 8](discovery-question-log.md#row-8). [*Decision* | *Source*: Module 05, Module 07]
- **Start conditions**: the experiment starts only if the first pilot improved matched-task outcomes against the [baseline](eval-plan.md#baseline-design), and only once each added policy has a named owner (question log [row 2](discovery-question-log.md#row-2)); otherwise the team investigates or stops before scaling. [*Decision* | *Source*: Module 07]
- **Stop rule**: stop the experiment if any leak, any superseded version cited as current, or any outage reported as "no relevant document" happens during the timebox. [*Decision* | *Source*: Module 04, Module 07]
- **Removal**: stopping removes the added files from the approved-version list, re-indexes, invalidates caches and runs the full pilot release set again. [*Decision* | *Source*: Module 07]

## Links to the problem and blockers

- **Original problem**: staff often ask colleagues which version of a policy is authoritative, because guidance is spread across a shared drive, CRM records and old support tickets ([charter](engagement-charter.md)). [*Supplied fact* | *Source*: HF-BRIEF-01]
- **Why this slice serves it**: the first slice answers from one policy, the handling SOP. More ops policies reduce the "cannot answer" replies that the [limitations statement](limitations-statement.md) lists under source coverage. [*Decision* | *Source*: Module 02, Module 07]
- **Current blockers**: the experiment cannot start before the pilot it extends. The pilot's open blockers are in the [handover pack](handover-pack.md#open-risks), led by question log rows [1](discovery-question-log.md#row-1), [5](discovery-question-log.md#row-5), [8](discovery-question-log.md#row-8), [9](discovery-question-log.md#row-9), [11](discovery-question-log.md#row-11) and [20](discovery-question-log.md#row-20). [*Requires customer validation* | *Owner*: Owner named in each row | *Source*: Module 07]
- **Evidence first**: the recommendation stands only if the first pilot improves matched-task outcomes; the [exercise evidence](07-handover-operations-and-expansion/recommend-evidence-led-expansion.md#observations) names the result that would withdraw it. [*Decision* | *Source*: Module 07]

## Change log

| Version | Date | Module | Change | Based on | Approval |
|---|---|---|---|---|---|
| 0.1 | 2026-12-07 | 07 | First version: five candidate slices compared; more approved ops policies recommended with hypothesis, source owner, timebox, gates, file-level access check, security line and stop rule | Module 07; question log rows [2](discovery-question-log.md#row-2), [6](discovery-question-log.md#row-6), [7](discovery-question-log.md#row-7), [14](discovery-question-log.md#row-14) to [17](discovery-question-log.md#row-17); evaluation plan v0.13; handover pack v0.1 | Pending |
| 0.2 | 2026-12-10 | 07 | Source owner line given a verb; description lines moved below the Summary; also records the Summary section opening (commit 0ba8b9d) and the end-of-line labels, question log links and italics (commit bef52c0), which had no change-log row | Module 07 fresh-clone audit (Exercise 2 step 4); review pass | Pending |
| 0.3 | 2026-12-10 | 07 | Candidate slices in brief added above the comparison: one plain line per candidate with what it would let staff do, its verdict and the main reason | Module 07 fresh-clone read (Exercise 3 step 4) | Pending |
| 0.4 | 2026-12-11 | 07 | The pilot's matched-task result and a named owner for each added policy become start conditions, so the stop rule keeps only conditions a result during the timebox can trigger; the acceptance gates name who approves the results | Module 07 ("If the first pilot did not improve matched-task outcomes, investigate or stop before scaling"); review pass | Pending |
