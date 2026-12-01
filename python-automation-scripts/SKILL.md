---
name: python-automation-scripts
description: Write safe, reusable Python scripts to automate repetitive work - files, CSV/Excel, web scraping with permission, APIs, reports, scheduling. Use when the user wants to automate a task or process data.
---

# Python automation

Pattern for every script: `argparse` CLI → read input → process in small functions → write output → clear logging → exit codes. Provide `--dry-run` for anything that modifies files.

- **Files**: `pathlib`, never hard-code absolute paths; back up before overwriting.
- **Tables**: `csv`/`pandas`/`openpyxl`; validate columns before processing.
- **HTTP/APIs**: `requests` with timeout, retries (backoff), pagination, rate-limit respect; secrets from environment variables.
- **Scraping**: respect robots.txt, site terms and rate limits; prefer official APIs; no personal data harvesting.
- **Scheduling**: cron, systemd timer, GitHub Actions `schedule`, or n8n for no-code flows.
- **Quality**: type hints, tests for the core function, `requirements.txt`/`pyproject.toml`, README with example command.

Ask for input samples first; deliver the script plus a sample run and its expected output. Learn more: `free-programming-books` (Python section).
