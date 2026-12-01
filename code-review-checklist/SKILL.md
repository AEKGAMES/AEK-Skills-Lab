---
name: code-review-checklist
description: Review code or a pull request for correctness, security, performance and maintainability, and report prioritized findings with fixes. Use when asked to review, audit or improve code.
---

# Code review

Order of attention: **1) correctness → 2) security → 3) data safety → 4) performance → 5) readability/tests**.

- **Correctness** - edge cases (null, empty, large, unicode, time zones), off-by-one, error paths, concurrency/race conditions, idempotency.
- **Security** - input validation, SQL/command injection, XSS/CSRF, authz on every endpoint, secrets in code, unsafe deserialization, dependency CVEs, least privilege.
- **Data** - migrations reversible, transactions, backups, PII handling and logging.
- **Performance** - N+1 queries, unbounded loops/memory, missing indexes/caching, blocking calls.
- **Maintainability** - naming, duplication, small functions, comments explain *why*, public API stability.
- **Tests** - behavior covered, failure cases, deterministic, fast.

Output: findings grouped as 🔴 must fix · 🟠 should fix · 🟡 nit, each with file:line, why it matters, and a suggested patch. Only report issues you can justify from the code; say "not verified" for anything inferred.
