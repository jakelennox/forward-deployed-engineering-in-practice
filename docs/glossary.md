# Glossary

Key terms defined by the course, copied verbatim from the course text saved locally in `docs/sources/` (gitignored). Later modules' questions and requests are checked against these meanings. When a module redefines a term, both definitions stay and the conflict is flagged for the engineer to resolve.

## Key terms

| Term | Meaning |
|---|---|
| Model (LLM) | Software that writes text by predicting likely next words. It knows nothing about Halyard unless it is given the text |
| Retrieval | Searching approved documents for passages related to the question before the model answers. Often called RAG, retrieval-augmented generation |
| Grounded answer | An answer in which every claim is supported by a retrieved passage |
| Citation | A pointer to the document and page or cell, so a person can check |
| Abstain | Say "I cannot answer from the sources you can access" instead of guessing |
| Hallucination | A confident answer that no source supports |
| Permission-aware | The search returns only documents the asking user may see |
| Eval | A repeatable set of test questions with expected behaviour, scored as pass rates |
| SOP | Standard operating procedure, the approved way to do a task |
| CRM | The customer records system (accounts, contacts, shipments, opportunities) |
| Demurrage | A fee charged when cargo stays at a port beyond the free period |
| Rate card | The price list that applies to an account or region |
| Hosted model | A model run by an outside provider, so text leaves the company |
| Egress | Data leaving the company's environment |
| Data residency | Which country the data must stay in |
| SLO | Service-level objective, an agreed target such as response time |
| MCP server | A second way in (Model Context Protocol) that lets AI tools call the same assistant |
| Fine-tune | Train a model further on examples to change its style or behaviour. It is not how a model learns current policy |
| Estate | All the customer's data sources taken together |
| ACL | Access control list, the record of who may read what |
| Principal | The identity making a request, a person or a program |
| Fail closed | When unsure who is asking, return nothing |
| Ingestion | Copying source data into the assistant's own store |
| Prompt injection | Text inside a document that tries to give the assistant orders |
| Timebox (spike) | A short fixed-length experiment to answer one question |
| Decomposition memo | A short memo that breaks a large request into small, approvable pieces of work |
| Blocker | Prevents the next release decision now |
| Risk | Might happen; has likelihood, impact, mitigation and a trigger |
| Tool routing | The assistant choosing the right tool (document search or shipment lookup) for the request |
| Leak | Forbidden content or metadata (title, path, snippet) appearing anywhere |
| Eligible case | A case that a given metric applies to |
| LLM judge | A model used to help score answers; it can be wrong |
| Gold | The approved expected answer for a case |
| Blocked gold | No owner has confirmed the expected answer yet, so the case cannot be scored |
| Source locator | Document plus page, or sheet plus cell |
| p50 / p95 latency | Typical response time, and the time the slowest 5% exceed |
| Token | The unit of text that models process and charge by |
| Prototype debt | A shortcut that was fine for an experiment and unsafe for real use |
| Trust boundary | A line where requests or data pass between something you control and something you do not |
| Chokepoint | The single place every search passes through, so one check protects everything |
| Cache | Saved copies of earlier results kept for speed |
| Observability | The signals that show how the service behaves |
| Redact | Remove personal or confidential text before storing or sharing |
| ADR | Architecture decision record, a short note of a decision, its alternatives and when to revisit it |
| Dense, hybrid and reranked search | Search by meaning; by meaning plus exact keywords; and a second pass that reorders results |
| Shadow evaluation | Running the assistant on real questions without showing users its answers |
| Rollback | Returning to the last known good configuration |
| Storyboard | A mock-up of a screen or response |
| Tabletop | A walk-through on paper with simulated numbers |
| Recorded fallback | An earlier captured result shown with its date and version, never presented as live |
| Degraded | The service is running with a part unavailable and says so |
| Trade-off | A choice with options, consequences and a revisit trigger |
| Revisit trigger | The event that reopens a decision |
| Local inference | Running the model on your own machine instead of sending text to a provider |
| Throughput | How many requests can be served in a given time |
| Lexical search | Matching exact words or codes |
| Limitation | A stated constraint with user impact, mitigation, owner and removal condition |
| Handover | The receiving team can operate the service and knows what it is accepting |
| Runbook | Step-by-step actions for an operator when something goes wrong |
| Duty role | Whoever is on call, named as a role with a backup |
| Containment | Stopping harm from spreading before fixing the cause |
| Quarantine | Isolating suspect source or index data |
| Cache invalidation | Discarding saved results so stale or unsafe copies are not served |
| Connector checkpoint | The bookmark recording how far a source copy got |
| Queue backlog | Work arriving faster than it is processed |
| Model regression | Behaviour getting worse after a change |
| Eval manifest | The record of which eval set and versions produced a result |

## Terms defined in the course text

| Term | Meaning |
|---|---|
| Forward deployed engineer (FDE) | A software engineer who embeds with a customer, on-site, remotely or inside the customer's cloud/VPC (the customer's private cloud network), and owns a system end to end: scoping it, writing production code and keeping it running |
| VPC | The customer's private cloud network |
| Charter | One page that says what the engagement is for, what it excludes and who decides |
| Decision rights | Who may approve what |
| Evidence gate | What must be shown before release |
| SME | A subject-matter expert |
| Artefact | The document you would hand the client, such as docs/engagement-charter.md |
| Evidence file | A short note per exercise. It tells the reviewer what you did and links to the artefact. It does not repeat it |
| Responsible | Does the work |
| Accountable | Approves |
| North star | the full product the sponsor imagines |
| First slice | the smallest useful workflow to build and prove first |
| Matched tasks | the same kinds of lookup, timed by the same rules, with someone reviewing whether each answer was correct, across a representative sample of users |
| Canvas | one page that gathers what you know and how you know it |
| Bronze | Raw copy, with where it came from |
| Silver | Cleaned and checked |
| Gold | Shaped for defined reports and analytical questions |
| Profile-only | describe it, do not ingest it |
| Cursor pagination | Records arrive a page at a time; a bookmark says where to resume |
| Soft deletions | A record is marked deleted, not removed |
| Short-lived read-only client-credentials token | A temporary password for a program, read access only |
| Golden case | A versioned test record with a principal, question, expected behaviour, required evidence, forbidden evidence and scoring notes. It is not necessarily one exact answer string |
| Canonical identity | the same content stored twice counts as one source |
| Mutation | changing data; the assistant is read-only |
| Denominator | the number of cases the metric applies to |
| Test leakage | If you adjust the prompt again and again until every acceptance case passes, you have test leakage |
| Outcome (measure) | Did the business get the benefit? |
| Behaviour (measure) | Did the assistant do the right thing? |
| System (measure) | Is the service healthy and affordable? |
| SSO | single sign-on, the company login |
| Non-generative source-search interface | plain search with no model writing answers |
| Durable state and bounded retries | Work survives a restart; failures retry a limited number of times |
| Idempotency | Doing a step twice gives the same result as once |
| Dead-letter handling | Jobs that keep failing are set aside |
| Reconciliation | Counts match between source and store |
| Deletion and revocation | Removed files and removed access take effect everywhere |
| Timeouts and size limits | Nothing waits for ever or accepts unlimited input |
| Degraded status | Honest reporting when a part is down |
| Backpressure | Callers wait when the system is full |
| Recovery time objective | How quickly service returns |
| Recovery point objective | How much data loss is acceptable |
| Restore rehearsal | Actually restoring from backup |
| `searchChunks` | The course's name (module 05) for the one search function, `searchChunks(principal, query, options)`, that every route and tool must use; its permission filter sits in the same SQL query as the search, so forbidden passages are never returned. The engagement did not choose the name |

## Terms with more than one meaning

The course defines these terms twice. Both definitions stay above; documents say which meaning they use.

- **Gold**: the lakehouse layer "Shaped for defined reports and analytical questions", and "The approved expected answer for a case" in the evaluation plan. The evaluation plan writes "gold (approved expected answer)"; the data inventory uses gold only as a lakehouse layer, next to bronze and silver.
- **Reopen**: the course's revisit trigger is "The event that reopens a decision"; the runbook's reopen decision is about the service: letting it answer users again after it was switched off to contain an incident. The runbook and the handover pack use only the second meaning

## Adjacent roles

| Role | Typical centre of gravity | Example |
|---|---|---|
| Solutions Engineer | Configures an existing product | Demonstrates a vendor's connector and access model |
| Sales Engineer | Wins technical confidence before production hand-off | Runs a proof of concept for a buying decision |
| ML Engineer | Builds platform-side model and ML infrastructure | Maintains training and serving infrastructure |
| Product Engineer | Builds one-to-many product capabilities | Implements shared search features for many tenants |
| FDE | Embedded, end-to-end customer outcome | Discovers the workflow, ships permission-aware retrieval and arranges operations |

## Evidence labels

Kept in [evidence-labels.md](evidence-labels.md).
