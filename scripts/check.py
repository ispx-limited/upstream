#!/usr/bin/env python3
"""Check every fix record and keep the indexes in step with them.

check.py         fail if a record is wrong or an index is out of date
check.py --write rebuild the indexes

Standard library only.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIELDS = ["title", "project", "component", "status", "found", "affects",
          "reproduced", "checked", "ai_model", "ai_tool", "upstream_url", "submitted", "decided", "fixed_in", "reason"]
SECTIONS = ["Symptom", "Cause", "Evidence", "Reproduce", "Fix", "Tested", "Sources",
            "AI use", "History"]
# These may lack raw evidence. Nothing in them may be sent.
NO_EVIDENCE = ["unproven", "withdrawn"]
# What each status needs filled in, on top of the fields every record needs.
STATUS = {
    "unproven": [],
    "question": [],
    "found": [],
    "ready": ["reproduced", "checked"],
    "submitted": ["reproduced", "checked", "upstream_url", "submitted"],
    "accepted": ["upstream_url", "submitted", "decided", "fixed_in"],
    "rejected": ["upstream_url", "submitted", "decided", "reason"],
    "fixed elsewhere": ["decided", "fixed_in", "reason"],
    "withdrawn": ["decided", "reason"],
}
DATES = ["found", "reproduced", "checked", "submitted", "decided"]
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
    for field in ["title", "project", "component", "found", "affects",
                  "ai_model", "ai_tool", *STATUS[status]]:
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
        return out + [f"sections must be, in order: {', '.join(SECTIONS)}"]
    body = dict(re.findall(r"^## (.+?)\n(.*?)(?=^## |\Z)", path.read_text(), re.M | re.S))
    if status not in NO_EVIDENCE and "```" not in body["Evidence"]:
        out.append(f"Evidence needs raw output in a code block, or status {NO_EVIDENCE[0]}")
    if not re.search(r"^1\. ", body["Reproduce"], re.M):
        out.append("Reproduce needs numbered steps")
    if "https://" not in body["Sources"]:
        out.append("Sources needs at least one link")
    if record.get("ai_model", "none") not in body["AI use"] and record["ai_model"] != "none":
        out.append("AI use must say what the model in ai_model did")
    return out


def fixes(records):
    rows = ["| Fix | Component | Status | Last checked | AI model | Upstream |",
            "|---|---|---|---|---|---|"]
    for path, r in records:
        where = f"[link]({r['upstream_url']})" if r["upstream_url"] else "-"
        rows.append(f"| [{r['title']}]({path.parent.name}/README.md) | {r['component']} | "
                    f"{r['status']} | {r['checked'] or '-'} | {r['ai_model']} | {where} |")
    return rows


def projects(by_folder):
    rows = ["| Project | Fixes | Not sent | Waiting | Accepted | Closed without a merge |",
            "|---|---|---|---|---|---|"]
    for folder, records in by_folder.items():
        s = [r["status"] for _, r in records]
        waiting, accepted = s.count("submitted"), s.count("accepted")
        closed = sum(s.count(x) for x in ("rejected", "fixed elsewhere", "withdrawn"))
        rows.append(f"| [{records[0][1]['project']}]({folder}/README.md) | {len(s)} | "
                    f"{len(s) - waiting - accepted - closed} | {waiting} | {accepted} | {closed} |")
    return rows


def put(path, rows, errors):
    """Write the rows between the index marks, or report that they differ."""
    if not path.exists() or START not in path.read_text():
        errors.append(f"{path.relative_to(ROOT)}: missing, or has no index marks")
        return
    text = path.read_text()
    new = (text[:text.index(START)] + "\n".join([START, *rows, END])
           + text[text.index(END) + len(END):])
    if "--write" in sys.argv:
        path.write_text(new)
    elif new != text:
        errors.append(f"{path.relative_to(ROOT)}: the index is out of date, run `make index`")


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
    if not errors:
        by_folder = {}
        for path, record in records:
            by_folder.setdefault(path.parent.parent.name, []).append((path, record))
        for folder, group in by_folder.items():
            put(ROOT / folder / "README.md", fixes(group), errors)
        put(ROOT / "README.md", projects(by_folder), errors)
    if errors:
        sys.exit("\n".join(errors))
    print(f"ok: {len(records)} records")


if __name__ == "__main__":
    main()
