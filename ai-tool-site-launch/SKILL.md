---
name: ai-tool-site-launch
description: Plan and scaffold a small AI-powered web tool (text, image, audio) from idea to launch - stack, architecture, cost control, pricing, SEO and launch checklist. Use when the user wants to build or ship an AI SaaS/utility site.
---

# AI tool site launch

## 1. Validate (1-2 days)
One painful job-to-be-done, one audience, 3 competitors reviewed, a landing page + waitlist or a fake-door test before heavy building.

## 2. Architecture (default stack)
Next.js (App Router) + TypeScript · Tailwind · server route/edge function calling the model API · Postgres/SQLite for users & usage · auth (OAuth/email) · Stripe or similar for payments · queue for long jobs · object storage for files.
- Keep API keys **server-side only**, in environment variables; never in the client bundle or the repo.
- Add per-user rate limits, input size limits, timeouts, retries, and a cost ceiling per request.
- Cache identical requests; stream responses; log tokens and cost per user.

## 3. Pricing
Cost per use = model cost + infra; price ≥ 3× cost for margin. Free tier with hard limits → credits or monthly plans.

## 4. SEO from day one
One landing page per use case ("X generator", "X for Y"), templates/examples gallery, programmatic but *useful* pages, schema `SoftwareApplication`, fast pages (see `core-web-vitals-fix`).

## 5. Pre-launch checklist
Privacy policy & terms · content-safety filters · abuse protection (captcha, limits) · error monitoring · backups · analytics with consent · status/contact page.
