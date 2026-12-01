---
name: free-programming-books
description: Search an offline index of ~5,000 free programming resources (books, courses, interactive tutorials, podcasts/screencasts, cheatsheets, playgrounds, problem sets) from EbookFoundation/free-programming-books. Use when the user wants a free book/course/tutorial on any language or CS subject, or a study plan.
---

# free-programming-books

Offline index of the English lists of https://github.com/EbookFoundation/free-programming-books (CC BY 4.0).

## Search
```bash
python3 scripts/search.py [-k KIND] [-s SECTION] [-n 20] [--all] [words...]
python3 scripts/search.py --sections            # list all sections with counts
python3 scripts/search.py -k books -s Python -n 10
python3 scripts/search.py -k courses -s "Machine Learning" crash
```
- KIND: `books | courses | interactive | casts | playgrounds | cheatsheets | problems`
- `-s` is a substring match on section/subsection; words are AND-matched on title, author, section.
- Archived links are hidden unless `--all`.
- Sections in `books` are per language (Python, JavaScript, ...) or per subject (Machine Learning, Prompt Engineering, Web Performance, ...). Courses use the same names plus subsections (e.g. `Artificial Intelligence/Generative AI`).

## Workflow
1. Run `--sections` if unsure of the section name, then search.
2. Give the user title, author, format and URL; prefer HTML/PDF and recent items.
3. Links rot: verify a URL before presenting it as certain.

## Refresh
```bash
git clone --depth 1 https://github.com/EbookFoundation/free-programming-books /tmp/fpb
python3 scripts/build_index.py /tmp/fpb data/index.jsonl
```
Index snapshot: 2026-12-01. Data © contributors of free-programming-books, CC BY 4.0 (see ../NOTICE.md). See `STUDY_PLAN.md` for a ready-made roadmap (Python, AI/LLM, web).
