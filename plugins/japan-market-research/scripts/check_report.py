#!/usr/bin/env python3
"""Mechanical check of a Japan market research report (see report-template.md).

Usage: check_report.py REPORT.md      Exit code 0 = pass, 1 = problems found, 2 = cannot read.
"""
import re
import sys

LABELS = {"Confirmed", "Estimated", "Unverified"}
SECTIONS = ["Summary", "Evidence", "Not covered"]
JAPANESE = re.compile(r"[぀-ヿ一-鿿]")
DATE = re.compile(r"^\d{4}-\d{2}(-\d{2})?$")
LABEL_IN_TEXT = re.compile(r"\((Confirmed|Estimated|Unverified)\)")


def sections(text):
    out, name = {}, None
    for line in text.splitlines():
        m = re.match(r"^##\s+(.+?)\s*$", line)
        if m:
            name = m.group(1)
            out[name] = []
        elif name:
            out[name].append(line)
    return out


def check(text):
    problems = []
    sec = sections(text)
    for s in SECTIONS:
        if s not in sec:
            problems.append(f"Missing section: ## {s}")

    bullets = [l for l in sec.get("Summary", []) if l.lstrip().startswith(("- ", "* "))]
    if "Summary" in sec and not bullets:
        problems.append("Summary has no bullets")
    if len(bullets) > 5:
        problems.append(f"Summary has {len(bullets)} bullets (max 5)")
    for b in bullets:
        if not LABEL_IN_TEXT.search(b):
            problems.append(f"Summary bullet without a label: {b.strip()[:60]}")

    rows = [l for l in sec.get("Evidence", []) if l.strip().startswith("|")]
    data = [r for r in rows[2:]] if len(rows) >= 2 else []
    if "Evidence" in sec and not data:
        problems.append("Evidence table has no rows")
    for r in data:
        cells = [c.strip() for c in re.split(r"(?<!\\)\|", r.strip())[1:-1]]
        if len(cells) != 7:
            problems.append(f"Evidence row needs 7 cells, has {len(cells)}: {r.strip()[:60]}")
            continue
        num, claim, quote, trans, url, date, label = cells
        tag = f"Evidence row {num}"
        if label not in LABELS:
            problems.append(f"{tag}: label must be one of {sorted(LABELS)}, got '{label}'")
        derived = label == "Estimated" and re.search(r"#\d+", claim)
        if not claim:
            problems.append(f"{tag}: empty claim")
        if derived and quote == "-" and url == "-":
            continue
        if not JAPANESE.search(quote):
            problems.append(f"{tag}: no Japanese quote")
        if not trans or trans == "-":
            problems.append(f"{tag}: no English translation")
        if not url.startswith("https://"):
            problems.append(f"{tag}: URL must start with https://")
        if not DATE.match(date):
            problems.append(f"{tag}: source date must be YYYY-MM-DD or YYYY-MM, got '{date}'")
    return problems, len(data)


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    try:
        text = open(sys.argv[1], encoding="utf-8").read()
    except OSError as e:
        print(f"Cannot read report: {e}")
        return 2
    problems, n = check(text)
    for p in problems:
        print("PROBLEM:", p)
    print(f"{n} evidence rows checked, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
