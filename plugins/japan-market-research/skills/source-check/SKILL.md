---
name: source-check
description: Check a research report before it is shown to the user. Runs a mechanical check of the evidence table, then has an independent verifier re-open the sources and compare them with the claims. Use after writing any Japan market research report, or when the user asks to verify or fact-check a report.
---

# Source check

A report is only as good as its weakest claim, and the writer of a report is the worst person to find that claim. This check has two passes: a script that catches what is missing, and a second reader who has not seen your reasoning.

## Pass 1: mechanical

Save the report to a file and run:

```bash
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/check_report.py" path/to/report.md
```

It fails when an evidence row lacks a Japanese quote, URL, source date, or label, when the Summary is too long or has unlabelled bullets, or when a section is missing. Fix every failure. If a source date cannot be found, the row's label becomes `Unverified`.

## Pass 2: independent verification

Hand the Evidence table, and only the table, to the `claim-verifier` agent. Do not include your Summary or your reasoning: a verifier who reads your conclusion tends to confirm it.

The verifier re-opens each URL and answers three questions per row:

1. Does the page contain the Japanese quote?
2. Does the English translation say what the Japanese says, no more and no less?
3. Does the quote support the claim as worded?

## After the check

- Rows the verifier could not open become `Unverified`.
- Rows where the quote does not support the claim are reworded to what the quote does support, or removed.
- If a Summary bullet rested on a row that changed, rewrite the bullet.
- Tell the user what the check changed, in one or two lines. A check that changes nothing is fine; say so.
