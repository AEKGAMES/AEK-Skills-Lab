---
name: study-plan-builder
description: Build a personalized learning roadmap with free resources (uses the free-programming-books index) - goals, weekly schedule, projects and checkpoints. Use when the user wants to learn a language, field or skill from scratch.
---

# Study plan builder

1. **Interview** (max 5 questions): goal, current level, hours per week, preferred format (video/book/interactive), deadline.
2. **Pick resources** with the sibling skill: `python3 ../free-programming-books/scripts/search.py -k courses -s "<topic>"` (also `books`, `interactive`, `cheatsheets`). Prefer maintained, recent, hands-on material; verify links.
3. **Structure** into phases of 3-6 weeks: *foundations → guided practice → project → advanced topic*. Each phase ends with a deliverable.
4. **Weekly template**: 4 study days · 2 project days · 1 rest/review day; spaced repetition of key notes.
5. **Checkpoints**: self-test questions, a mini-project per phase, a portfolio piece at the end.
6. Adjust after 2 weeks based on what was actually completed.

Output: Markdown table (week · focus · resource + link · deliverable) and a "if you fall behind" fallback.
