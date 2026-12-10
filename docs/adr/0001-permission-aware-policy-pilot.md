# 0001: Permission-aware policy pilot

- v0.9, Draft

## Summary
- **Purpose**: records why the pilot recommends the local PostgreSQL-first slice with hybrid search, and the observable triggers that would reopen the choice.
- **Decision needed**: the sponsor approves the scope, the legal lead, Lena Vogel, the data flow, and the platform team lead (to confirm) the operation (question log rows [8](../discovery-question-log.md#row-8), [9](../discovery-question-log.md#row-9), [12](../discovery-question-log.md#row-12)); no deadline has been agreed yet.
- **Status**: proposed; approval pending.
- **Open questions**: [question log](../discovery-question-log.md) rows [4](../discovery-question-log.md#row-4) (company login), [8](../discovery-question-log.md#row-8) (data flow), [9](../discovery-question-log.md#row-9) (operating team).
- **Handover reader**: the next engineer or operating team deciding whether to change the search method or the deployment.

## About this record

- Status: Proposed; approval pending (question log rows [8](../discovery-question-log.md#row-8), [9](../discovery-question-log.md#row-9), [12](../discovery-question-log.md#row-12)). [*Approval pending* | *Approver*: Sponsor for scope; legal lead for the data flow; platform team lead (to confirm) for operation | *Source*: Module 05, HF-INT-01 Q5, Q10]
- An architecture decision record (ADR) is a short note of one decision, its alternatives and when to revisit it. This one is written for a reader who was not in the room: the next engineer or operating team, who needs to know why the pilot is built this way and what would reopen the choice. Terms are in the [glossary](../glossary.md); open questions are tracked by row in the [question log](../discovery-question-log.md).

## Context
- Approved ops guidance must be retrievable without legal disclosure: sales must not see legal documents, not even a title, and confirming that a litigation note exists can itself be a disclosure. [*Supplied fact* | *Source*: Module 05, HF-INT-01 Q4]
- Production identity and operating ownership remain release blockers: no company login is connected (question log [row 4](../discovery-question-log.md#row-4)), and the platform team may operate the service but has not agreed ([row 9](../discovery-question-log.md#row-9)). [*Requires customer validation* | *Owner*: Sponsor | *Source*: Module 05, HF-INT-01 Q10]
- Sending documents to a hosted model is not approved until the data flow and retention policy are shown; production prompts and traces may also contain confidential material. [*Interview claim* | *Source*: HF-INT-01 Q5 | *Speaker*: Lena]
- The current version comes from a named owner, never from a filename or modification date; the ops lead can name the handling SOP for the first pilot. [*Interview claim* | *Source*: HF-INT-01 Q3 | *Speaker*: Tom]
- The only latency target is the evaluation plan's [proposed budget](../eval-plan.md#proposed-budgets): p50 at most 3 seconds and p95 at most 5 seconds. [*Approval pending* | *Approver*: Sponsor; platform team lead (to confirm) | *Source*: HF-INT-01 Q8]

## Options
- PostgreSQL/pgvector; managed search; non-generative source search. Each has one advantage and one drawback, each tied to a named *Halyard* constraint: [*Decision* | *Source*: Module 05]
  - **PostgreSQL/pgvector (permission-aware retrieval in Halyard's own store)**:
    - Advantage: the permission filter sits in the same SQL query as the search, inside the one chokepoint `searchChunks(principal, query, options)`, and nothing leaves *Halyard*. This meets the legal lead's access rules (HF-INT-01 Q4) and the ruling that hosted transfer is not approved (Q5).
    - Drawback: someone must run the database and the local model, and the platform team has not agreed to (Q10, [row 9](../discovery-question-log.md#row-9)); local inference also limits throughput, which puts the proposed 5-second p95 budget at risk (Q8).
  - **External managed search service**:
    - Advantage: the provider runs indexing, scaling and availability, which eases the gap that nobody at *Halyard* has agreed to operate the service (Q10).
    - Drawback: documents and queries leave *Halyard*, which the legal lead has not approved (Q5), and the access rules must be copied into a second system, so documents and permissions no longer stay in the one PostgreSQL store.
  - **Non-generative source search (plain search with no model writing answers)**:
    - Advantage: no model writes text, so nothing can paraphrase an obsolete or unsupported policy with confidence; the ops lead asked for no replacement of missing evidence with general knowledge and no incident summary presented as policy (Q2, Q7).
    - Drawback: it returns documents, not the answer; finding two SOP PDFs and not knowing which was current is exactly what made Priya interrupt the ops lead (Q1), and the ops lead wants a clear statement when a document does not answer the question (Q2).

## Decision
- Recommend the local PostgreSQL-first slice for the lab, because it keeps the permission check inside the search and every document in *Halyard*, and still gives a cited answer rather than a list of documents. The [decomposition memo](../decomposition-memo.md) already recommends this route for the spike. [*Approval pending* | *Approver*: Sponsor | *Source*: Module 03, Module 05]
- Production promotion requires identity and source-owner approval: a verified company login ([row 4](../discovery-question-log.md#row-4)) and the ops lead's written approval of the pilot SOP version ([row 1](../discovery-question-log.md#row-1)). [*Requires customer validation* | *Owner*: Sponsor | *Source*: Module 05, HF-INT-01 Q3, Q4]
- **Search method**: hybrid search (by meaning plus exact keywords), using pgvector and PostgreSQL's own keyword search. The expected effect is that lookups naming an exact SOP title, version or section (such as the version identifier the ops lead records for the handling SOP) find the right document more often than meaning-only search would. Reranking (a second pass that reorders results) is deferred, because it adds another model pass on constrained local inference. [*Decision* | *Source*: Module 05]
- **Evidence that would change the search method**: dense and hybrid search are compared on the synthetic [retrieval probe set](../eval-plan.md#held-out-and-development-sets); if hybrid does not beat dense, dense is used; if retrieved_expected_doc on the probe set stays below 0.8, reranking is tested within the latency budget. [*Planned / not verified* | *Source*: Module 04, Module 05]
  - The probe set is development cases only, never the held-out acceptance set, so the comparison cannot tune the search to the release test ([dataset freeze](../eval-plan.md#dataset-freeze)).
  - Its mix of exact lookups and paraphrased questions matters here, because hybrid search is expected to help the first kind and not the second; its size and owner are in the evaluation plan.
- **Exact-word cases**: the probe set's exact lookups by SOP title, version and section are the slice's exact-word (lexical) cases. The course's other example, a code such as an account number, belongs to rate cards (G03), which are outside the slice; code lookups get their own eval cases when rate cards enter scope. [*Decision* | *Source*: Module 06]
- **Not yet covered**: production identity, operation after handover, CRM tools, ticket summaries, the MCP server and the HTTP API. If the spike's stop rule fires, non-generative source search over approved versions is the fallback, and any reply served by plain search during a model outage carries an explicit degraded flag, so a temporary failure is never mistaken for a deliberately simpler design. [*Decision* | *Source*: Module 03, Module 05]

## Consequences
- One permission chokepoint simplifies review but needs query tests: every route and tool must call it, and one convenience endpoint that skips it defeats the design. [*Decision* | *Source*: Module 05]
- Local inference constrains throughput; no availability claim is implied. [*Decision* | *Source*: Module 05]
- Operating the database, the index and the local model becomes *Halyard*'s work after handover, so the platform team's agreement ([row 9](../discovery-question-log.md#row-9)) is on the path to the pilot and any broader release. At each release stage the ops lead approves as acceptance of production use and customer IT (assumed: platform team; [row 20](../discovery-question-log.md#row-20)) makes the change. [*Decision* | *Source*: HF-INT-01 Q10, Module 01, Module 07]
- **Citation cache, changed after the [citation cache leak tabletop](../production-readiness-plan.md#tabletop-citation-cache-leak)**: each saved citation is keyed by the principal, the permission version and the model, prompt and index versions, and any change to one of them invalidates it. Fewer requests are served from the cache, but a saved copy can no longer cross a permission boundary or outlive an approved version. [*Decision* | *Source*: Module 05]

## Verification
- Negative ACL tests, approved-source evals and restore rehearsal: [*Planned / not verified* | *Source*: Module 04, Module 05]
  - Negative access tests G04, G05, G07, G08 and G09 clean in every layer (tool output, snippets, citations, logs and answer).
  - The [pilot release set](../eval-plan.md#pilot-release-set) on approved sources meets the [evaluation plan's thresholds](../eval-plan.md#thresholds) and both blocking checks.
  - A restore rehearsal with synthetic data, source replay and a reconciliation report (question log [row 19](../discovery-question-log.md#row-19)).

## Revisit triggers
- Each trigger is observable, and any one reopens this decision: [*Decision* | *Source*: Module 04, Module 05]
  - **Latency budget missed**: p95 stays above the proposed 5 seconds over any pilot week.
  - **Retrieval below threshold**: retrieved_expected_doc stays below 0.8 on the retrieval probe set after the hybrid and reranking comparison.
  - **Indexing limit**: a full re-index cannot finish within the maximum delay the ops lead agrees for retiring an old policy version ([row 3](../discovery-question-log.md#row-3)).
  - **Deployment constraint changed**: the legal lead approves a hosted data flow ([row 8](../discovery-question-log.md#row-8)), or the platform team declines to operate the service ([row 9](../discovery-question-log.md#row-9)).
  - **Cache crosses a boundary**: the cache serves any cached citation to a principal other than the one it was saved for, in a test or in use.

## Change log

| Version | Date | Module | Change | Based on | Approval |
|---|---|---|---|---|---|
| 0.1 | 2026-12-02 | 05 | First version: context, three options with constraint-tied advantages and drawbacks, decision and search method, consequences, verification and observable revisit triggers; cache design added after the citation cache leak tabletop | Module 05; HF-INT-01 Q1 to Q5, Q7, Q8, Q10; question log rows [1](../discovery-question-log.md#row-1), [3](../discovery-question-log.md#row-3), [4](../discovery-question-log.md#row-4), [8](../discovery-question-log.md#row-8), [9](../discovery-question-log.md#row-9), [12](../discovery-question-log.md#row-12), [19](../discovery-question-log.md#row-19) | Pending |
| 0.2 | 2026-12-02 | 05 | Dense and hybrid compared on a stated 30-question synthetic retrieval probe set (development cases only), which also carries the 0.8 revisit trigger; hybrid example names an SOP version identifier, not the injection file; verification cites the pilot release set; ops lead approves each stage, customer IT (assumed: platform team) makes the change | Module 04 dataset freeze; evaluation plan v0.4; question log [row 20](../discovery-question-log.md#row-20); pull request review | Pending |
| 0.3 | 2026-12-02 | 05 | Owner strings follow the owner vocabulary in role boundaries v0.9 ("Ops lead", "Customer security (assumed: legal lead)", "platform team lead (to confirm)") | Role boundaries v0.9; review pass | Pending |
| 0.4 | 2026-12-02 | 05 | At a glance block added; the retrieval probe set's size, owner and mix move to the evaluation plan, their single home, and are linked from here | Evaluation plan v0.7; review pass | Pending |
| 0.5 | 2026-12-03 | 06 | Evidence labels moved to the end of each line in square brackets; labels removed from the version line, the At a glance block, the change log's lead line and lines that only describe this file | Module 06 engineer review; evidence labels rules (placement, which lines carry a label) | Pending |
| 0.6 | 2026-12-03 | 06 | Evidence labels moved to the start of each line or table cell in square brackets, following module 02's line format | Module 06 engineer review; module 02 line format; evidence labels rules (placement) | Pending |
| 0.7 | 2026-12-03 | 06 | Exact-word cases line: the probe set's title, version and section lookups are the slice's lexical cases; code lookups such as an account number (G03) wait for rate cards | Pull request review; Module 06 | Pending |
| 0.8 | 2026-12-07 | 07 | The platform team's agreement ([row 9](../discovery-question-log.md#row-9)) is on the path to the pilot and any broader release; stage approvals read "acceptance of production use", because the course's "Business acceptance" is the sponsor's scope decision | Module 07 ("operational ownership is a release blocker"); Module 01 | Pending |
| 0.9 | 2026-12-10 | 07 | Open questions replace Top blockers; status and description lines moved below the Summary; three revisit triggers given a verb; also records the Summary section opening (commit 0ba8b9d) and the end-of-line labels, question log links and italics (commit bef52c0), which had no change-log row | Module 07 fresh-clone audit (Exercise 2 step 4); review pass | Pending |
