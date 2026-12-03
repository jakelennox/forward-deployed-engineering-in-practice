"""Move evidence labels to the end of each line in square brackets; drop labels on listed lines.

Usage: python3 -I move-labels.py <repo-root> <remove-list> <file>...
remove-list lines: "<repo-relative path> <line number> <anything>"
"""
import re
import sys
from pathlib import Path

LABELS = ("Supplied fact|Interview claim|Decision|Planned / not verified|"
          "Requires customer validation|Tabletop|Storyboard|Assumption|Approval pending")
# prefix form: optional indent + bullet/number, then [*Label* ...] text
PREFIX = re.compile(r"^(\s*(?:- |\d+\. )?)\[(\*(?:%s)\*[^\]]*)\] (.*)$" % LABELS)
# table cell form: | Field | [*Label* \| ...] Value |
CELL = re.compile(r"\| \[(\*(?:%s)\*[^\]]*)\] ((?:[^|\\]|\\.)*?) (?=\|)" % LABELS)
# module 01 suffix form: text (*Label* | ...)
SUFFIX01 = re.compile(r"^(.*?) \((\*(?:%s)\* \|.*)\)$" % LABELS)

root = Path(sys.argv[1])
remove = {}
for line in Path(sys.argv[2]).read_text().splitlines():
    if line.startswith("#"):
        continue
    f, n = line.split()[:2]
    remove.setdefault(f, set()).add(int(n))

for name in sys.argv[3:]:
    p = root / name
    out, moved, dropped = [], 0, 0
    for i, line in enumerate(p.read_text().splitlines(), 1):
        drop = i in remove.get(name, set())
        m = PREFIX.match(line)
        if m:
            lead, label, text = m.groups()
            line = f"{lead}{text}" if drop else f"{lead}{text} [{label}]"
        else:
            m = SUFFIX01.match(line)
            if m:
                text, label = m.groups()
                line = text if drop else f"{text} [{label}]"
            elif CELL.search(line) and not drop:
                line = CELL.sub(lambda c: f"| {c.group(2)} [{c.group(1)}] ", line)
            elif drop:
                sys.exit(f"{name}:{i}: listed for removal but no label found")
            else:
                out.append(line); continue
        moved += not drop
        dropped += drop
        out.append(line)
    p.write_text("\n".join(out) + "\n")
    print(f"{name}: moved {moved}, removed {dropped}")
