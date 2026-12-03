# Report shape

Keep the top short enough to read in one screen. Details go under Evidence.

```markdown
# <Question in one line>

## Summary
- <Answer in at most 5 bullets. Each ends with its label: (Confirmed) / (Estimated) / (Unverified).>

## What Japanese customers call it
<The Japanese search terms you used, with readings.>

## Findings
### Customer voice
### Competitors and pricing
### Demand signals

## Evidence
| # | Claim | Japanese quote | English translation | URL | Source date | Label |
|---|---|---|---|---|---|---|
| 1 | ... | 「...」 | "..." | https://... | 2026-11-03 | Confirmed |

## Not covered
<Sources you could not open, questions left unanswered, and what would settle them.>
```

Rules for the Evidence table, which `scripts/check_report.py` checks mechanically:

- Every row has a Japanese quote that contains Japanese characters, an `https://` URL, a source date as `YYYY-MM-DD` (or `YYYY-MM` when the day is not shown), and one of the three labels.
- A row labelled `Estimated` may have `-` for the quote and URL if its Claim cell names the rows it is derived from, e.g. "from #2 and #5".
- The Summary has at most 5 bullets, and every bullet carries a label.
