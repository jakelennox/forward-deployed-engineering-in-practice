# Glossary

Key terms defined by the course, copied verbatim from the course text saved locally in `docs/sources/` (gitignored). Later modules' questions and requests are checked against these meanings. When a module redefines a term, both definitions stay and the conflict is flagged for the engineer to resolve.

## Key terms (Module 01)

| Term | Meaning | Source |
|---|---|---|
| Model (LLM) | Software that writes text by predicting likely next words. It knows nothing about Halyard unless it is given the text | Module 01, Key Terms |
| Retrieval | Searching approved documents for passages related to the question before the model answers. Often called RAG, retrieval-augmented generation | Module 01, Key Terms |
| Grounded answer | An answer in which every claim is supported by a retrieved passage | Module 01, Key Terms |
| Citation | A pointer to the document and page or cell, so a person can check | Module 01, Key Terms |
| Abstain | Say "I cannot answer from the sources you can access" instead of guessing | Module 01, Key Terms |
| Hallucination | A confident answer that no source supports | Module 01, Key Terms |
| Permission-aware | The search returns only documents the asking user may see | Module 01, Key Terms |
| Eval | A repeatable set of test questions with expected behaviour, scored as pass rates | Module 01, Key Terms |

## Terms defined in the module text (Module 01)

| Term | Meaning | Source |
|---|---|---|
| Forward deployed engineer (FDE) | A software engineer who embeds with a customer, on-site, remotely or inside the customer's cloud/VPC (the customer's private cloud network), and owns a system end to end: scoping it, writing production code and keeping it running | Module 01, Definition |
| VPC | The customer's private cloud network | Module 01, Definition |
| Charter | One page that says what the engagement is for, what it excludes and who decides | Module 01, Exercise 1 |
| Decision rights | Who may approve what | Module 01, Exercise 1 |
| Evidence gate | What must be shown before release | Module 01, Exercise 1 |
| SME | A subject-matter expert | Module 01, Exercise 1 |
| Artefact | The document you would hand the client, such as docs/engagement-charter.md | Module 01, Repository Map |
| Evidence file | A short note per exercise. It tells the reviewer what you did and links to the artefact. It does not repeat it | Module 01, Repository Map |
| Responsible | Does the work | Module 01, Exercise 2 table header |
| Accountable | Approves | Module 01, Exercise 2 table header |

## Adjacent roles (Module 01)

| Role | Typical centre of gravity | Example |
|---|---|---|
| Solutions Engineer | Configures an existing product | Demonstrates a vendor's connector and access model |
| Sales Engineer | Wins technical confidence before production hand-off | Runs a proof of concept for a buying decision |
| ML Engineer | Builds platform-side model and ML infrastructure | Maintains training and serving infrastructure |
| Product Engineer | Builds one-to-many product capabilities | Implements shared search features for many tenants |
| FDE | Embedded, end-to-end customer outcome | Discovers the workflow, ships permission-aware retrieval and arranges operations |

## Key terms (Module 02)

| Term | Meaning | Source |
|---|---|---|
| SOP | Standard operating procedure, the approved way to do a task | Module 02, Key Terms |
| CRM | The customer records system (accounts, contacts, shipments, opportunities) | Module 02, Key Terms |
| Demurrage | A fee charged when cargo stays at a port beyond the free period | Module 02, Key Terms |
| Rate card | The price list that applies to an account or region | Module 02, Key Terms |
| Hosted model | A model run by an outside provider, so text leaves the company | Module 02, Key Terms |
| Egress | Data leaving the company's environment | Module 02, Key Terms |
| Data residency | Which country the data must stay in | Module 02, Key Terms |
| SLO | Service-level objective, an agreed target such as response time | Module 02, Key Terms |
| MCP server | A second way in (Model Context Protocol) that lets AI tools call the same assistant | Module 02, Key Terms |
| Fine-tune | Train a model further on examples to change its style or behaviour. It is not how a model learns current policy | Module 02, Key Terms |

## Terms defined in the module text (Module 02)

| Term | Meaning | Source |
|---|---|---|
| North star | the full product the sponsor imagines | Module 02, HF-BRIEF-01 |
| First slice | the smallest useful workflow to build and prove first | Module 02, HF-BRIEF-01 |
| Matched tasks | the same kinds of lookup, timed by the same rules, with someone reviewing whether each answer was correct, across a representative sample of users | Module 02, Separate What Was Said from What Was Measured |
| Canvas | one page that gathers what you know and how you know it | Module 02, Build a Discovery Canvas |

## Evidence labels

Kept in [evidence-labels.md](evidence-labels.md).
