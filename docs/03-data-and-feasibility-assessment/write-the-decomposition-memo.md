# Write the decomposition memo

## Goal
Recommend a bounded experiment rather than the sponsor's full north-star product: compare search and ownership clean-up, permission-aware retrieval and ticket-model tuning; break the recommended spike into work packages with owners, exit criteria, a dependency graph, an estimate range, a timebox and stop and continue rules; separate blockers from risks; and decide what to show at Friday's demo when the approved SOP has no reliable page text and its owner is unavailable, without inventing an approval.

## Steps taken
1. Created [docs/decomposition-memo.md](../decomposition-memo.md) from the course starter, keeping its eight headings in order and replacing each starter line with labelled, sourced lines.
2. Listed what is known and what is unvalidated under "Evidence and uncertainties", with a register separating blockers (which stop the feasibility decision now) from risks (each with likelihood, impact, mitigation and trigger).
3. Scored the three options from 1 to 3 on the course's five criteria, stated why each score is uncertain, and named the finding that would favour a non-AI solution.
4. Replaced the course's dependency-graph boxes with the engagement's own decision dependencies (WP1 to WP8 and the feasibility decision) as a Mermaid diagram, keeping the authority and permission branches parallel.
5. Gave each work package one accountable owner and a checkable exit criterion, keeping capability (the embedded engineer can run it) apart from approval (a Halyard role signs it).
6. Wrote stop, narrow and continue rules, the estimate (timebox, engineering and elapsed ranges, assumptions, findings that would make it larger) and the next decision.
7. Worked through the Friday demo scenario on paper and recorded what would and would not be shown.
8. Confirmed the recommended first slice matches the [discovery canvas](../discovery-canvas.md#first-slice-and-exclusions), so the canvas is unchanged.
9. Added the memo to the [README](../../README.md) review index and ran the gitleaks secrets scan before committing.

## Commands
~~~bash
grep -n '^## ' docs/decomposition-memo.md
grep -c '^| WP[0-9]\|^| FD' docs/decomposition-memo.md
grep -c '^```mermaid' docs/decomposition-memo.md
gitleaks git --redact -v .
gitleaks dir --redact .
git add README.md docs/decomposition-memo.md docs/03-data-and-feasibility-assessment/write-the-decomposition-memo.md
git commit -m "03-data-and-feasibility-assessment: add decomposition memo with option scoring, work breakdown and Friday demo decision"
~~~

## Results
Artefact: [docs/decomposition-memo.md](../decomposition-memo.md).

All eight headings plus the Friday demo decision:

~~~text
$ grep -n '^## ' docs/decomposition-memo.md
6:## Decision requested
11:## Evidence and uncertainties
29:## Options
44:## Recommended thin slice
52:## Work breakdown
74:## Dependencies and owners
89:## Stop and continue rules
98:## Estimate and next decision
114:## Friday demo decision
~~~

Work packages with an owner and exit criterion (WP1 to WP8 plus the feasibility decision), and the dependency graph:

~~~text
$ grep -c '^| WP[0-9]\|^| FD' docs/decomposition-memo.md
9
$ grep -c '^```mermaid' docs/decomposition-memo.md
1
~~~

Option scores (1 weak, 3 strong; evidence, safety, integration effort, operational load, measurable value):

- **Permission-aware retrieval**: 2, 2, 2, 2, 3 (the course's row, kept).
- **Search and ownership clean-up**: 2, 3, 3, 2, 2.
- **Ticket summariser tuning**: 1, 1, 1, 1, 1.

Recommendation: a 3-week spike of 6 to 10 engineering days for permission-aware retrieval over one owner-approved SOP, with the clean-up's owner list as its first work package; the parse spike inside it is timeboxed at 2 to 4 days.

Friday demo decision: a feasibility readout showing a labelled storyboard on a synthetic SOP, the planned permission tests and the parse finding; no answer from the approved SOP and no claim of the ops lead's approval.

## Observations
- *Estimate trusted least*: the 2 to 4 day parse spike. It assumes the approved SOP is a PDF with real text, but nobody has seen the file; if it is a scanned image, text recognition adds 3 to 5 days and the owner must check every page. It would be firmed up by the ops lead sending the approved file (WP1) and a one-hour check of whether its pages hold extractable text, before the spike starts.
- *Why clean-up scores higher but is not recommended alone*: clean-up totals 12 against retrieval's 11 and carries none of the blockers, but it cannot give a page-cited answer or a safe abstention, which is the workflow the interview asks for (HF-INT-01 Q2, Q7). It is kept as WP1 and as the fallback if a blocker cannot be cleared, because a high score cannot outweigh an unresolved blocker.
- *Customer security assumption carried forward*: WP3 is owned by the legal lead as assumed customer security (question log row 5). Because one person would then both set and validate the access rules, WP2 asks the sponsor to name who checks them independently.
- *Friday without the owner*: the course allows manually reviewed material if it is labelled, but a manual transcription of the approved SOP was ruled out, because nobody but the absent owner can confirm it matches the approved text; showing it would imply an approval that was not given.
- *Nothing is built in this course*: every result, test and demo item is planned, so the Friday items are labelled as a storyboard and planned tests rather than a live system.
