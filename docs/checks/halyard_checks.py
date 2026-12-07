#!/usr/bin/env python3
"""Pre-commit / pre-tag consistency checks for the Ask Halyard course repo.

Usage:  python3 -I halyard_checks.py <repo-root> [--module NN] [--owner-name "Full Name"]

Read-only. Prints FAIL / WARN lines and a summary; exit code 1 if any FAIL.
Pass the repo owner's name through an environment variable, never in a
committed file:  --owner-name "$HALYARD_OWNER_NAME"
"""
import re
import sys
from pathlib import Path

ARTEFACTS = [
    "engagement-charter.md", "role-boundaries.md", "discovery-canvas.md",
    "discovery-question-log.md", "data-inventory.md", "decomposition-memo.md",
    "eval-plan.md", "production-readiness-plan.md", "demo-script.md",
    "limitations-statement.md", "handover-pack.md", "runbook.md",
    "expansion-recommendation.md",
]
LABELS = []  # read from docs/evidence-labels.md at run time, so it never drifts

fails, warns = [], []


def fail(msg): fails.append(msg)
def warn(msg): warns.append(msg)


def strip_fences(text):
    return re.sub(r"(?ms)^(```|~~~).*?^\1", "", text)


def strip_code(text):
    """Remove fenced code blocks and inline code so prose checks ignore them."""
    return re.sub(r"`[^`\n]*`", "", strip_fences(text))


def slug(heading):
    h = heading.strip().lower().replace("`", "")
    h = re.sub(r"[^\w\- ]", "", h)
    return h.replace(" ", "-")


def anchors(path):
    return {slug(m.group(1)) for m in
            re.finditer(r"(?m)^#{1,6}\s+(.*)$", strip_fences(path.read_text()))}


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__); sys.exit(2)
    root = Path(args[0]).resolve()
    module = int(args[args.index("--module") + 1]) if "--module" in args else 99
    owner = args[args.index("--owner-name") + 1] if "--owner-name" in args else None
    docs = root / "docs"
    LABELS.extend(re.findall(r"(?m)^\| ([A-Z][a-z /]+?) \| [A-Z].*\| Module \d\d \|$",
                             (docs / "evidence-labels.md").read_text()))
    if not LABELS:
        fail("evidence-labels.md: could not read the label table")
    arts = [docs / a for a in ARTEFACTS if (docs / a).exists()]
    arts += sorted((docs / "adr").glob("*.md")) if (docs / "adr").exists() else []
    all_md = [root / "README.md"] + sorted(docs.rglob("*.md"))
    all_md = [p for p in all_md if "sources" not in p.parts]
    readme = (root / "README.md").read_text()

    # 1. Version line == latest change-log row; README status == version
    for p in arts + [docs / "business-context.md"]:
        t = p.read_text()
        v = re.search(r"\*\*Version\*\*: (0\.\d+)", t)
        rows = re.findall(r"(?m)^\| (0\.\d+) \| \d{4}-\d{2}-\d{2}", t)
        if not v:
            fail(f"{p.relative_to(root)}: no version line"); continue
        if not rows or rows[-1] != v.group(1):
            fail(f"{p.relative_to(root)}: version {v.group(1)} != last change-log row {rows[-1] if rows else 'none'}")
        vdate = re.search(r"\*\*Version\*\*: 0\.\d+ draft, (\d{4}-\d{2}-\d{2})", t)
        dates = re.findall(r"(?m)^\| 0\.\d+ \| (\d{4}-\d{2}-\d{2})", t)
        if vdate and dates and vdate.group(1) != dates[-1]:
            fail(f"{p.relative_to(root)}: version date {vdate.group(1)} != last change-log date {dates[-1]}")
        key = lambda r: tuple(int(x) for x in r.split("."))  # 0.10 follows 0.9
        if rows != sorted(rows, key=key):
            fail(f"{p.relative_to(root)}: change-log rows out of order")
        rel = str(p.relative_to(root))
        line = next((l for l in readme.splitlines() if rel in l and "v0." in l), None)
        if line and not re.search(rf"v{re.escape(v.group(1))}(?!\d)", line):
            fail(f"README: status for {rel} does not show v{v.group(1)}")

    # 2. Relative links and anchors resolve (code blocks ignored)
    for p in all_md:
        for m in re.finditer(r"\]\(([^)\s]+)\)", strip_code(p.read_text())):
            target = m.group(1)
            if re.match(r"(https?|mailto):", target):
                continue
            path_part, _, frag = target.partition("#")
            dest = (p.parent / path_part).resolve() if path_part else p
            if not dest.exists():
                fail(f"{p.relative_to(root)}: broken link -> {target}"); continue
            if frag and dest.suffix == ".md" and frag not in anchors(dest):
                fail(f"{p.relative_to(root)}: missing anchor -> {target}")

    # 3. Question-log rows and golden-case IDs referenced actually exist
    qlog = (docs / "discovery-question-log.md").read_text()
    max_row = max(int(r) for r in re.findall(r"(?m)^\| (\d+) \|", qlog))
    evalp = docs / "eval-plan.md"
    cases = set(re.findall(r"(?m)^\| (G\d\d) \|", evalp.read_text())) if evalp.exists() else set()
    for p in all_md:
        t = strip_code(p.read_text())
        for r in re.findall(r"\brows? (\d+)(?:\s*(?:to|and|,)\s*(\d+))?", t):
            for n in filter(None, r):
                if int(n) > max_row:
                    fail(f"{p.relative_to(root)}: cites question log row {n}; log ends at {max_row}")
        if cases:
            for g in set(re.findall(r"\bG\d\d\b", t)) - cases:
                fail(f"{p.relative_to(root)}: cites {g}, not defined in eval-plan.md")

    # 4. Writing rules: em dash, gendered pronouns, first person, private notes
    pron = re.compile(r"\b(he|she|his|her|hers|him|himself|herself)\b", re.I)
    first = re.compile(r"(?<![\"'])\b(I|my|me)\b(?![\"'])")
    private = re.compile(r"Decision \d+[a-z]?\b|\.claude/|decision log", re.I)
    for p in all_md:
        for i, line in enumerate(strip_code(p.read_text()).splitlines(), 1):
            where = f"{p.relative_to(root)}:{i}"
            if "\u2014" in line: fail(f"{where}: em dash")
            if pron.search(line): warn(f"{where}: gendered pronoun '{pron.search(line).group(0)}'")
            if first.search(line) and "evidence-template" not in p.name:
                warn(f"{where}: first person '{first.search(line).group(0)}' (fine only inside a quote)")
            if private.search(line): fail(f"{where}: private note reference '{private.search(line).group(0)}'")
            prose = re.sub(r"https?://\S+", "", line)  # the GitHub username in URLs is exempt
            if owner and owner.lower() in prose.lower(): fail(f"{where}: repo owner named")

    # 5. Labels: every label is well formed and starts its line or table cell
    #    (module 02 line format). Whether a line is a claim is a judgement, so
    #    unlabelled lines are a pre-tag hand check, not a script check.
    names = "|".join(map(re.escape, LABELS))
    any_label = re.compile(r"\[\*([A-Z][a-z /]+)\* (?:\\)?\|([^\]]*)\]")
    old_form = re.compile(r"\[\*(?:%s)\* (?:\\)?\|[^\]]*\](?: \|)?$|\(\*(?:%s)\* \|" % (names, names))
    lead = re.compile(r"^\s*(?:- |\d+\. )?$|\| $")
    ev = [p for p in all_md if p.parent.name[:2].isdigit()]
    for p in arts + ev:
        for i, line in enumerate(strip_fences(p.read_text()).splitlines(), 1):
            where = f"{p.relative_to(root)}:{i}"
            if old_form.search(line):
                warn(f"{where}: label not at the start of the line in square brackets")
            for m in any_label.finditer(line):
                if m.group(1) not in LABELS:
                    warn(f"{where}: unknown label '{m.group(1)}'")
                if "*Source*:" not in m.group(2):
                    warn(f"{where}: label without a Source")
                if not lead.search(line[:m.start()]) and "`" not in line[:m.start()]:
                    warn(f"{where}: text before the label; the label starts the line or cell")
            if line.startswith("- ") and "*Source*: No source" in line and "[*Assumption*" not in line \
                    and re.search(r"\d", line.split("] ", 1)[-1]):
                warn(f"{where}: number with 'No source' but not labelled Assumption")
            if re.search(r"\b\d+/\d+\b|\b0\.\d\d\b", line) and "[*Decision*" in line \
                    and "tabletop" in line.lower():
                warn(f"{where}: simulated number under a Decision label (needs Tabletop)")

    # 6. Forward references to modules not yet started
    for p in all_md:
        for n in set(re.findall(r"Module (\d\d)", strip_code(p.read_text()))):
            if int(n) > module:
                fail(f"{p.relative_to(root)}: cites Module {n}, beyond active module {module:02d}")

    # 7. Eval-plan: threshold denominators match the eligible-metrics column,
    #    for the pilot release set and for the full golden set
    if evalp.exists():
        t = evalp.read_text()
        golden = {l.split("|")[1].strip(): l.split("|")[8] for l in t.splitlines()
                  if re.match(r"^\| G(0\d|1\d|20) \|", l) and len(l.split("|")) > 8}
        release = set(golden)
        m = re.search(r"\*\*In the release set \(\d+ cases\)\*\*: (.*)", t)
        if m:
            release = set()
            for part in re.split(r",\s*|\s+and\s+", m.group(1).rstrip(".")):
                r = re.match(r"G(\d\d)(?: to G(\d\d))?$", part.strip())
                if r:
                    lo, hi = int(r.group(1)), int(r.group(2) or r.group(1))
                    release |= {f"G{i:02d}" for i in range(lo, hi + 1)}
        for row in re.findall(r"(?m)^\| (\w+) \| [^|]+\|[^|]+\|([^|]+)\|([^|]+)\|$", t):
            metric, rel_cell, full_cell = row
            def stated(cell):
                n = re.search(r"out of (\d+)", cell) or re.search(r"\bAll (\d+)", cell)
                return int(n.group(1)) if n else None
            for scope, cell, ids in (("release set", rel_cell, release), ("full set", full_cell, set(golden))):
                want = stated(cell)
                have = sum(1 for g in ids if re.search(rf"{metric}(?! n/a)", golden.get(g, "")))
                if want is not None and want != have:
                    fail(f"eval-plan.md: {metric} ({scope}) says {want}, but {have} cases list it as eligible")

    # 8. Owner vocabulary: show every distinct owner/approver string for review
    owners = {}
    for p in arts:
        for o in re.findall(r"\*(?:Owner|Approver)\*: ([^|\]]+)", p.read_text()):
            o = re.sub(r"\s*\((?:rows?|question log)[^)]*\)", "", o).strip(" \\")
            owners.setdefault(o, set()).add(p.name)
    print("Owner/approver strings in use (merge near-duplicates):")
    for o in sorted(owners):
        print(f"  - {o}  [{len(owners[o])} file(s)]")

    print()
    for m in fails: print("FAIL", m)
    for m in warns: print("WARN", m)
    print(f"\n{len(fails)} fail, {len(warns)} warn")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
