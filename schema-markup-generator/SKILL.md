---
name: schema-markup-generator
description: Generate valid JSON-LD structured data (Article, FAQPage, HowTo, Product, Organization, BreadcrumbList, LocalBusiness) for a page. Use when the user wants rich results or schema markup.
---

# Schema markup generator

## Rules
- Markup must describe content **visible on the page**; never mark up hidden or fake data (can trigger manual actions).
- Output a single `<script type="application/ld+json">` block per entity, valid JSON, absolute URLs, ISO-8601 dates.
- Choose the most specific type that fits; note that Google has limited FAQ and HowTo rich results, so keep them for content quality, not guaranteed snippets.
- After generating, tell the user to validate with Google's Rich Results Test and Schema.org validator.

## Article example
```json
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "TITLE",
  "description": "SUMMARY",
  "image": ["https://example.com/img.jpg"],
  "datePublished": "2026-01-01T08:00:00+00:00",
  "dateModified": "2026-01-02T08:00:00+00:00",
  "author": {"@type": "Person", "name": "AUTHOR", "url": "https://example.com/about"},
  "publisher": {"@type": "Organization", "name": "SITE", "logo": {"@type": "ImageObject", "url": "https://example.com/logo.png"}},
  "mainEntityOfPage": "https://example.com/post"
}
```
Ask for the page content/URL, then output the markup plus a short list of required vs recommended fields still missing.
