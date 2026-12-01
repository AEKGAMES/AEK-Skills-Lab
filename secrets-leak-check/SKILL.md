---
name: secrets-leak-check
description: Scan a repository (files and git history) for API keys, tokens, passwords and personal data before making it public, and explain how to fix leaks. Use before publishing a repo or when the user suspects a leaked key.
---

# Secrets & privacy check before going public

## Run
```bash
python3 scripts/scan.py /path/to/repo        # working tree + all commits
```
It flags common key formats (AWS, GitHub, Google, Stripe, OpenAI/Anthropic-style, Slack, private keys, JWTs), `.env`-style assignments, and committed `.env`/key files, and lists commit author e-mails found in history.

## If something is found
1. **Revoke/rotate the secret first** - removing it from the repo does not make it safe once it was pushed.
2. Remove from history only if needed (`git filter-repo`), then force-push; tell collaborators to re-clone.
3. Add to `.gitignore`, use environment variables or a secret manager, enable GitHub **secret scanning + push protection**.

## Hide your e-mail (works from a phone browser)
GitHub → *Settings → Emails* → tick **Keep my email addresses private** and **Block command line pushes that expose my email**. Use the `ID+username@users.noreply.github.com` address as git author. Commits already pushed keep the old address unless history is rewritten.

Report findings as: file · line · type · severity · action. Never print the full secret; mask all but the first 4 characters.
