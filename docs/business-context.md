# Halyard Freight business context

Supplied facts about the fictional client, collected from the course text saved locally in `docs/sources/` (gitignored). Each line cites its module. Only course-supplied context goes here; the engineer's own assumptions stay in the artefacts that make them. Duplicate or contradictory context is listed under [Open conflicts](#open-conflicts) for the engineer to resolve, not silently merged.

## Company
- Halyard Freight is a fictional mid-sized freight forwarder. (Module 01)
- The client, people and numbers are invented. (Module 01)
- About 600 staff, with offices in Rotterdam, Felixstowe and Singapore. (Module 02, HF-BRIEF-01)

## Problem
- Halyard's guidance is spread across shared folders, a customer records system and old support tickets. (Module 01)
- Staff find several versions of the same policy and cannot tell which is current, so they interrupt a colleague to ask. (Module 01)
- Sales, ops, legal and finance keep guidance across a shared drive, CRM records and historical support tickets; staff often ask colleagues which version is authoritative. (Module 02, HF-BRIEF-01)
- The estate is expected to hold duplicate files (identical bytes), superseded versions and sensitive legal documents; rates and contractual terms can have financial consequences. (Module 02, HF-BRIEF-01)

## Request
- The sponsor has asked for Ask Halyard, an assistant that answers staff questions. (Module 01)
- The sponsor proposes a permission-aware assistant for sales and ops with grounded citations, an HTTP API and an MCP server; a later workstream could fine-tune a small model to summarise support tickets. This is a north star (the full product the sponsor imagines), not the first slice (the smallest useful workflow to build and prove first). (Module 02, HF-BRIEF-01)
- The sponsor wants something demonstrable quickly but has not approved a production date, budget or service-level objective. (Module 02, HF-BRIEF-01)

## Goal
- A member of Halyard's sales or operations staff asks a question and gets the current, approved answer, with its source, without seeing anything they are not allowed to see. (Module 01)
- **Current and approved**: the answer comes from the version a named owner has approved. (Module 01)
- **With its source**: every answer shows the document and page it came from. (Module 01)
- **Only what they may see**: sales staff never see legal documents, not even a title. (Module 01)
- **Honest when it cannot answer**: it says "I cannot answer from your sources" instead of guessing. (Module 01)

## Users
- Sales and operations staff. (Module 01)

## Scope
- **Out of scope**: the first release answers questions and changes nothing. It gives no legal advice and takes no action on shipments. (Module 01)
- The engineer does not build Ask Halyard; the course produces documents that take it from a vague request to a plan a customer could approve, release safely and hand to another team. (Module 01)
- **Out of scope for the first concept**: changing shipments, sending external messages on its own, legal advice and automated compensation decisions. (Module 02, HF-BRIEF-01)

## People and groups (Module 02, Who's Who)
- **Priya Nair**: sales/ops coordinator, in both teams; daily user and source of the lookup example. (Module 02)
- **Tom Reyes**: ops lead; can name the approved handling SOP for the pilot. (Module 02)
- **Lena Vogel**: legal lead; sets the access and data-transfer boundary. (Module 02)
- **Sponsor**: operations sponsor, not yet named; approves scope and wants a quick demonstration. (Module 02)
- **Platform team**: possible future operators; have not agreed to run the service. (Module 02)
- **Ana Silva**: sales; test user from module 03 onwards; must never see legal content. (Module 02)
- **Omar Haddad**: finance; test user in module 04. (Module 02)

## Systems and sources (Module 02)
- **Proposed sources**: read-only CRM entities (accounts, contacts, shipments, opportunities); team folders under `lab/shared-drive/` holding contracts, SOPs, incident reports, spreadsheet rate cards and policies; historical support tickets in `lab/tickets.jsonl`. The `lab/` paths belong to later academy courses and are not available in this course. (Module 02, HF-BRIEF-01)
- **Unconfirmed**: production identity, network location, retention, data residency and egress restrictions. (Module 02, HF-BRIEF-01)
- **Data rules**: source owners must approve any real-data sampling; the lab uses generated data only. (Module 02, HF-BRIEF-01)

## How Ask Halyard works (intended design)
- The system knows who is asking and searches only the documents that person may see. (Module 01)
- **Passages found**: a model writes an answer from those passages only and lists its sources. (Module 01)
- **Nothing found**: it abstains and points to an owner. (Module 01)
- **Search unavailable**: degraded mode; it says so and offers a human fallback. (Module 01)

## Decision rights stated by the course
- Customer security approves source access. (Module 01)
- The operations lead accepts production use. (Module 01)
- The embedded engineer's part is to prove that the access rules are enforced on every search. (Module 01)

## Open conflicts

- **Who sets the access rules**: module 01 says customer security approves source access; module 02 says the legal lead sets the access and data-transfer boundary. Both are kept. The charter reads them as 2 jobs (legal sets the rules, customer security grants and enforces access within them) until Halyard confirms. (Module 01; Module 02, HF-INT-01 Q4)
- **No named security role**: module 01 names "customer security" as a decision-maker, but no course source names a security person, team or title, and module 02's Who's Who lists none. (Module 01; Module 02)
