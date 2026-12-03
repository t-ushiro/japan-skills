---
name: japan-market-research
description: Research a product, category, or competitor in the Japanese market using Japanese-language sources, and report in English with the original Japanese quote, URL, date, and a confidence label for every claim. Use when the user asks whether something sells in Japan, what Japanese customers say, who the Japanese competitors are, or how something is priced in Japan.
---

# Japan market research

Most of what Japanese customers say about a product is written in Japanese, on sites that English searches do not reach. This skill searches those sites in Japanese and brings back an English report in which every claim can be traced to its source.

The reader is someone outside Japan deciding whether and how to sell there. They cannot read the sources themselves, so the report has to let them judge how far to trust each line without reading Japanese.

## How to work

1. **Restate the question in one line** and name what decision it feeds (enter or not, pricing, positioning, competitor list). If the product or the buyer is unclear, ask once, then proceed on the most likely reading.
2. **Translate the search terms, not the question.** Japanese customers rarely use the English category name. Find the words they use first (see "Finding the Japanese words" in [sources.md](sources.md)), then search with those.
3. **Search by source type**, choosing from [sources.md](sources.md): customer voice, rankings, competitors and press, official statistics. Use at least two source types for any conclusion, so that one loud site does not decide the answer.
4. **Keep the evidence as you go.** For each useful finding record: the Japanese quote exactly as written, your English translation, the URL, the date of the source (not today's date), and what kind of source it is.
5. **Write the report** in the shape of [report-template.md](report-template.md).
6. **Check it** with the `source-check` skill before showing it. Fix what the check finds, or mark it unverified.

## Rules that keep the report honest

- **Quote, then translate.** Never give only the translation. A reader with a Japanese colleague must be able to check it in seconds.
- **Label every claim**: `Confirmed` (you opened the source and it says this), `Estimated` (your inference from confirmed facts, with the reasoning shown), `Unverified` (seen in a search snippet or a secondary article only, or you could not open the source).
- **Date every source.** Japanese prices, rankings, and rules change. A 2021 blog post about pricing is not evidence about today.
- **Count before you generalise.** "Customers complain about X" needs a number: how many posts or reviews you read and how many said it. Three posts are three posts.
- **Say what you could not reach.** Sites behind a login, paywalled reports, and pages that block automated access go in "Not covered", with the URL, so the reader can look themselves.
- **Popularity is not sales.** Followers, likes, stars, and ranking position do not give revenue. Do not convert them into money unless a source states the money.

## What not to do

- Do not log in, bypass access controls, or collect personal data. Quote public posts without the author's handle unless the author is a company or a public figure speaking in that role.
- Do not give legal conclusions. Japanese rules on labelling, advertising, personal data, and distance selling matter for market entry; name the rule and its official page, and say that a qualified professional in Japan should confirm how it applies.
- Do not fill gaps with general knowledge about Japan ("Japanese consumers value quality"). If there is no source, there is no claim.
