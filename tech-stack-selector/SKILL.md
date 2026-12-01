---
name: tech-stack-selector
description: Recommend the programming languages, frameworks, tools, services and skills needed to build a given project - with trade-offs, costs, learning curve and a delivery roadmap. Use when the user asks which languages/tools/stack to use, or what is needed to realize a project.
---

# Tech stack selector

## Intake
Project type (website, SaaS, mobile app, game, automation, data/AI), users & scale, budget, team skills, deadline, hosting preferences, constraints (offline, privacy, languages/locales).

## Output sections
1. **Requirements → capabilities** - list what the product must do (auth, payments, search, files, realtime, AI, SEO, i18n, analytics).
2. **Recommended stack** (with 1 alternative each) for: frontend · backend · database · auth · payments · hosting/CDN · CI/CD · monitoring · analytics · email · AI/ML · testing. For each: why, cost (free tier → paid), learning curve, lock-in risk.
3. **Languages** - which and why (e.g. TypeScript for web full-stack, Python for AI/data/automation, Swift/Kotlin or Flutter/React Native for mobile, C#/C++ for game engines). Add human languages needed (content/UI locales, RTL support, translation workflow).
4. **Team & skills gap** - skills required, what the user already has, fastest way to learn the rest (see `study-plan-builder`).
5. **Costs** - monthly infra estimate at 3 scales (MVP / 1k / 100k users) - mark as estimates; recommend the provider calculators.
6. **Roadmap** - MVP scope (what to cut), milestones, definition of done, risks.
7. **Build vs buy** - no-code/low-code or SaaS options when they beat custom code.

Defaults when unsure: choose boring, well-documented, widely-hired technology; prefer managed services for an MVP; keep secrets server-side. Check current versions, pricing and licenses on official sites since they change often.
