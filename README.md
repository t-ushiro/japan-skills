# japan-skills

Claude Code skills for researching and doing business in Japan.

Most of what Japanese customers say about a product is written in Japanese, on sites an English search never reaches. These skills make Claude Code search those sites in Japanese and report back in English, with the original quote, the URL, the date, and a confidence label on every claim, so you can judge the answer without reading Japanese.

## What is inside

| Skill | What it does |
|---|---|
| `japan-market-research` | "Would this sell in Japan?" Finds the words Japanese customers use, searches customer voice, rankings, competitors, and official statistics, and writes an English report with an evidence table. |
| `source-check` | Checks a report before you see it: a script verifies that every claim has a quote, URL, date, and label, then an independent verifier re-opens each source. |
| `japanese-business-email` | Drafts or reviews a business email in Japanese and returns it with a literal English back-translation and notes on tone. |

## Install

In Claude Code:

```
/plugin marketplace add t-ushiro/japan-skills
/plugin install japan-market-research@japan-skills
```

Then ask, for example:

> Would a subscription habit-tracking app sell in Japan? Who are the local competitors and what do they charge?

## What a report looks like

Every claim sits in an evidence table like this, and nothing in the summary is allowed without a row behind it:

| # | Claim | Japanese quote | English translation | URL | Source date | Label |
|---|---|---|---|---|---|---|
| 1 | … | 「…」 | "…" | https://… | 2026-11-03 | Confirmed |

Labels: **Confirmed** (the source was opened and says this), **Estimated** (an inference, with the rows it comes from), **Unverified** (seen second-hand or could not be opened).

## Limits

- The skills do not log in to sites, and they list what they could not reach.
- Ranking positions and follower counts are not revenue, and the report will not turn them into revenue.
- Rules on labelling, advertising, and personal data are named with their official pages, not interpreted. Ask a qualified professional in Japan how they apply to you.

## Pro edition (planned)

The skills here are free and MIT-licensed. Instructions can be copied by anyone, so the paid edition is built on what cannot be copied in a day:

- **An answer key**: research questions about the Japanese market with answers checked by a Japanese reader, and the measured score of each release against it.
- **Weekly updates** as Japanese sites, rules, and search habits change.
- **A seller in Japan**: invoices and support in Japanese for Japanese companies.

It is not on sale yet. To hear when it opens, leave your email at https://japan-skills.pages.dev/

## License

MIT. See [LICENSE](LICENSE).
