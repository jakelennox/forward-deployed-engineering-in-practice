# Forward Deployed Engineering in Practice (course repo)

Course portfolio: the learner acts as the embedded engineer for **Halyard Freight** (fictional mid-sized freight forwarder), delivering **Ask Halyard** (assistant that answers sales & operations staff questions w/ the current, approved answer & its source, showing each person only what they may see). Output is Markdown documents only; no application code.

## Naming
- Never name the repo owner in repo content. Refer to the creator/author/editor as "the engineer" or "the embedded engineer"; use "embedded engineer" in place of "FDE" in artefacts & evidence.
- Repo content covers only the hypothetical Halyard engagement & the course's conventions. Never reference the engineer's personal note-taking tools, private notes, or meetings & reviews held outside the course; keep that material outside the repo.
- Third person everywhere in repo docs (README, artefacts, evidence): "the embedded engineer", never "I/my/me".
- Exempt: git commit author/identity, the GitHub username in URLs, verbatim course text in `docs/sources/` & `docs/glossary.md`, published titles & quoted course text containing "FDE".

## Course compliance & flagging (every change, every module)
- Top priority: check every artefact, golden case, threshold, scoring rule, stop rule & release decision against the 3 worst failures (`docs/business-context.md` Goal) before anything else; any 1 blocks release whatever the averages; a gap (no test, stop rule or owner) → decision card.
- Every edit must follow all course conventions, rules & expectations in `docs/sources/` (exercise steps, "Done When", evidence template, labels, commit/tag routine).
- Flag to the engineer (don't silently resolve), each w/ assumptions & a recommendation:
  - <85% confident what the course means (ambiguous wording, vague generalisations, two passages within the same module that disagree; a disagreement between modules is settled by Module precedence below).
  - The course, an evidence file or a repo change contradicts anything already in `docs/sources/`, `docs/business-context.md`, `docs/glossary.md`, CLAUDE.md or committed artefacts from earlier modules.
  - A change the engineer requests would fail a module's expected outcome or "Done When" item; name the failing item.
- At the start of each module & before tagging: check every committed exercise of that module against its saved source text; report failures as flags.

## Module start routine (every module, in order)
- Kickoff needs only: the module's course text, the last decision number & the previous module's tag; everything else comes from this file & the local decision logs.
1. **Read first**: every `.claude/decisions/module-*.md` (rulings still in force) & the previous module's tag state (`main` must equal it); continue decision numbers from the latest log.
2. **Save the source**: course text verbatim to `docs/sources/NN-<module-folder>.md`, the folder name taken from the module's evidence paths; restore Markdown structure only (tables, headings, numbered steps); never save quiz questions or answers.
3. **Draft reference updates**: glossary terms (key terms & inline definitions), new or changed labels, new Halyard facts; flag every conflict w/ an earlier module as a decision card (precedence: active module first, then descending). Drafted only; applied as the first commit on the module branch.
4. **Start-of-module check**: list every exercise step, "Done When" item & evidence rule, then every earlier-module artefact (file & line) the module may revise.
5. **Literal Done When pass**: test each Done When item word for word against the planned artefact (every row, every column); a passage that disagrees w/ another in the same module, or a row the course's own design can't satisfy, is a decision card.
6. **Interview**: genuinely open questions as decision cards (max 6 per message); judgement-heavy columns or per-row choices go in 1 card as a rule set w/ the resulting row mapping, not 1 card per row.
7. **Gate**: no branch, edit to a committed file, commit or push until the cards are approved; then the fresh-session re-analysis (see Chat workflow), then the module routine (see Commits, tags & pushes) through to a pull request; the tag waits for the engineer's "tag".
- Local decision log `.claude/decisions/module-NN.md` (gitignored): created at step 1; records each card's outcome, auto-approved items, commits & the next decision number, so a fresh session can resume w/o the chat.
- Backup refs (`backup/*` branches & tags) hold earlier attempts: structural reference only; never copy invented titles, fixed dates, numbers or later-module content into committed files. Check a named backup ref exists (`git branch -a`, `git tag`) before relying on it.

## Review readiness (reviewer & 1-to-1 review)
- Assume a reviewer checks out each module tag & reads only the README index, evidence files & commit history: every Done When item must be findable from there w/o the chat.
- Each evidence file's Results maps every Done When item it covers to the artefact section (link) that meets it; any item met only partly, or met differently from its literal wording, is named in Observations w/ the reason & the course rule or module precedence applied.
- Each evidence file's Observations answers the exercise's specific Observations prompt first (e.g. "which threshold you trust least"), in its own italic-prefixed bullet.
- Before the tag: re-run the start-of-module check against the committed files; report gaps as decision cards; fixes are new commits.

## Engagement efficiency (discovery to handover)
- Carry each open unknown forward by question log row, never restate it: later artefacts cite the row, & a row's answer updates every citing line in one commit (find them w/ `grep -n "row N"`).
- Earlier-module artefacts are revised only where the active module supplies new course content that contradicts or supersedes a line; cosmetic rewrites wait for a review pass.
- Keep 1 owner vocabulary across artefacts (role, then name where the course gives one, e.g. "ops lead, Tom Reyes"; unnamed roles as role plus "(to confirm)").
- Every artefact names its handover reader: the next team must be able to act from the file alone (owner, open rows, approvals pending).

## Chat workflow (every module)
- **Reply style**: follow `# Dev Response Style` in `~/Dev/CLAUDE.md` (plain English, full sentences, a reason for each point); the rules below are this project's additions & apply in every module.
- **Validity check first**: before proposing any suggestion, change or decision option, confirm no module's text prohibits it or breaks its criteria (exercise steps, Done When, expected outcome, definitions such as "a charter is one page"). Offer only options that pass.
- **Module precedence (confirmed course rule)**: criteria may change from module to module. Where the active module's criteria contradict an earlier module's, the active module's criteria win; otherwise earlier modules still apply, checked in descending order (e.g. in module 02: 02 → 01). Use this to settle any doubt about which module's rule applies; it isn't a flag on its own, but name the earlier rule being overridden & the module that overrides it in the decision card or the evidence file's Observations.
- **Files**: every flag, decision or suggestion names the repo-relative file(s) it affects; 3+ files → the first 2 in order of first mention, then `(+N more)`.
- **Decision IDs**: number decisions continuously through the course chat & never reuse a number; restate any unanswered decision in full as `[Pending] Decision N`.
- **Decision cards** (decisions needing a reply):
  - Title: `**Decision N: <plain-English question>?**`
  - Next line: `*Problem*: <2 to 3 sentences, incl. the validity check result & the course rule or module passage the card rests on> | *Files*: <files>` (files always last)
  - 1 bullet per option: `- **Na (rec)**: <what Claude will do> | *Why*: ... | *Pros*: ... | *Cons*: ...` (only the labels that add information; `(rec)` inside the bold label); an option that would run 4+ lines puts each attribute on its own indented sub-bullet instead
  - 1 blank line between cards; max 6 cards per message, extras wait for the next message
  - "approved" from the engineer accepts every `(rec)`
- **Low stakes decisions**: listed after the cards under the header `**Low Stakes Decisions | Auto-Approved**`, as numbered cards: bold title, then `*Summary*: <the decision made> | *Pros*: ... | *Cons*: ... | *Files*: ...` (files always last). A decision left w/ only 1 option that passes the validity check goes here. The engineer can reverse any item by its number.
- **Reviews & challenges** (self-review, peer review, consistency passes): present every proposed artefact change as a decision card for approval before applying it.
- **Git commands**: Claude chooses the git commands for development, checks & listings (branching, staging, commit order, verification, merge, tag & push sequence) & lists them as low stakes auto-approved decisions, unless the engineer asks for something different. Pushes still need the engineer's permission (see Commits, tags & pushes).
- **Before implementing**: once every decision for the active module is made, & before implementing them, remind the engineer to rerun the analysis w/ the latest Claude environment instructions (CLAUDE.md files, rules, output style).
- **Module end**: when a module is complete (all exercises done & every Done When item met), ask the engineer whether they want a bullet summary of the module's main deviations from the original plan & the decisions made, each w/ a 1 to 2 sentence justification.

## Reference files
- `docs/sources/NN-module-folder-name.md`: each module's course text saved verbatim (wording unchanged; Markdown structure restored). Never apply the engineer's style preferences to it (sentence case, abbreviations, `&`, arrows, punctuation); mark any note that isn't course text as such. Add one per module when the engineer supplies it. Gitignored (local reference only, never published); never link to it from committed docs. Never save quiz questions or answers.
- `docs/evidence-labels.md`: the course's evidence labels (confidence level of each statement) & usage rules; add new or changed labels as each module introduces them, w/o module citations; flag conflicts. Every artefact line carries a label from the set allowed for that module, in the format that file sets.
- `docs/business-context.md`: append course-supplied facts about Halyard (company, people, systems, problem, scope), one line each, citing the brief or interview ID (HF-BRIEF-01, HF-INT-01 Qn) where one applies & no module citations. Duplicate or contradictory context → list under "Open conflicts" & flag; never merge silently.
- `docs/glossary.md`: append every key term & inline definition from each module, verbatim, w/o module citations. Use it as the criteria when checking later modules' questions & requests (a request using a term differently from its glossary meaning → flag). A redefined term keeps both entries & is flagged.

## Deliverables (course outcome)
- Documents: 01 `engagement-charter.md`, `role-boundaries.md`; 02 `discovery-canvas.md`, `discovery-question-log.md`; 03 `data-inventory.md`, `decomposition-memo.md`; 04 `eval-plan.md`; 05 `production-readiness-plan.md`, `adr/0001-permission-aware-policy-pilot.md`. Plus 1 evidence file per exercise.
- Module 01 (reworked 2026-11-26 to current course text; committed, tagged `module-01` & pushed 2026-11-26): `docs/engagement-charter.md`, `docs/role-boundaries.md`.
- Module 02 (committed, tagged `module-02` & pushed): `docs/discovery-canvas.md`, `docs/discovery-question-log.md`; charter & role boundaries revised.
- Module 03 (committed, tagged `module-03` & pushed 2026-12-01): `docs/data-inventory.md`, `docs/decomposition-memo.md`; question log rows 15 to 18 added; version lines & change logs added to every artefact & the business context.
- Module 04 (committed, tagged `module-04` & pushed 2026-12-01 after pull request review): `docs/eval-plan.md` (twenty golden cases w/ an evidence & scoring notes table, proposed G21 to G23, thresholds, scoring, dataset freeze, tabletop, release decision, baseline, budgets); charter, canvas & question log row 11 point to the thresholds; charter & canvas name the 3 worst failures.
- Module 05 (committed & pushed 2026-12-02 on branch `05-from-prototype-to-production`, pull request open; tag `module-05` waits for the engineer's "tag"): `docs/production-readiness-plan.md` (9-shortcut debt register, 13-row readiness table incl. degraded status, egress & change control, reliability & recovery proposals, 4-stage release, citation cache leak tabletop); `docs/adr/0001-permission-aware-policy-pilot.md`; question log row 19; engineering owner = the embedded engineer during the engagement, platform team lead (to confirm) after handover. Review revision 2026-12-02 (pull request review; not yet pushed): eval plan v0.4 (pilot release set of 16 in-slice cases, G01, G03, G16 & G19 not run outside slice; GS-0.1 draft label; proposed G24 cache case; alert thresholds), data inventory v0.3 (owner-named superseded SOP kept as labelled history for G12), question log v0.7 (rows 20 customer IT = platform team assumption, 21 headcount & volume), role boundaries v0.8, charter v0.9, canvas v0.5, readiness plan v0.3, ADR v0.2 (30-question retrieval probe set).
- On completion the engineer submits the repo URL.

## Repository rules (from course instructions)
- Repo: public, named `forward-deployed-engineering-in-practice`, default branch `main`. All course work lives here.
- README: short course description & how to review the project. Keep it accurate: reviewers clone, check out each module tag (`module-01` to `module-05`), read evidence files & follow the README index to each document. Only committed & pushed work is credited.
- README "Review index": 1 row per exercise w/ module, exercise name, link to its artefact, link to its evidence file & status; plus links to the reference docs (business context, glossary, evidence labels, evidence template). Update it in the same commit as any added, renamed or status-changed document; every committed artefact & evidence file must be reachable from it.
- Generated code, config & docs live in the repo, built up module by module.

## Evidence files
- Path: `docs/NN-module-name/exercise-name.md` (e.g. `docs/01-the-forward-deployed-engineer-role/map-role-boundaries.md`).
- Start each from a copy of `docs/evidence-template.md`.
- Exactly 5 headings, in this order: `## Goal`, `## Steps taken`, `## Commands`, `## Results`, `## Observations` (under a `# Exercise title` H1).
- Keep every heading even if short; write "None" rather than deleting a section.
- Commands: paste real commands copied from the terminal. Results: paste real output (trim long logs to the lines that matter); never describe output instead of showing it.
- Screenshots, code, scripts & diagrams referenced by an evidence file are committed next to it in the same commit.
- Reasoning a reviewer would ask about goes under Observations; explanations only count as evidence when written down.

## Commits, tags & pushes
- 1+ commits per exercise; every message starts with the module folder name, e.g. `01-the-forward-deployed-engineer-role: add engagement charter`.
- At the end of each module: tag the module's final commit `module-NN` (zero-padded, e.g. `module-01`) & push it: `git push origin module-NN`. Check w/ `git ls-remote --tags origin`.
- Workflow (`~/Dev/CLAUDE.md` rule: branch before committing on the default branch): commit on a branch named after the module folder; fast-forward `main` once the module is done; tag the commit on `main`.
- Module routine (from module 03; never squash or rebase-merge, because the evidence cites commit IDs & the course needs 1+ commits per exercise):
  1. Branch `NN-module-folder` from `main` (= the previous module's tag).
  2. 1+ commits per exercise; each updates its evidence file & adds a change-log row to every versioned file it changes.
  3. Pre-tag review; fixes as new commits.
  4. Final evidence commit: CLAUDE.md status; `gh pr create`, merge & tag commands recorded before they run.
  5. Push the branch; open a pull request into `main` whose description summarises each exercise, new artefact versions, earlier-module files changed, the Done When checklist & a compare link from the previous module's tag. Third person; no chat decision numbers or private notes.
  6. The engineer reviews "Files changed"; any fix is a new commit on the branch (evidence & change logs updated in the same commit).
  7. On the engineer's "tag": `git switch main`; `git merge --ff-only NN-module-folder`; `git tag module-NN`; `git push origin main`; `git push origin module-NN`; confirm w/ `gh pr view --json state` (MERGED) & `git ls-remote --tags origin`. The pull request closes as merged through the push, never the merge button.
- README review index "Changes" column links each module's comparison: module 01 to its tag tree, later modules to `compare/module-(NN-1)...module-NN`.
- Push only w/ the engineer's explicit permission each time.
- Secrets scan before every commit (`~/Dev/CLAUDE.md` rule): `gitleaks git --redact -v .` & `gitleaks dir --redact .`; the local `.git/hooks/pre-commit` hook also runs `gitleaks git --pre-commit --staged --redact`. No CI step (docs-only repo, no CI).

## Artefact versioning (repo convention, not a course requirement)
- Covered files: every module artefact (charter, role boundaries, canvas, question log, data inventory, decomposition memo, eval plan, readiness plan, ADR & each later module's artefacts, starting at 0.1) & `docs/business-context.md`. Not evidence files, the glossary, evidence labels or `docs/sources/`.
- Each carries a version line under the H1 (`**Version**: 0.N draft, YYYY-MM-DD; each change is listed in the [change log](#change-log).`, labelled in the file's own label form) & a `## Change log` section at the end: 1 labelled lead line, then a table with Version, Date, Module, Change, Based on (HF-BRIEF-01/HF-INT-01 exchanges, question log rows, course module or the rule applied) & Approval (always `Pending` until a real sign-off). The business context has no labels & no Module column (no module citations).
- 1 row per commit that changes the file's content; bump by 0.1 per row; the version line equals the latest row; stay below 1.0 while nothing is approved. Adding or editing the change log itself is not a new version.
- History before 2026-12-01 was rebuilt from `git log --follow` by the one-off `docs/03-data-and-feasibility-assessment/add-change-logs.py` (never rerun: it inserts sections & would duplicate them). New rows are added by hand in the same commit as the change; check them against `git log --follow` before each tag.
- README review index status shows each artefact's current version (& the business context's next to its link); update it in the same commit as the bump.
- Earlier-module artefacts revised in a later module: bump the version, add a row citing the source, record it in that module's evidence file; the earlier `module-NN` tag keeps the original.

## Secrets & data (public repo)
- Never commit secrets, tokens, `.env` files w/ real values, account identifiers, or client code/data. Use placeholders & `.env.example`.
- All company, people & data are fictional. A fictitious title is fine; an invented approval is not.

## Content rules (from course instructions)
- Labels: follow `docs/evidence-labels.md` (sentence case; every label carries `*Source*`, written `No source` when there is none; a "line" = one labelled claim; module 01 artefacts use the end-of-line `(Label | ...)` form, module 02 onwards the start-of-line `[Label | ...]` form); supplied-vs-added origin goes in the evidence file Results; label `*Source*` values may be `Module NN` (the course text a supplied fact comes from), but reference docs carry no module citations.
- Never put content from modules not yet saved in `docs/sources/` into committed files.
- Golden cases follow the glossary definition (`docs/glossary.md`): all 6 parts (principal, question, expected behaviour, required evidence, forbidden evidence, scoring notes) plus the golden set version, never one exact answer string.
- Approvals: never claim an approval that was not given; record "approval pending". Separate the person doing work (Responsible) from the person authorised to approve it (Accountable).
- "One page" (module 01 charter, module 02 canvas): read as one file, since nothing is printed. All of the artefact's core information stays inside that file so it can be searched & summarised in one place; length isn't capped. Supporting detail may link out, but the core answer never depends on another file.
- Evaluation is designed during discovery & runs throughout; never postpone it to launch.
- Shrinking scope (e.g. capacity halves): keep the user outcome, narrow the workflow, never silently remove permission/leak tests; tell the sponsor what was cut.
- Recommend a non-AI option (search, deterministic report, policy clean-up) when it solves the problem better.

## Environment & versions
- This course: Git, a Markdown editor & a browser (gitleaks as a repo habit). No npm, GPU, cloud subscription or paid model API.

## Audience for repo docs
- Write every file for a mid-level embedded engineer who has never heard of Halyard, joins for 12 weeks & must get up to speed fast: give context before detail, define terms on first use (or link `docs/glossary.md`), split multi-point lines into sub-bullets.
- The reader doesn't know how AI assistants (chatbots) are built: explain any technical uncertainty in plain language at the point it arises.
- The reader doesn't know Halyard's internal structure, processes, tech stack, security (permission levels, roles, users) or what each role does: question every such unknown rigorously; state it plainly where it arises as a line labelled `Requires customer validation` (owner role + question log row), & log the question itself in `docs/discovery-question-log.md` w/ owner, evidence, date, decision & consequence if unanswered.

## Writing conventions for repo docs
- British English; YYYY-MM-DD; no em dashes.
- No gendered pronouns (he, she, his, her) for any person unless that individual's pronouns are explicitly given in the course text; use the role name (e.g. "the ops lead", "the legal lead's rules") or "they". Applies to every committed file, including evidence files.
- Sentence case everywhere the engineer writes (headings, labels, attribute names, list titles, exercise titles): only the first word's first letter capitalised, plus proper nouns (Halyard, Ask Halyard, the course name). Exempt: verbatim course text & glossary terms.
- Bullet or numbered item w/ a title before a colon: format the title, colon outside the markup. Bold for field, role or item names (`- **Sponsor**: ...`, `1. **Polish**: ...`, `**Reply**: ...`); italics for note-style prefixes in Observations or asides (`- *Follow-up*: ...`, `- *Least sure line*: ...`). Exempt: verbatim course text, code blocks.
- Markdown tables are allowed in repo artefacts (responsibility matrices, registers); the no-tables rule applies to chat replies only.
