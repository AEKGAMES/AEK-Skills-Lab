---
name: search-console-analysis
description: Analyze Google Search Console exports to find quick wins - low-CTR queries, striking-distance keywords, cannibalization, declining pages. Use when the user shares GSC data or asks how to grow organic traffic.
---

# Search Console analysis

## Inputs
CSV exports (Performance → Queries/Pages, last 3-16 months) or pasted tables. Ask for date range and site language.

## Analyses
1. **Striking distance** – queries with average position 8-20 and decent impressions → improve the page (title, depth, internal links).
2. **Low CTR** – high impressions, CTR below the position benchmark → rewrite title/meta, add rich results.
3. **Cannibalization** – the same query ranking with several URLs → merge, redirect or differentiate.
4. **Decliners** – pages losing clicks vs previous period → refresh content, check indexing and competitors.
5. **New opportunities** – queries with impressions but no dedicated page → create content.
6. **Indexing** – pages "Crawled/Discovered – currently not indexed": improve quality and internal links.

## Output
For each finding: evidence (numbers from the data), hypothesis, action, expected effect. Finish with a ranked backlog (impact ÷ effort). Compute with the data given; never fabricate figures.

A helper for CSVs: `python3 scripts/gsc_quickwins.py queries.csv` prints striking-distance and low-CTR lists.
