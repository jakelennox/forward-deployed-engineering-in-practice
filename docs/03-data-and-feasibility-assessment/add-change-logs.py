"""Insert a version line under the H1 and append a change log to each artefact (repo artefact versioning convention).

One-off: run once on 2026-12-01 to build the change logs; do not rerun, because it would duplicate them.
"""
import sys
from pathlib import Path

ROOT = Path(sys.argv[1])
DATE = "2026-12-01"

M01 = "end"    # end-of-line label form
M02 = "start"  # start-of-line label form
REF = "none"   # reference doc, no labels, no module column

INTRO = ("Rebuilt from the git history: one row per commit that changed this file, oldest first. "
         "Versions stay below 1.0 while nothing is approved, and no version below is approved.")

DOCS = {
    "engagement-charter": (M01, [
        ("0.1", "2026-11-24", "01", "First draft: labelled charter lines, stakeholder tensions and the sponsor boundary challenge", "Module 01; HF-BRIEF-01"),
        ("0.2", "2026-11-24", "01", "Added the \"If delivery capacity halves\" section", "Module 01 capacity exercise"),
        ("0.3", "2026-11-26", "01", "Rewritten to the current module 01 starter: nine labelled lines and a measurable outcome with no invented number; later-module content removed", "Module 01"),
        ("0.4", "2026-11-26", "01", "Line titles formatted in bold", "Repo writing rules"),
        ("0.5", "2026-11-30", "02", "Revised from discovery: decision rights (a named owner confirms the current version; the legal lead sets the access and data-transfer boundary); outcome measured on matched tasks; evidence gate adds the legal boundary review; open assumption narrowed to the handling SOP; not-in-scope, escalation and first-user additions", "HF-BRIEF-01; HF-INT-01 Q1, Q3, Q4, Q5, Q7, Q8, Q9, Q11"),
        ("0.6", "2026-11-30", "02", "Customer security assumed to be the legal lead, with an independent check asked for", "HF-INT-01 Q4; question log row 5"),
        ("0.7", "2026-12-01", "03", "Gendered pronouns replaced with role names", "Repo writing rule: no gendered pronouns unless the course states them"),
    ]),
    "role-boundaries": (M01, [
        ("0.1", "2026-11-24", "01", "First draft: responsibility matrix for five activities, duties kept by customer security and operations, approvals register (all pending) and the capacity-halving decision", "Module 01"),
        ("0.2", "2026-11-24", "01", "Capacity reduction list expanded with the outcome link, cost, risk and ordering reason for each item", "Module 01 capacity exercise"),
        ("0.3", "2026-11-26", "01", "Reworked to the current module 01 text: responsible and accountable table, retained duties, tensions and capacity reduction, every line labelled", "Module 01"),
        ("0.4", "2026-11-26", "01", "Line titles formatted in bold", "Repo writing rules"),
        ("0.5", "2026-11-30", "02", "Brought to the module 02 label rules: duties split into labelled sub-lines; the legal lead sets the access boundary; post-handover owner not agreed; job titles in sentence case", "HF-INT-01 Q4, Q10; question log row 9"),
        ("0.6", "2026-11-30", "02", "Customer security assumed to be the legal lead; the operations lead named as Tom Reyes; independent check asked for", "HF-INT-01 Q4; Module 02 list of people; question log row 5"),
        ("0.7", "2026-12-01", "03", "Gendered pronouns replaced with role names", "Repo writing rule: no gendered pronouns unless the course states them"),
    ]),
    "discovery-canvas": (M02, [
        ("0.1", "2026-11-30", "02", "First version: eight labelled and sourced sections, scope recommendation paragraphs, first slice and exclusions", "HF-BRIEF-01; HF-INT-01; Module 02"),
        ("0.2", "2026-11-30", "02", "Re-analysis: success hypothesis relabelled; owners named per question log row; multi-point lines split into sub-bullets; scope paragraphs in plain sentences; legal lead assumed to be customer security", "HF-INT-01 Q4; question log rows 1 to 14"),
        ("0.3", "2026-12-01", "03", "Gendered pronouns replaced with role names; first slice unchanged by the decomposition memo", "Repo writing rule; decomposition memo"),
    ]),
    "discovery-question-log": (M02, [
        ("0.1", "2026-11-30", "02", "First version: rows 1 to 14 and the scope request response", "HF-BRIEF-01; HF-INT-01; Module 02"),
        ("0.2", "2026-11-30", "02", "Row 5 asks whether the legal lead is customer security and who checks that boundary independently; row 10 dates prefixed \"Proposed:\"", "HF-INT-01 Q4"),
        ("0.3", "2026-12-01", "03", "Rows 15 to 18 added for the data inventory's unknowns: CRM ownership, the ticket export, folder volumes and formats, the lakehouse's purpose", "Module 03; data inventory"),
        ("0.4", "2026-12-01", "03", "Introduction says the canvas summarises rows 1 to 14; row 17 also asks whether any file is more restricted than its folder; gendered pronouns replaced", "Pre-tag review; data inventory row 4"),
    ]),
    "data-inventory": (M02, [
        ("0.1", "2026-12-01", "03", "First version: 12 rows with all 13 fields, three findings, and the sample selection with blocker or risk verdicts", "Module 03; HF-BRIEF-01; HF-INT-01"),
        ("0.2", "2026-12-01", "03", "Four values that quote the interview relabelled Interview claim; row 4 points to question log row 17; gendered pronouns replaced", "Pre-tag review; evidence-labels rule: most cautious label"),
    ]),
    "decomposition-memo": (M02, [
        ("0.1", "2026-12-01", "03", "First version: eight headings, option scores, dependency graph, work packages, stop and continue rules, estimate and Friday demo decision", "Module 03; data inventory; HF-INT-01"),
        ("0.2", "2026-12-01", "03", "First page shortened: the blocker and risk register moved under Dependencies and owners", "Module 03: keep the first page short"),
        ("0.3", "2026-12-01", "03", "Clean-up shares only the SOP-approval blocker; work packages show who does the work and who approves; Friday items labelled Storyboard and Planned / not verified; fired risks point to the stop rules; page-text unknown linked to row 17; third person throughout", "Pre-tag review; Module 01 labels; Module 03 exercise 2 step 4"),
    ]),
    "business-context": (REF, [
        ("0.1", "2026-11-26", None, "First version: company, problem, request, goal, users, scope, intended design and decision rights", "Course text"),
        ("0.2", "2026-11-26", None, "Item titles formatted in bold", "Repo writing rules"),
        ("0.3", "2026-11-30", None, "Brief and interview facts added: people and groups, systems and sources, open conflicts", "HF-BRIEF-01; HF-INT-01"),
        ("0.4", "2026-11-30", None, "Course-module citations and references to later course material removed", "Repo rule for reference documents"),
        ("0.5", "2026-12-01", None, "Data estate added: client counts, lab access rules, CRM behaviour, injection sample, where data lives, source authority and file size limits", "Course text"),
        ("0.6", "2026-12-01", None, "Open conflicts reworded without module citations; gendered pronouns replaced", "Pre-tag review"),
    ]),
}


def version_line(form, version):
    text = f"**Version**: {version} draft, {DATE}; each change is listed in the [change log](#change-log)."
    if form == M01:
        return f"- {text} (*Decision* | *Source*: No source)"
    if form == M02:
        return f"- [*Decision* | *Source*: No source] {text}"
    return text


def change_log(form, rows):
    if form == M01:
        lead = f"- **How to read it**: {INTRO} (*Decision* | *Source*: No source)"
    elif form == M02:
        lead = f"- [*Decision* | *Source*: No source] {INTRO}"
    else:
        lead = INTRO
    if form == REF:
        head = "| Version | Date | Change | Based on | Approval |\n|---|---|---|---|---|"
        body = "\n".join(f"| {v} | {d} | {c} | {b} | Pending |" for v, d, _, c, b in rows)
    else:
        head = "| Version | Date | Module | Change | Based on | Approval |\n|---|---|---|---|---|---|"
        body = "\n".join(f"| {v} | {d} | {m} | {c} | {b} | Pending |" for v, d, m, c, b in rows)
    return f"\n## Change log\n\n{lead}\n\n{head}\n{body}\n"


for name, (form, rows) in DOCS.items():
    path = ROOT / "docs" / f"{name}.md"
    lines = path.read_text(encoding="utf-8").split("\n")
    assert lines[0].startswith("# ") and lines[1] == "", name
    current = rows[-1][0]
    lines[2:2] = [version_line(form, current), ""] if form != M01 else [version_line(form, current)]
    text = "\n".join(lines).rstrip("\n") + "\n" + change_log(form, rows)
    path.write_text(text, encoding="utf-8")
    print(f"{name}: v{current}, {len(rows)} rows")
