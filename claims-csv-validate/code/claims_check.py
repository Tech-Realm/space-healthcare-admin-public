#!/usr/bin/env python3
import csv, re, sys, datetime as dt
def npi_ok(n):
    if not re.fullmatch(r"\d{10}", n): return False
    s = "80840" + n; t = 0
    for i, c in enumerate(reversed(s)):
        d = int(c)
        if i % 2: d *= 2; d = d - 9 if d > 9 else d
        t += d
    return t % 10 == 0
today = dt.date.fromisoformat(sys.argv[2]) if len(sys.argv) > 2 else dt.date.today(); bad = 0
for r in csv.DictReader(open(sys.argv[1])):
    e = []
    if not npi_ok(r["npi"]): e.append("npi check digit")
    if not re.fullmatch(r"[A-TV-Z]\d[0-9A-Z](\.[0-9A-Z]{1,4})?", r["icd10"]): e.append("icd10 shape")
    if not re.fullmatch(r"\d{4}[0-9FTU]|[A-V]\d{4}", r["cpt"]): e.append("cpt/hcpcs shape")
    try:
        dos, cd = dt.date.fromisoformat(r["dos"]), dt.date.fromisoformat(r["claim_date"])
        if dos > today: e.append("dos in future")
        if dos > cd: e.append("dos after claim date")
    except ValueError: e.append("bad date")
    try:
        if float(r["charge"]) <= 0: e.append("charge <= 0")
    except ValueError: e.append("bad charge")
    if e: bad += 1
    print("%s %s" % (r["claim_id"], "OK" if not e else "ERR " + "; ".join(e)))
print("lines_with_errors=%d" % bad)
