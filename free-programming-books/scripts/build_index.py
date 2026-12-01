#!/usr/bin/env python3
"""Build data/index.jsonl from a clone of EbookFoundation/free-programming-books (English files)."""
import json, re, sys, pathlib
src = pathlib.Path(sys.argv[1]); out = pathlib.Path(sys.argv[2])
FILES = [("books","books/free-programming-books-langs.md"),("books","books/free-programming-books-subjects.md"),
         ("courses","courses/free-courses-en.md"),("interactive","more/free-programming-interactive-tutorials-en.md"),
         ("casts","casts/free-podcasts-screencasts-en.md"),("problems","more/problem-sets-competitive-programming.md"),("playgrounds","more/free-programming-playgrounds.md"),("cheatsheets","more/free-programming-cheatsheets.md")]
item = re.compile(r'^\s*\* \[(?P<t>.+?)\]\((?P<u>[^)\s]+)\)(?P<r>.*)$')
n = 0
with out.open("w") as f:
    for kind, rel in FILES:
        p = src/rel
        if not p.exists(): continue
        sec = sub = ""
        for line in p.read_text(encoding="utf-8").splitlines():
            if line.startswith("### "): sec = re.sub(r'<[^>]+>','',line[4:]).strip(); sub = ""; continue
            if line.startswith("#### "): sub = re.sub(r'<[^>]+>','',line[5:]).strip(); continue
            m = item.match(line)
            if not m or sec == "Index": continue
            rest = m["r"]
            fmt = re.findall(r'\(([^()]*)\)', rest)
            fmt = fmt[-1] if fmt else ""
            author = re.sub(r'\(.*','',rest).strip(" -")
            f.write(json.dumps({"kind":kind,"section":sec,"sub":sub,"title":m["t"],"url":m["u"],
                                "author":author,"fmt":fmt,"archived":"archived" in rest}, ensure_ascii=False)+"\n"); n += 1
print(n, "entries ->", out)
