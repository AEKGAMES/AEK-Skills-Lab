#!/usr/bin/env python3
"""Quick wins from a Search Console 'Queries' CSV export (columns: query, clicks, impressions, ctr, position; names may be localized)."""
import csv, sys
def num(s):
    s = str(s).replace('%', '').replace(' ', '').replace(' ', '').replace(',', '.')
    try: return float(s)
    except ValueError: return 0.0
with open(sys.argv[1], newline='', encoding='utf-8-sig') as f:
    r = csv.reader(f); hdr = next(r); rows = [x for x in r if len(x) >= 5]
q = [(x[0], num(x[1]), num(x[2]), num(x[3]), num(x[4])) for x in rows]  # query, clicks, impr, ctr, pos
print("== Striking distance (pos 8-20, impressions >= 50)")
for t in sorted((x for x in q if 8 <= x[4] <= 20 and x[2] >= 50), key=lambda x: -x[2])[:20]:
    print(f"{t[0]:50.50} impr={t[2]:.0f} pos={t[4]:.1f}")
print("\n== Low CTR (pos <= 5, impressions >= 100, CTR < 3%)")
for t in sorted((x for x in q if x[4] <= 5 and x[2] >= 100 and x[3] < 3), key=lambda x: -x[2])[:20]:
    print(f"{t[0]:50.50} impr={t[2]:.0f} ctr={t[3]:.1f}% pos={t[4]:.1f}")
