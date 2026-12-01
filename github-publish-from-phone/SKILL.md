---
name: github-publish-from-phone
description: Step-by-step guide to merge a PR, rename a repo, hide your e-mail and make a repository public using only a phone (GitHub mobile app or mobile browser). Use when the user has no computer or Wi-Fi and needs to publish a repo.
---

# Publish a repo from a phone

Works in the GitHub app or in a mobile browser (use "Desktop site" for Settings pages if a menu is missing). Mobile data is enough.

1. **Hide your e-mail** - github.com/settings/emails → tick *Keep my email addresses private* and *Block command line pushes that expose my email*.
2. **Review & merge** - repo → *Pull requests* → open the PR → *Ready for review* → *Merge pull request* → *Confirm*.
3. **Rename** (optional) - repo → *Settings* → *General* → *Repository name* → *Rename*.
4. **Describe it** - repo home → ⚙ next to *About* → add description, website, topics.
5. **Check for secrets** - run `secrets-leak-check` first (ask Claude). Nothing private (keys, passwords, personal data) must be in files or history.
6. **Make it public** - *Settings* → scroll to *Danger Zone* → *Change visibility* → *Make public* → type the repo name to confirm.
7. **After publishing** - add a `LICENSE`, enable *Issues*, pin the repo on your profile.

Reminder: once public, assume the content can be copied forever. If a secret leaks, rotate it immediately.
