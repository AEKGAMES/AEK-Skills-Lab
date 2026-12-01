#!/usr/bin/env python3
"""Scan a git repo (working tree + history) for likely secrets and list author e-mails. Secrets are masked in output."""
import re, subprocess, sys, pathlib
PATTERNS = {
 "AWS access key": r"AKIA[0-9A-Z]{16}",
 "GitHub token": r"gh[pousr]_[A-Za-z0-9]{30,}",
 "Google API key": r"AIza[0-9A-Za-z_\-]{35}",
 "Slack token": r"xox[baprs]-[0-9A-Za-z\-]{10,}",
 "Stripe key": r"[sr]k_(live|test)_[0-9A-Za-z]{20,}",
 "API-style key (sk-…)": r"\bsk-[A-Za-z0-9_\-]{20,}",
 "Private key": r"-----BEGIN (RSA |EC |OPENSSH |DSA |PGP )?PRIVATE KEY",
 "JWT": r"eyJ[A-Za-z0-9_\-]{10,}\.eyJ[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}",
 "Secret assignment": r"(?i)\b(api[_-]?key|secret|passw(or)?d|token)\b\s*[:=]\s*['\"][^'\"\s]{8,}['\"]",
}
RISKY_FILES = re.compile(r"(^|/)(\.env(\..*)?|id_rsa|id_ed25519|.*\.pem|.*\.p12|credentials\.json)$")
def mask(s): return s[:4] + "…" + "*" * 4
def git(repo, *a): return subprocess.run(["git", "-C", repo, *a], capture_output=True, text=True, errors="replace").stdout
def scan_text(text, where, hits):
    for n, line in enumerate(text.splitlines(), 1):
        for name, pat in PATTERNS.items():
            m = re.search(pat, line)
            if m: hits.add((where, n, name, mask(m.group(0))))
repo = sys.argv[1] if len(sys.argv) > 1 else "."
hits = set()
for f in git(repo, "ls-files").splitlines():
    if RISKY_FILES.search(f): hits.add((f, 0, "Risky file committed", "-"))
    p = pathlib.Path(repo, f)
    try:
        if p.stat().st_size < 2_000_000: scan_text(p.read_text(errors="ignore"), f, hits)
    except OSError: pass
for line_hits in [git(repo, "log", "--all", "-p", "--no-color")]:
    cur = ""
    for line in line_hits.splitlines():
        if line.startswith("+++ b/"): cur = "history:" + line[6:]
        elif line.startswith("+") and not line.startswith("+++"): scan_text(line[1:], cur, hits)
emails = sorted(set(git(repo, "log", "--all", "--format=%an <%ae>").splitlines()))
print(f"Findings: {len(hits)}")
for h in sorted(hits): print(f"  {h[0]}:{h[1]}  {h[2]}  {h[3]}")
print("\nAuthor identities in history (check none is a private e-mail):")
for e in emails: print("  ", e)
sys.exit(1 if hits else 0)
