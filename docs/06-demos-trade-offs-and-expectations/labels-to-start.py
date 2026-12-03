"""Move evidence labels from the end of each line to its start (module 02 line format).

One-off script, run once in module 06; never rerun it.
Usage: python3 -I labels-to-start.py <repo-root> <file>...
Bullet or numbered line: "- Text. [*Label* | ...]" -> "- [*Label* | ...] Text."
Table cell: "| Value [*Label* \\| ...] |" -> "| [*Label* \\| ...] Value |"
Lines inside fenced code blocks are left alone.
"""
import re
import sys
from pathlib import Path

LABELS = ("Supplied fact|Interview claim|Decision|Planned / not verified|"
          "Requires customer validation|Tabletop|Storyboard|Assumption|Approval pending")
LINE = re.compile(r"^(\s*(?:- |\d+\. )?)(.*?) \[(\*(?:%s)\* [^\]]*)\]$" % LABELS)
CELL = re.compile(r"\| ((?:[^|\\]|\\.)*?) \[(\*(?:%s)\* \\\|[^\]]*)\] (?=\|)" % LABELS)

root = Path(sys.argv[1])
for name in sys.argv[2:]:
    p = root / name
    out, moved, fence = [], 0, False
    for line in p.read_text().splitlines():
        if line.lstrip().startswith(("~~~", "```")):
            fence = not fence
        elif not fence and line.startswith("|"):
            line, n = CELL.subn(lambda c: f"| [{c.group(2)}] {c.group(1)} ", line)
            moved += n
        elif not fence:
            m = LINE.match(line)
            if m:
                lead, text, label = m.groups()
                line = f"{lead}[{label}] {text}"
                moved += 1
        out.append(line)
    p.write_text("\n".join(out) + "\n")
    print(f"{name}: moved {moved}")
