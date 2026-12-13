# Forward Deployed Engineering in Practice (course repo)

Course portfolio: the embedded engineer, played by the course participant, works for **Halyard Freight** (fictional mid-sized freight forwarder), delivering **Ask Halyard** (assistant that answers sales & operations staff questions w/ the current, approved answer & its source, showing each person only what they may see). Output is Markdown documents, plus small helper scripts committed next to the evidence file that runs them or in `docs/checks/`; no application code.
- Deliverables: 01 `engagement-charter.md`, `role-boundaries.md`; 02 `discovery-canvas.md`, `discovery-question-log.md`; 03 `data-inventory.md`, `decomposition-memo.md`; 04 `eval-plan.md`; 05 `production-readiness-plan.md`, `adr/0001-permission-aware-policy-pilot.md`; 06 `demo-script.md`, `limitations-statement.md` (the scope response & decision note live in the exercise 2 evidence); 07 `handover-pack.md`, `runbook.md`, `expansion-recommendation.md` (the tabletop record lives in the exercise 1 evidence); plus 1 evidence file per exercise. On completion the engineer submits the repo URL.
- Tools: Git, a Markdown editor, a browser, gitleaks & Python for the check script. No npm, GPU, cloud subscription or paid model API.

## Naming & privacy
- Never name the repo owner in repo content; write "the embedded engineer" (never "FDE") in the third person, never "I/my/me". Exempt: git identity, the GitHub username in URLs, verbatim course text & published titles containing "FDE".
- Repo content covers only the Halyard engagement & the course's conventions: never reference personal note-taking tools, private notes or logs, chat decision numbers, or meetings & reviews held outside the course.

## Course compliance (every change, every module)
- Top priority: check every artefact, golden case, threshold, scoring rule, stop rule & release decision against the 3 worst failures (`docs/business-context.md` Goal); any 1 blocks release whatever the averages; a missing test, stop rule or owner is a flag.
- Every change follows the course text in `docs/sources/` (exercise steps, Done When, expected outcome, definitions such as "a charter is one page", evidence template, labels, commit & tag routine); check this before proposing a change & offer only options that pass.
- **Course over repo rules**: every module's requirements & criteria (exercise steps, Done When items, expected outcomes, definitions, evidence template, submission checks), ordered by module precedence, win over every rule in this file & in `.claude/rules/` (local assistant rules, not part of the portfolio); where a repo rule would breach a course criterion, follow the course, flag the repo rule to the engineer & fix the rule in the same commit.
- **Module precedence (confirmed course rule)**: where the active module's criteria contradict an earlier module's, the active module wins; otherwise earlier modules apply in descending order. Name the overridden rule & the overriding module in the evidence Observations.
- Flag to the engineer (never resolve silently), w/ assumptions & a recommendation:
  - <85% confidence in what the course means, or 2 passages in one module that disagree.
  - A contradiction w/ `docs/sources/`, the business context, the glossary, this file or an earlier module's committed artefacts.
  - A requested change that would fail a Done When item or expected outcome (name it).
- Never put content from modules not yet saved in `docs/sources/` into committed files.

## Reference files
- `docs/sources/NN-<module-folder>.md`: course text verbatim, Markdown structure restored, the engineer's style never applied; non-course notes marked as such; never quiz questions or answers. Gitignored; never linked from committed docs.
- `docs/evidence-labels.md`: the course's labels & usage rules, added as each module introduces them.
- `docs/business-context.md`: course-supplied Halyard facts, 1 per line, citing HF-BRIEF-01 or HF-INT-01 Qn; duplicates or contradictions go under "Open conflicts" & are flagged.
- `docs/glossary.md`: every key term & inline definition, verbatim; the criteria for later requests (a term used differently → flag). A redefined course term keeps both entries under "Terms with more than one meaning".
- Reference docs carry no module citations; each module's evidence lists every glossary & label change it made.

## Fact homes (single source of truth)
- Each kind of fact has 1 home; other files link to it & never restate the value:
  - Open unknowns: `docs/discovery-question-log.md`; cite "row N" & update every citing line in the commit that answers the row (`grep -n "row N"`).
  - People, roles, approvals & the owner vocabulary: `docs/role-boundaries.md`.
  - Sources, slice scope, indexing & test files: `docs/data-inventory.md`.
  - Golden cases, set version, denominators, thresholds, budgets & fixed user-facing wording (abstention, refusal, degraded): `docs/eval-plan.md`.
  - Blockers, gates, stage entry & exit (from module 05): `docs/production-readiness-plan.md`.
  - Architecture choices: `docs/adr/`. Halyard facts: `docs/business-context.md`.
- Exception: where a Done When item or the one-page rule requires a fact inside an earlier artefact, it stays there w/ a link to its home; the home wins on conflict.
- A restated value that has drifted from its home is a defect: fix it w/ a link in the commit that finds it.

## Cross-artefact integrity
- **Gates passable**: walk every threshold, stage exit & stop rule w/ a perfect system against the current scoring rules (blocked gold, not run, out of slice); if it cannot pass, flag it.
- **Cases in scope**: every golden case's required evidence is in a source the current slice indexes; otherwise the case is listed out of slice w/ its reason & the denominators exclude it.
- **Rules versus cases**: apply every blocking check, stop rule & freeze rule to every case it touches; resolve a conflict by rewording the rule or the case, never by an unnamed exception.
- **Owner vocabulary**: 1 canonical string per owner; first use per file is role then name where the course gives one ("ops lead, Tom Reyes"), then the short role; unknown people are "role (to confirm)".
- **Separation & load**: nobody approves their own work (Responsible ≠ Accountable). Anyone accountable for more than 4 readiness areas, or both setting & approving access, gets a risk line & a question log row (repo convention).
- **Term collisions**: a term the engineer uses w/ a second meaning gets a qualifier, e.g. "Source approval (access)", in the same commit.
- **References kept current**: any change to a file, claim, evidence, row, section, anchor or artefact updates every reference to it across the project in the same commit (grep the old name, anchor & value); the check script catches broken links & anchors, not stale wording.
- **Numbers**: each has a source or is labelled Assumption w/ an owner; each threshold & budget states in 1 line why this value, tied to a worst failure where one applies.

## Artefact content
- Labels: follow `docs/evidence-labels.md` (sentence case; every label carries `*Source*`, `No source` when none; 1 line = 1 labelled claim; 1 placement in every artefact & evidence Results answer: the label ends the line in square brackets, `- **Field**: Text. [*Label* | ... | *Source*: ...]`, or ends the table cell, so the subject comes first; moved in module 07; exception: the limitations statement's Label column holds each row's label without square brackets, because a label alone in its own cell would read as a label at the start of the cell). Only claims carry labels: lines about Halyard, its people, data, systems or approvals, or the engagement's plans, decisions, results or simulated numbers, plus applied course rules & mixed pointer-and-claim lines. Lines that only describe the document (version line, the Summary section's purpose, decision, status, open questions & handover reader lines, how-to-read, where terms are) carry none; a bullet is not always a claim. An artefact is "the document you would hand the client" (module 01): the files in the README review index, plus Results answers that have no artefact of their own (e.g. module 06's scope response & decision note). `*Source*` may be `Module NN`; supplied-vs-added origin goes in the evidence Results.
- **Summary**: every artefact opens w/ the version line, then a `## Summary` section of unindented, unlabelled bullets (the discovery canvas uses a bold `**Summary**` line & a bold `**About this canvas**` line instead of headings, because the module 02 Done When requires eight sections) (it summarises claims labelled where they live): purpose; decision needed, from whom & by when (the release stage it blocks, only where the readiness plan's staged release gives one; a date only if the course or a question log row gives one, else "no deadline has been agreed yet"); status; `**Open questions**:` question log rows by number, linked to the question log (links, not restated values); handover reader. Never add a "Changed in this version" line (the change log holds it) unless a module asks for it. The next team must be able to act from the file alone.
- "One page" (module 01 charter, module 02 canvas) means one file, since nothing is printed: core information stays inside it & never depends on another file; length isn't capped, but it opens w/ the Summary section & sponsor-irrelevant detail goes below it or links out.
- Nesting: artefact bullets are top level unless a course criterion defines the nesting (e.g. a field list the course nests); a grouping heading or shared label is not a reason to nest.
- Golden cases follow the glossary definition: all 6 parts plus the golden set version, never one exact answer string.
- Approvals: never claim one that was not given; record "approval pending". A fictitious title is fine; an invented approval, date or number is not.
- Evaluation is designed during discovery & runs throughout. Shrinking scope keeps the user outcome, narrows the workflow, never silently removes permission or leak tests, & tells the sponsor what was cut. Recommend a non-AI option (search, deterministic report, policy clean-up) when it solves the problem better.
- **Earlier-module revisions**: allowed for new course content that contradicts or supersedes a line, & for review fixes (a contradiction, an impossible gate, a broken reference, a wrong label, a value drifted from its home); cosmetic rewrites wait. Bump the version, add a change-log row ("Based on" names the module or "review pass") & record it in the active module's evidence; the earlier tag keeps the original.

## Artefact versioning (repo convention, not a course requirement)
- Covered: every module artefact (starting at 0.1) & `docs/business-context.md`; not evidence files, the glossary, evidence labels or `docs/sources/`.
- Version line under the H1 (`- v0.N, Draft`, unlabelled) & a final `## Change log`: the table only, w/ no lead line (never add one, or explain the 1-row-per-commit rule, unless a module asks for it); its columns are Version, Date, Module, Change, Based on & Approval (`Pending` until a real sign-off). The business context has no labels & no Module column.
- 1 row per commit that changes content, adding 1 to the minor number (0.9 → 0.10); the version line equals the latest row; below 1.0 while nothing is approved; editing the change log alone is not a version. Rows are added by hand in the same commit & checked against `git log --follow` before each tag; never rerun `docs/03-data-and-feasibility-assessment/add-change-logs.py` or the one-off label scripts `docs/06-demos-trade-offs-and-expectations/move-labels.py` & `labels-to-start.py`.
- The README status shows each artefact's current version, updated in the same commit as the bump.

## Security & data (public repo)
- Never commit secrets, tokens, `.env` files w/ real values, account identifiers or client code & data; use placeholders & `.env.example`. No token or credential appears even as a redacted sample.
- All companies, people & data are fictional; synthetic data uses `.example` domains & obviously fake identifiers.
- Every new cache, log, trace, index, export, tool or input source gets 1 labelled line: the permission check that covers it, whether anything leaves the approved environment, retention, who can read it, & that its text is data, never instructions. The readiness plan's access & data-flow rows list every such component.
- Secrets scan before every commit & before the tag: `gitleaks git --redact -v .` & `gitleaks dir --redact .`; the local pre-commit hook also runs `gitleaks git --pre-commit --staged --redact`. No CI (docs-only repo).

## Evidence files
- Path `docs/NN-module-folder/exercise-name.md`, copied from `docs/evidence-template.md`: a `# Exercise title` H1 & exactly 5 headings in order: `## Goal`, `## Steps taken`, `## Commands`, `## Results`, `## Observations`; "None" rather than a deleted section.
- Commands are real terminal commands; Results are real output (trimmed to the lines that matter), opening w/ the artefact versions the output was taken from; counts are re-run before the tag & any changed count is updated.
- Results map every Done When item the file covers to the artefact section (link) that meets it.
- Observations answers the exercise's own prompt first, in its own italic-prefixed bullet; then any item met partly or differently from its wording, w/ the course rule or module precedence applied, & any reasoning a reviewer would ask about. Where a decision rests on course wording, quote the short phrase, because `docs/sources/` is not published.
- Scripts, screenshots & diagrams an evidence file references are committed in the same commit, next to it or in `docs/checks/`.

## Repository, review & release
- Repo: public, `forward-deployed-engineering-in-practice`, default branch `main`. Only committed & pushed work is credited.
- Reviewer view: a reviewer checks out each `module-NN` tag & reads only the README index, evidence files & commit history; every Done When item must be findable from there.
- README: short course description & how to review. "Review index": 1 row per exercise (module, exercise, artefact link, evidence link, status w/ version, "Changes" link: module 01 to its tag tree, later modules to `compare/module-(NN-1)...module-NN`), plus the reference docs & any committed check script. Update it in the same commit as any added, renamed or status-changed document.
- **Module start**: save the course text to `docs/sources/`; draft glossary, label & business-context updates (applied as the first commit on the module branch); list every exercise step, Done When item & evidence rule, & every earlier-module artefact line the module may revise; test each Done When item word for word against the planned artefact (every row & column) & flag any the course's own design can't satisfy. Before the cards:
  - Run the pre-tag checklist items that apply to planned content: the 3 worst failures walked through every planned procedure, rollback & coverage proposal; gates passable; rules versus cases (incl. whether each cited case can run in the current golden set); owner & separation counts w/ the planned roles; a security line for every new component.
  - Compare every course-supplied owner, status & scope statement w/ the committed artefacts & list each conflict as a card naming the module precedence result; write "Contradictions: none" if none.
  - For each Done When item & evidence rule, state when it can first be shown (before push, after push, after merge, after tag) & flag any the tagged commit cannot contain.
- **Module routine** (never squash or rebase-merge: evidence cites commit IDs & the course needs 1+ commits per exercise):
  1. Branch `NN-module-folder` from `main` (= the previous module's tag).
  2. 1+ commits per exercise, each message starting `NN-module-folder:`; each updates its evidence file & adds a change-log row to every versioned file it changes.
  3. Pre-tag checks, fixes as new commits:
     - `python3 -I docs/checks/halyard_checks.py . --module NN --owner-name "$HALYARD_OWNER_NAME"`: 0 FAIL; paste the summary into the last exercise's Results.
     - Checklist: the 3 worst failures each have a test, stop rule & owner; gate walk-through; case scope (source, in slice, indexed, test file); rules versus cases; fact-home drift (grep each home fact across `docs/`); owner & separation counts; term collisions; first screen of each changed artefact shows the decision needed, from whom & by when; every claim in an artefact is labelled & no description line is (hand check; the script only checks label format); 2 random open rows actionable from the file alone; every new component has its security line; evidence counts recounted; each Done When item reachable from the README index at the tag.
     - Independent review: one reviewer w/ the course text, one w/ only the tag, README & evidence.
  4. Final evidence commit; `gh pr create`, merge & tag commands recorded before they run.
  5. Push the branch (only w/ the engineer's explicit permission, each time); open a pull request into `main` summarising each exercise, new artefact versions, earlier-module files changed, the Done When checklist & a compare link from the previous tag; third person.
  6. The engineer reviews "Files changed"; each fix is a new commit w/ evidence & change logs updated.
  7. On the engineer's "tag": `git switch main`; `git merge --ff-only NN-module-folder`; `git tag module-NN`; `git push origin main`; `git push origin module-NN`; confirm w/ `gh pr view --json state` (MERGED) & `git ls-remote --tags origin`. The pull request closes as merged through the push, never the merge button.

## Audience & writing conventions
- Write for a mid-level embedded engineer new to Halyard, joining for 12 weeks: context before detail; define terms on first use or link the glossary; split multi-point lines into sub-bullets.
- **Reader & purpose**: each artefact states at the top who reads it, how it is used & what it is for, & is written for that reader rather than as a list of facts.
- The reader doesn't know how AI assistants are built: explain technical uncertainty in plain language where it arises.
- The reader doesn't know Halyard's structure, processes, stack, security or roles: state each unknown where it arises as a `Requires customer validation` line (owner role & question log row) & log it in the question log w/ owner, evidence, date, decision & consequence if unanswered.
- British English (e.g. artefact, behaviour, organise, summarise); YYYY-MM-DD; no em dashes; no gendered pronouns unless the course gives that person's pronouns (use the role or "they").
- Sentence case wherever the engineer writes (headings, labels, attribute names, titles), plus proper nouns. Titled list items: bold for field, role or item names (`- **Sponsor**: ...`), italics for note-style prefixes (`- *Follow-up*: ...`), colon outside the markup. Exempt: verbatim course text, glossary terms, code blocks.
- **Names in italics**: in body text (bullets, paragraphs, table cells) write *Ask Halyard* (the project) & *Halyard* (the company) in italics, so the reader can tell the project from the company. Plain in headings, H1 titles, bold field names, labels, inline code, link targets & quoted text (verbatim quotes, presenter lines & user-facing fixed wording stay exactly as written).
- **Verb in every field line**: the text after a field name is a clause w/ a verb that says what the item does or is, e.g. `- [Engagement charter](...): defines scope, users, success measures and who approves what.`, never a bare noun list (`scope, users, success measures`). Table cells may stay short phrases, because the column header names what each cell holds; the Summary section's Status, Open questions and Handover reader lines may stay phrases, because they only describe the document.
- **Question log links**: every reference to a question log row links to its anchor, e.g. `[row 4](discovery-question-log.md#row-4)`, or `rows [1](...#row-1), [5](...#row-5)` for a list; each question log row's first cell carries `<a id="row-N"></a>N`. References to other tables' rows (data inventory, debt register, change log) stay plain.
- Markdown tables are allowed in repo files.
