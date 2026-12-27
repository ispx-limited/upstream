#!/usr/bin/env python3
"""Check every fix record and keep the index in README.md in step with them.

check.py         fail if a record is wrong or the index is out of date
check.py --write rebuild the index

Standard library only.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIELDS = ["title", "project", "component", "status", "found", "affects",
          "checked", "upstream_url", "submitted", "decided", "fixed_in", "reason"]
SECTIONS = ["Symptom", "Cause", "Reproduce", "Fix", "Tested", "History"]
# What each status needs filled in, on top of the fields every record needs.
STATUS = {
    "question": [],
    "found": [],
    "ready": ["checked"],
    "submitted": ["checked", "upstream_url", "submitted"],
    "accepted": ["upstream_url", "submitted", "decided", "fixed_in"],
    "rejected": ["upstream_url", "submitted", "decided", "reason"],
    "fixed elsewhere": ["decided", "fixed_in", "reason"],
    "withdrawn": ["decided", "reason"],
}
DATES = ["found", "checked", "submitted", "decided"]
START, END = "<!-- index start -->", "<!-- index end -->"
LINK = re.compile(r"\]\((?!\w+:)([^)#\s]+)(?:#[^)]*)?\)")


def read(path):
    head = re.match(r"---\n(.*?)\n---\n", path.read_text(), re.S)
    if not head:
        return None
    return {k.strip(): v.strip() for k, v in
            (line.split(":", 1) for line in head[1].splitlines())}


def problems(path, record):
    if record is None:
        return ["no header"]
    out = []
    if list(record) != FIELDS:
        out.append(f"fields must be, in order: {', '.join(FIELDS)}")
    status = record.get("status")
    if status not in STATUS:
        return out + [f"status must be one of: {', '.join(STATUS)}"]
    for field in ["title", "project", "component", "found", "affects", *STATUS[status]]:
        if not record.get(field):
            out.append(f"{field} is empty, and {status} needs it")
    for field in DATES:
        if record.get(field) and not re.fullmatch(r"\d{4}-\d\d-\d\d", record[field]):
            out.append(f"{field} must be YYYY-MM-DD")
    url = record.get("upstream_url")
    if url and not url.startswith("https://"):
        out.append("upstream_url must start with https://")
    sections = re.findall(r"^## (.+)$", path.read_text(), re.M)
    if sections != SECTIONS:
        out.append(f"sections must be, in order: {', '.join(SECTIONS)}")
    return out


def index(records):
    rows = ["| Fix | Component | Status | Last checked | Upstream |", "|---|---|---|---|---|"]
    for path, r in records:
        link = f"[{r['title']}]({path.parent.relative_to(ROOT)}/README.md)"
        where = f"[link]({r['upstream_url']})" if r["upstream_url"] else "-"
        rows.append(f"| {link} | {r['component']} | {r['status']} | {r['checked'] or '-'} | {where} |")
    blocks, project = [], None
    for (path, r), row in zip(records, rows[2:]):
        if r["project"] != project:
            project = r["project"]
            blocks += ["", f"### {project}", "", *rows[:2]]
        blocks.append(row)
    return "\n".join([START, *blocks[1:], "", END])


def main():
    errors = []
    records = []
    for path in sorted(ROOT.glob("*/*/README.md")):
        if path.parts[len(ROOT.parts)].startswith("."):
            continue
        record = read(path)
        found = problems(path, record)
        errors += [f"{path.relative_to(ROOT)}: {p}" for p in found]
        if not found:
            records.append((path, record))
    for path in ROOT.rglob("*.md"):
        for target in LINK.findall(path.read_text()):
            if not (path.parent / target).exists():
                errors.append(f"{path.relative_to(ROOT)}: broken link {target}")
    readme = ROOT / "README.md"
    text = readme.read_text()
    if not errors:
        new = text[:text.index(START)] + index(records) + text[text.index(END) + len(END):]
        if "--write" in sys.argv:
            readme.write_text(new)
        elif new != text:
            errors.append("README.md: the index is out of date, run `make index`")
    if errors:
        sys.exit("\n".join(errors))
    print(f"ok: {len(records)} records")


if __name__ == "__main__":
    main()
