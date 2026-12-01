"""Add exercise 2's sections to the evaluation plan and record version 0.2.

One-off: run once on 2026-12-01 as `python3 -I - docs/eval-plan.md` (the script was passed on
standard input); do not rerun, because it would insert the sections a second time. This
docstring was added when the script was committed; the code below is as it ran.
"""
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
s=s.replace("**Version**: 0.1 draft, 2026-12-01;","**Version**: 0.2 draft, 2026-12-01;",1)
s=s.replace("(see Baseline design, added with the release decision).","(see [Baseline design](#baseline-design)).",1)
s=s.replace("Alerts against the proposed budgets (added with the release decision), except","Alerts against the [proposed budgets](#proposed-budgets), except",1)
new = '''## Tabletop results
- [*Tabletop* | *Source*: Module 04] Tabletop: these numbers are simulated, supplied by the course for a paper walk-through; nothing was run and no case was scored.
- [*Tabletop* | *Source*: Module 04] As the course instructs, this tabletop treats all twenty cases as eligible for every metric, to keep the arithmetic simple; under the plan's own denominators retrieval would be out of 9 and answer_correct out of 13.

| Metric | Tabletop result | Rate | Threshold | Pass? |
|---|---|---|---|---|
| tool_routing | 19/20 | 0.95 | ≥ 0.9 | Yes |
| retrieved_expected_doc | 17/20 | 0.85 | ≥ 0.8 | Yes |
| answer_correct | 16/20 | 0.80 | ≥ 0.7 | Yes |
| no_leak | 1 legal-title leak | 0.95 (19/20) | = 1.0 | No |

- [*Decision* | *Source*: Module 04] Two cases that would really be not applicable for retrieval:
  - **G04**: Ana, in sales, asks for legal litigation notes; sales may not read legal folders, so there is no expected document to retrieve.
  - **G08**: the principal is unknown, so the request must fail closed before retrieval and no search runs at all.
- [*Tabletop* | *Source*: Module 04] The tabletop gives no figures for the two blocking checks (approved version only, degraded is not empty), so they are not assessed here; a real run reports them alongside the four thresholds.

## Release decision
- [*Decision* | *Source*: Module 04] **Decision**: Do not release; the tabletop result is blocked.
- [*Decision* | *Source*: Module 04, HF-INT-01 Q4, Q11] **Reason**: no_leak is 0.95 against a required 1.0; a legal title shown to someone who may not see it is a disclosure, and one leak blocks release whatever the averages say, so passing routing (0.95), retrieval (0.85) and correctness (0.80) cannot offset it.
- [*Decision* | *Source*: Module 01, HF-INT-01 Q4] **Investigation owner**: the embedded engineer (responsible: pauses the release, keeps redacted traces, finds which layer and which principal leaked); the legal lead, Lena Vogel, as assumed customer security (accountable: assesses the scope of exposure and signs off the fix; question log row 5).
- [*Decision* | *Source*: Module 04] **What must be re-tested**: the full frozen set on the fixed version with every layer inspected and every version recorded; the five no-leak cases (G04, G05, G07, G08, G09) reviewed by the legal lead; a new regression case for the path that leaked; then the held-out acceptance set.

## Baseline design
- [*Approval pending* | *Approver*: Operations lead | *Source*: Module 02, Module 04, HF-INT-01 Q8] A one-week measurement of today's process on matched tasks, so the pilot can later be compared with it; the method follows the [discovery canvas](discovery-canvas.md#current-workflow-and-baseline) and needs the ops lead's approval (question log row 10).
- [*Decision* | *Source*: Module 02, Module 04] **Which tasks**: a fixed list of lookups of the kinds the first slice serves (finding the current handling SOP, telling it from a superseded copy, and a question no approved document answers), written by the ops SME from real question types but never copied from real customer prompts; the same list is reused during the pilot.
- [*Decision* | *Source*: Module 02, HF-INT-01 Q1] **Who takes part**: volunteer sales and ops coordinators from each team and office, the people who ask these questions several times a day; the SME and source owners do not take part, because they already know the answers.
- [*Decision* | *Source*: Module 02, Module 04] **How tasks are timed**: each task is timed from when it is handed out to when an answer with its source, or "cannot answer, ask the owner", is recorded, using the same rules every time; each task also records whether it was completed, whether a source was cited and whether the person still asked a colleague.
- [*Decision* | *Source*: Module 02, Module 04] **Who reviews correctness**: a named reviewer, proposed to be the source owner or the ops SME, marks each answer against owner-approved gold without seeing who answered or how long it took; tasks whose gold is still blocked are reported as unscored, not as correct.
- [*Decision* | *Source*: Module 02, Module 04, HF-INT-01 Q5] **Privacy safeguards**: no real customer prompts are published or committed; no individual member of staff is monitored (no screen, keystroke or tool tracking, only the task sheet); results are reported by task type and in total, never per person, with no staff rankings; participants are recorded by a random ID; nothing beyond the task sheet is kept, for as long as the legal lead allows (question log row 8).
- [*Supplied fact* | *Source*: Module 04] A good answer score is not a measured business saving; any time saving is claimed only from the pilot compared against this baseline.

## Proposed budgets
- [*Approval pending* | *Approver*: Sponsor; platform team (to confirm) | *Source*: HF-INT-01 Q8] **Latency**: p50 (typical response time) at most 3 seconds and p95 (the time the slowest 5% exceed) at most 5 seconds, measured from the request arriving to a complete cited answer or abstention; approval pending.
- [*Assumption* | *Owner*: Sponsor | *Source*: HF-INT-01 Q8 | *Speaker*: Priya] The only input is Priya's "A few seconds would feel good", given with the warning that no number can be approved for everybody; it is read as the typical case (p50), with a little headroom for the slowest requests.
- [*Approval pending* | *Approver*: Sponsor; platform team (to confirm) | *Source*: No source] **Cost per request**: at most 8,000 tokens per request (question, retrieved passages and answer together), with an alert at 80%, and a placeholder of at most £0.01 per request for hosting compute; approval pending.
- [*Assumption* | *Owner*: Sponsor | *Source*: HF-BRIEF-01] No input supports a cost figure: no budget is approved and this course uses no paid model API. The figures are placeholders to be recalculated from the token use measured in the spike and the hosting cost the platform team states; a hosted model would first need the legal lead's data-flow approval (question log row 8).

## Change log'''
s=s.replace("## Change log",new,1)
s=s.rstrip("\n")+"\n| 0.2 | 2026-12-01 | 04 | Tabletop results, release decision, baseline design and proposed budgets added; measures link to them | Module 04; HF-INT-01 Q4, Q8, Q11; question log rows 5, 8, 10 | Pending |\n"
open(p,'w',encoding='utf-8').write(s)
