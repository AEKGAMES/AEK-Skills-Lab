#!/usr/bin/env python3
"""Search the index. Usage: search.py [-k kind] [-s section-substr] [-n 20] [--sections] [words...]"""
import json, sys, argparse, pathlib
ap = argparse.ArgumentParser()
ap.add_argument("words", nargs="*"); ap.add_argument("-k"); ap.add_argument("-s"); ap.add_argument("-n", type=int, default=20)
ap.add_argument("--sections", action="store_true"); ap.add_argument("--all", action="store_true", help="include archived")
a = ap.parse_args()
rows = [json.loads(l) for l in (pathlib.Path(__file__).parent.parent/"data"/"index.jsonl").open()]
if a.k: rows = [r for r in rows if r["kind"] == a.k]
if a.sections:
    from collections import Counter
    for (k, s), c in sorted(Counter((r["kind"], r["section"]) for r in rows).items()): print(f"{c:5d}  {k}/{s}")
    sys.exit()
w = [x.lower() for x in a.words]; res = []
for r in rows:
    if a.k and r["kind"] != a.k: continue
    if a.s and a.s.lower() not in (r["section"]+" "+r["sub"]).lower(): continue
    if r["archived"] and not a.all: continue
    hay = " ".join([r["title"], r["author"], r["section"], r["sub"]]).lower()
    if all(x in hay for x in w): res.append(r)
for r in res[:a.n]:
    print(f"[{r['kind']}/{r['section']}{'/'+r['sub'] if r['sub'] else ''}] {r['title']} - {r['author']} {('('+r['fmt']+')') if r['fmt'] else ''}\n   {r['url']}")
print(f"-- {len(res)} match(es)", file=sys.stderr)
