<div align="center">

# 🧰 AEK-Skills-Lab

**La boîte à outils Claude, gratuite et ouverte, pour créer, lancer et faire grandir un projet web ou IA.**
*A free, open toolbox of 26 Claude skills to research, build, launch and grow a web or AI project.*

`26 skills` · `SEO` · `AdSense` · `IA locale` · `étude de marché` · `faisabilité` · `apprentissage gratuit` · `MIT`

</div>

---

## 🎯 En une phrase
Ce dépôt donne à Claude des **méthodes de travail professionnelles** (checklists, modèles, scripts) pour t'aider à passer d'une idée à un projet en ligne rentable : *est-ce faisable ? qui sont mes concurrents ? quels outils choisir ? comment être trouvé sur Google ? comment le monétiser ? comment apprendre ce qui me manque, gratuitement ?*

## 🧩 C'est quoi un « skill » ?
Un skill est un dossier avec un fichier `SKILL.md` : des instructions précises que Claude charge **seulement quand la tâche le demande**. Résultat : des réponses plus structurées, plus complètes et plus régulières qu'avec une simple question, sans avoir à réécrire un long prompt à chaque fois.

## 💡 À quoi ça sert, concrètement ?
| Tu veux… | Tu demandes à Claude | Skills utilisés |
|---|---|---|
| Savoir si une idée vaut le coup | « Fais l'étude de faisabilité de mon idée de site de… » | `feasibility-study`, `market-analysis`, `competitor-analysis` |
| Choisir langages et outils | « Quelle stack pour un SaaS IA avec paiements ? » | `tech-stack-selector`, `ai-tool-site-launch` |
| Être visible sur Google | « Audite cette page et propose 20 mots-clés en clusters » | `seo-page-audit`, `seo-keyword-research`, `seo-content-brief` |
| Écrire du contenu utile | « Rédige un article à partir de ce brief » | `blog-article-writer`, `schema-markup-generator` |
| Gagner de l'argent avec un site | « Mon site est-il prêt pour AdSense ? Plan à 90 jours » | `adsense-readiness`, `site-monetization-audit`, `business-model-canvas` |
| Accélérer un site lent | « Pourquoi mon LCP est mauvais ? » | `core-web-vitals-fix`, `accessibility-review` |
| Faire tourner une IA chez soi | « Quel modèle pour 24 Go de VRAM ? » | `local-llm-setup`, `prompt-engineering-toolkit` |
| Apprendre sans payer | « Plan d'étude Python → IA sur 6 mois » | `free-programming-books` (5 049 ressources), `study-plan-builder` |
| Publier sans fuite de données | « Vérifie mon dépôt avant de le rendre public » | `secrets-leak-check`, `github-publish-from-phone` |

## 👥 Pour qui ?
- **Créateurs de sites et blogueurs** : audit SEO, mots-clés, articles, AdSense, vitesse.
- **Entrepreneurs et porteurs d'idées** : faisabilité, marché, concurrents, modèle économique, choix techniques *avant* de dépenser du temps ou de l'argent.
- **Développeurs débutants à confirmés** : revue de code, automatisation Python, analyse de données, lancement d'un outil IA, accessibilité.
- **Étudiants et autodidactes** : accès rapide à des milliers de livres et cours gratuits, plans d'étude personnalisés.
- **Passionnés d'IA locale** : dimensionner un GPU, choisir Ollama / llama.cpp / vLLM et un modèle ouvert.
- **Freelances et petites agences** : briefs de contenu, audits, rapports clients reproductibles.
- **Personnes avec peu de moyens** : tout est gratuit, utilisable depuis un simple navigateur ou un téléphone (voir `github-publish-from-phone`).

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
**Claude.ai** : zippe le dossier du skill, puis *Settings → Capabilities → Skills → Upload*.
Ensuite parle normalement : Claude choisit le bon skill d'après sa description.

## 🔧 Comment c'est construit
- Chaque skill : un `SKILL.md` (champs `name` + `description`, puis la méthode, les modèles et les règles de qualité).
- Quelques skills embarquent un petit **script Python testé** (`search.py`, `gsc_quickwins.py`, `scan.py`) qui tourne en local, sans clé API ni compte.
- Les skills se complètent : l'étude de faisabilité appelle l'analyse de marché, le plan d'étude interroge l'index de livres gratuits, etc.

## ⚖️ Limites et honnêteté
- Les skills sont des **méthodes**, pas des garanties : aucun skill ne promet un revenu, une approbation AdSense ou un classement Google.
- Les chiffres de marché, prix et volumes doivent venir de **sources que tu peux vérifier** ; les skills demandent de distinguer *sourcé / estimé / supposé*.
- Règles et outils changent vite (Google, AdSense, modèles d'IA) : vérifie toujours la documentation officielle actuelle.
- Rien ici ne remplace un avis juridique, financier ou médical.

## 🔒 Vie privée
Aucun mot de passe, clé API ni donnée personnelle dans ce dépôt. Utilise `secrets-leak-check` avant de publier tes propres projets.

## 🤝 Contribuer
Les *issues* et *pull requests* sont les bienvenues : nouveaux skills, corrections, traductions. Un bon skill = une description qui dit **quand** l'utiliser, une méthode en étapes, un format de sortie clair, et des règles anti-invention.

## 📄 Licence et crédits
Code et documentation : [MIT](LICENSE). Index de `free-programming-books` : CC BY 4.0, source [EbookFoundation/free-programming-books](https://github.com/EbookFoundation/free-programming-books) — voir [NOTICE.md](NOTICE.md).

---
<div align="center">

**English summary** — *AEK-Skills-Lab* is a set of 26 free Claude skills covering feasibility & market research, competitor analysis, tech-stack choice, SEO, AdSense readiness, performance, local LLMs, prompt engineering, automation, data analysis, code review, accessibility and free learning resources. For site owners, founders, developers, students and freelancers. MIT licensed.

</div>
