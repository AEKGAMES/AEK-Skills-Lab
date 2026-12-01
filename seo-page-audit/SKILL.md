---
name: seo-page-audit
description: Audit a web page or site section for on-page and technical SEO and return a prioritized fix list. Use when the user asks to audit, check, review or improve the SEO of a URL, HTML file or template.
---

# SEO page audit

## Inputs
A URL, an HTML file, or a framework template (Next.js/WordPress). Ask for the target keyword and search intent if missing.

## Checklist (score each item ✅ / ⚠️ / ❌)
**Indexability** – HTTP 200, no accidental `noindex`, canonical points to itself, listed in sitemap, not blocked by robots.txt.
**Title & meta** – title 50–60 chars, keyword near the start, unique per page; meta description 120–155 chars with a benefit and call to action.
**Headings** – exactly one `h1` matching intent; logical `h2/h3` hierarchy; no skipped levels.
**Content** – answers the query in the first screen, covers sub-topics, original value (examples, data, screenshots), updated date, author.
**Links** – descriptive anchors, 3–10 relevant internal links, no broken links, `rel="nofollow sponsored"` on paid/affiliate links.
**Media** – `alt` text on meaningful images, modern formats (WebP/AVIF), width/height set, lazy-load below the fold.
**Structured data** – JSON-LD valid and matching visible content (see `schema-markup-generator`).
**Performance & UX** – see `core-web-vitals-fix`; mobile-friendly, no intrusive interstitials.

## Output format
1. Summary (3 lines) and overall score /100.
2. Table: issue · impact (High/Med/Low) · effort · exact fix (code/snippet).
3. "Do first" list: max 5 quick wins.
Never invent metrics: if you cannot fetch or measure something, say so and explain how the user can measure it (Search Console, PageSpeed Insights).
