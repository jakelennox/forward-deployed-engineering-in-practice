# Evidence labels

How the embedded engineer knows each statement. Each label names a kind of evidence, and so how much a reader can trust the statement. *Halyard* is fictional and nothing is built, so every claim in an artefact carries a label. Label names are from module 01 of the course, written in sentence case.

## Rules

- Never record an approval, test run or measurement that did not happen.
- **Which lines carry a label**: a line carries a label when it states something about *Halyard*, its people, data, systems or approvals, or about the engagement's plans, decisions, results or simulated numbers. A line that applies a course rule keeps its label, so the reader can see the rule is the course's; a line that mixes a pointer with a claim keeps it too. Lines that only describe the document carry none: the version line, the Summary section's purpose, decision, status, open questions and handover reader lines, and lines that say how to read a table or section, who the handover reader is or where terms are found. A bullet is not always a claim.
- Where the rule comes from: module 01 says "every line you write says how you know it" and module 02 "Every line carries an evidence label from module 01 and, where it has one, a source"; modules 02 to 07 repeat "Label every line". A line about the document's own layout has nothing to know, so labelling it added noise without telling the reader anything. The engineer narrowed the rule in module 06.
- An artefact is "the document you would hand the client" (module 01). Labels apply to the artefacts listed in the [README](../README.md) review index and to answers an evidence file holds because they have no artefact of their own, such as module 06's scope response and decision note. The business context, the glossary, this file and the rest of each evidence file are not artefacts.
- A "line" is one labelled claim: a single statement written as its own bullet with its label and source. Module 02 asks for claims to be written "as a labelled line with its source", and every course example line holds one claim. A physical line of text is not the unit.
- In the demo script, a segment's Purpose line carries the segment's label, and every field under the same segment heading (Duration, Status, Principal and the rest of the course starter's fields) shares it, as sub-bullets share their parent's. The course's segment starter shows those fields as plain lines at one level, so they are written as top-level bullets, not sub-bullets.
- A labelled line may break its parts into unlabelled sub-bullets when it holds a list (for example the steps of a method). The sub-bullets are parts of the parent claim, share its label and source, and do not count as separate lines.
- Labels and attribute names are written in sentence case: only the first letter of the first word is capitalised, e.g. `Interview claim`, `Approval pending`. Both are italic inside the brackets, e.g. `[*Approval pending* | *Approver*: Sponsor | *Source*: Module 01]`; attribute values are plain.
- Every label carries a source, so every claim is visibly traced. When a claim has no source yet, its source is written `No source`. The course says "Every line carries an evidence label from module 01 and, where it has one, a source"; the engineer's rule shows the gap instead of leaving it out.
- Source values: `HF-BRIEF-01` (client brief), `HF-INT-01 Q<n>` (interview exchange), `Module <NN>` (course module text) or `No source`. Several sources are separated by commas.
- Attributes, each written `*Name*: value` and separated by ` | `:
  - **Source**: on every label.
  - **Speaker**: on interview claims; the person quoted.
  - **Owner**: on assumptions and on lines that require customer validation; the role that must confirm it (a *Halyard* role, or the embedded engineer for the repo's own working rules).
  - **Approver**: on approval pending lines; the *Halyard* role that must sign off.
- **Placement**: one standard in every artefact: the label ends the line, in square brackets, after the claim: `- **Field**: Text. [*Interview claim* | *Source*: HF-INT-01 Q1 | *Speaker*: Priya]`. In a table it ends the cell. The course sets two forms: module 01 says "End every line with a label in brackets: (assumption)", and module 02 gives a "line format" with the label first, for the canvas. Modules 02 to 06 used the label-first form. In module 07 the engineer moved every label to the end, because long labels (an owner and several sources) came before the subject, and the handover reader needs the subject first. One placement in every file, the canvas included, lets reviewers, the embedded engineer and *Halyard*'s stakeholders find the evidence in the same place. The label's contents follow the rules above. The module tags keep the earlier forms.
- An unknown that only *Halyard* can resolve is stated plainly where it arises, labelled `Requires customer validation`, with the question log row that tracks it, e.g. "(question log [row 5](discovery-question-log.md#row-5))". The question itself, with its owner, evidence, date and decision, lives in [discovery-question-log.md](discovery-question-log.md). The course calls a charter "one page" and says "A follow-up is only useful with an owner, the evidence needed, a date and the decision it affects".
- Module 01 artefacts were first written with only Assumption and Approval pending, as module 01 required. From module 02 onwards, any label below may be used where it is accurate.
- In a two-column field table (such as the data inventory's one table per source), each field value is a line and starts with its own label; the "Validation status" field names the labels that apply to the row as a whole, so it carries no bracketed label of its own. Table cells escape the separator as `\|` so the table renders.
- In other tables (registers, scoring tables, work-package lists), a labelled line directly above the table states the label that applies to its rows, as the question log does.
- The course's "planned" results use the `Planned / not verified` label.
- The course's "not verified" status, written wherever only a plan exists, uses the `Planned / not verified` label; a register or readiness table's Status column may read "Not verified" under a lead line carrying that label.
- The course's simulated results (numbers it supplies for a paper walk-through and asks to be labelled "simulated" or "tabletop") use the `Tabletop` label, on the section's lead line and on every line that states a simulated number.
- The course's "storyboard" marking (a mock-up of a screen or response) uses the `Storyboard` label, and its "tabletop" marking (a walk-through on paper with simulated numbers) uses the `Tabletop` label; both are also course terms in the [glossary](glossary.md) with the same meaning.
- A rehearsal held alone is written "self-review" in the text and one held with a real person "peer"; these are rehearsal statuses, not labels, and the line carries the label that fits its claim.
- A "recorded fallback" (an earlier captured result shown with its date and version) is never presented as live; nothing has been captured for *Ask Halyard*, so no artefact shows one.
- A module that adds, renames or changes a label is recorded here, and any conflict is flagged to the engineer.

## Labels

The label names and meanings are verbatim from module 01. The "First used" column is the embedded engineer's addition: it records the first module whose artefacts use each label. Module 01 says only that it "needs only the first two labels; come back to this table in later modules", without naming which module introduces each of the others, so a label not used in any artefact yet reads "Not used yet".

| Label | Use it when | First used |
|---|---|---|
| Assumption | It is your working guess and needs an owner to confirm it | Module 01 |
| Approval pending | A sign-off is needed and has not happened | Module 01 |
| Supplied fact | It is stated in the brief or the module text | Module 02 |
| Interview claim | Someone said it in the interview; nobody measured it | Module 02 |
| Decision | It is a choice you recommend, with your reason | Module 02 |
| Planned / not verified | It is designed but not built or tested | Module 03 |
| Requires customer validation | Only the customer's real data or people can confirm it | Module 02 |
| Tabletop | You walked through it on paper with simulated numbers | Module 04 |
| Storyboard | It is a mock-up of a screen or response | Module 03 |

## Provisional rules

Not stated by the course; proposed by the embedded engineer to fill gaps in module 01. Re-checked against module 02 on 2026-11-30 and modules 03 and 04 on 2026-12-01 and modules 05 and 06 on 2026-12-02 with no conflicts found; re-checked again with each new module, and any difference is flagged and the rule updated or dropped.

- **Evidence strength**: Supplied fact over interview claim over assumption; where a measured and a claimed figure disagree, the measured one is used and the gap is flagged. Inferred from the label definitions ("nobody measured it"). [*Assumption* | *Owner*: Embedded engineer | *Source*: Module 01]
- **Decision precedence**: The accountable role for the activity in [role-boundaries.md](role-boundaries.md) decides; the permission gate is never traded for speed or scope. The course says "the permission tests stay" and the reply "must keep the permission gate". [*Assumption* | *Owner*: Embedded engineer | *Source*: Module 01]
- **Stakeholder conflicts**: Where two stakeholders' claims contradict each other, or a claim contradicts a supplied fact, both sources are recorded and the conflict is flagged to the engineer; neither is chosen silently. Module 02 says the same: "Keep those conflicts visible instead of smoothing them into agreement". [*Assumption* | *Owner*: Embedded engineer | *Source*: Module 01, Module 02]
- **One label per line**: The most cautious label that applies, e.g. `Approval pending` over `Decision` until sign-off happens. [*Assumption* | *Owner*: Embedded engineer | *Source*: No source]
