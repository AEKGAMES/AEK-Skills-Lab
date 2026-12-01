<div align="center">

# 🧰 AEK-Skills-Lab

**La boîte à outils Claude d'AEK GAMES — 26 skills gratuits, ouverts et prêts à l'emploi.**
*26 free, open, ready-to-use skills for Claude: SEO, AdSense, AI, code, learning.*

</div>

---

## ✨ Pourquoi ce dépôt ?
Un *skill* est un petit dossier d'instructions que Claude lit pour faire mieux une tâche précise. Ici : des méthodes claires, des checklists et des scripts pour **gagner du temps, apprendre gratuitement et lancer des projets web rentables** — sans rien payer.

## 📦 Les skills

### 🧭 Étude de projet & marché
| Skill | À quoi ça sert |
|---|---|
| [`feasibility-study`](feasibility-study/) | Run a structured feasibility study for a project or product idea - market, technical, financial, legal, operational and time feasibility - and end with a go / no-go / pivot recommendation |
| [`market-analysis`](market-analysis/) | Analyze a market for a product or project - size, segments, trends, customer needs, pricing, channels, PESTEL and entry strategy |
| [`competitor-analysis`](competitor-analysis/) | Map and compare competitors (direct, indirect, substitutes) - offer, pricing, SEO and traffic, strengths/weaknesses, gaps and positioning |
| [`tech-stack-selector`](tech-stack-selector/) | Recommend the programming languages, frameworks, tools, services and skills needed to build a given project - with trade-offs, costs, learning curve and a delivery roadmap |
| [`business-model-canvas`](business-model-canvas/) | Build a Lean/Business Model Canvas, value proposition and a simple financial projection for a project |

### 🔎 SEO & contenu
| Skill | À quoi ça sert |
|---|---|
| [`seo-page-audit`](seo-page-audit/) | Audit a web page or site section for on-page and technical SEO and return a prioritized fix list |
| [`seo-keyword-research`](seo-keyword-research/) | Build a keyword strategy from a niche or seed topic - clusters, search intent, difficulty guesses and a content map |
| [`seo-content-brief`](seo-content-brief/) | Produce a writer-ready content brief for one target keyword - intent, outline, entities, FAQs, internal links and quality checklist |
| [`blog-article-writer`](blog-article-writer/) | Write a helpful, original, people-first article (E-E-A-T friendly) from a brief or keyword |
| [`schema-markup-generator`](schema-markup-generator/) | Generate valid JSON-LD structured data (Article, FAQPage, HowTo, Product, Organization, BreadcrumbList, LocalBusiness) for a page |
| [`core-web-vitals-fix`](core-web-vitals-fix/) | Diagnose and fix slow pages - LCP, INP, CLS, TTFB - with concrete code changes for Next.js, WordPress and plain HTML |
| [`search-console-analysis`](search-console-analysis/) | Analyze Google Search Console exports to find quick wins - low-CTR queries, striking-distance keywords, cannibalization, declining pages |

### 💰 Monétisation & lancement
| Skill | À quoi ça sert |
|---|---|
| [`adsense-readiness`](adsense-readiness/) | Review a content site against Google AdSense / publisher policy basics and improve ad layout and revenue without hurting UX |
| [`site-monetization-audit`](site-monetization-audit/) | Audit how a website or app makes (or could make) money - ads, affiliate, products, subscriptions, leads - and build a 90-day revenue plan |
| [`ai-tool-site-launch`](ai-tool-site-launch/) | Plan and scaffold a small AI-powered web tool (text, image, audio) from idea to launch - stack, architecture, cost control, pricing, SEO and launch checklist |

### 🤖 IA & code
| Skill | À quoi ça sert |
|---|---|
| [`local-llm-setup`](local-llm-setup/) | Choose hardware, models and tools to run open-source LLMs locally (Ollama, llama.cpp, LM Studio, vLLM) and size VRAM |
| [`prompt-engineering-toolkit`](prompt-engineering-toolkit/) | Design, test and improve prompts for LLMs - structure, examples, output formats, evaluation sets and guardrails |
| [`python-automation-scripts`](python-automation-scripts/) | Write safe, reusable Python scripts to automate repetitive work - files, CSV/Excel, web scraping with permission, APIs, reports, scheduling |
| [`data-analysis-quickstart`](data-analysis-quickstart/) | Analyze a CSV/Excel dataset end to end - cleaning, exploration, statistics, charts and clear conclusions - with Python (pandas) or SQL |
| [`code-review-checklist`](code-review-checklist/) | Review code or a pull request for correctness, security, performance and maintainability, and report prioritized findings with fixes |
| [`accessibility-review`](accessibility-review/) | Check a web page or component against WCAG 2.2 AA basics and provide fixes - semantics, contrast, keyboard, ARIA, forms, media |

### 📚 Apprendre & publier
| Skill | À quoi ça sert |
|---|---|
| [`free-programming-books`](free-programming-books/) | Search an offline index of ~5,000 free programming resources (books, courses, interactive tutorials, podcasts/screencasts, cheatsheets, playgrounds, problem sets) from EbookFoundation/free-programming-books |
| [`study-plan-builder`](study-plan-builder/) | Build a personalized learning roadmap with free resources (uses the free-programming-books index) - goals, weekly schedule, projects and checkpoints |
| [`readme-pro`](readme-pro/) | Write a clear, attractive README for any project - pitch, features, quick start, usage, configuration, contributing, license |
| [`secrets-leak-check`](secrets-leak-check/) | Scan a repository (files and git history) for API keys, tokens, passwords and personal data before making it public, and explain how to fix leaks |
| [`github-publish-from-phone`](github-publish-from-phone/) | Step-by-step guide to merge a PR, rename a repo, hide your e-mail and make a repository public using only a phone (GitHub mobile app or mobile browser) |

## 🚀 Installation
**Claude Code** : copie le dossier d'un skill dans `~/.claude/skills/` (global) ou `.claude/skills/` (projet).
```bash
git clone https://github.com/AEKGAMES/AEK-Skills-Lab.git
cp -r AEK-Skills-Lab/seo-page-audit ~/.claude/skills/
```
**Claude.ai** : zippe le dossier du skill puis *Settings → Capabilities → Skills → Upload*.
Ensuite demande simplement, par exemple : *« Audite le SEO de cette page »* ou *« Fais-moi un plan d'étude Python »*.

## 🔒 Confiance & vie privée
Aucun mot de passe, clé API ni donnée personnelle dans ce dépôt. Utilise `secrets-leak-check` avant de publier tes propres projets.

## 🤝 Contribuer
*Issues* et *pull requests* bienvenues : nouveaux skills, corrections, traductions. Un skill = un dossier avec un `SKILL.md` (champs `name` et `description`).

## 📄 Licence & crédits
Code et documentation : [MIT](LICENSE). Index de `free-programming-books` : CC BY 4.0, source [EbookFoundation/free-programming-books](https://github.com/EbookFoundation/free-programming-books) — voir [NOTICE.md](NOTICE.md).
Les recommandations (SEO, AdSense, IA locale…) évoluent vite : vérifie toujours les règles et versions officielles actuelles.
