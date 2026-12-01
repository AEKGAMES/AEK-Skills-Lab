---
name: core-web-vitals-fix
description: Diagnose and fix slow pages - LCP, INP, CLS, TTFB - with concrete code changes for Next.js, WordPress and plain HTML. Use when the user reports a slow site, a poor PageSpeed score or Core Web Vitals failures.
---

# Core Web Vitals fixes

**Targets (75th percentile, field data):** LCP ≤ 2.5 s · INP ≤ 200 ms · CLS ≤ 0.1.

## Diagnose
Ask for a PageSpeed Insights / Lighthouse report or Search Console CWV report. Field data (CrUX) beats lab data. Identify the LCP element and the largest layout shifts first.

## Fix map
| Problem | Typical fixes |
|---|---|
| Slow LCP | Preload hero image, `fetchpriority="high"`, serve AVIF/WebP at correct size, remove render-blocking CSS/JS, use a CDN, cut TTFB (caching, edge rendering) |
| Poor INP | Break up long tasks, defer third-party scripts, avoid heavy hydration, debounce handlers, move work to web workers |
| High CLS | Set `width/height` or `aspect-ratio` on images/embeds/ads, reserve space for ad slots, avoid late-injected banners, `font-display: swap` with size-adjusted fallback |
| Heavy JS | Code-split, tree-shake, remove unused libraries, load analytics/ads after interaction |

## Framework notes
- **Next.js**: `next/image` with `priority` on the LCP image, `next/font`, Server Components by default, `next/script strategy="lazyOnload"` for third parties.
- **WordPress**: page cache + object cache, image optimization, remove unused plugins, lightweight theme, defer non-critical JS.

Give a before/after table of expected impact, ordered by effort vs gain, and re-measure after each change.
