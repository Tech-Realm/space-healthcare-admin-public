#!/usr/bin/env python3
import csv, sys, argparse, collections, datetime as dt
ap = argparse.ArgumentParser(); ap.add_argument("hist"); ap.add_argument("--flag", type=float, default=0.25); ap.add_argument("--min-n", type=int, default=20); a = ap.parse_args()
c = collections.defaultdict(lambda: [0, 0])
for r in csv.DictReader(open(a.hist)):
    if r["status"] == "cancelled": continue
    t = dt.datetime.fromisoformat(r["start"]); ns = r["status"] == "no-show"
    for k in ("overall", "day:" + t.strftime("%a"), "band:" + ("am" if t.hour < 12 else "pm"), "type:" + r["visit_type"]):
        c[k][0] += ns; c[k][1] += 1
for k in sorted(c, key=lambda k: (k != "overall", k)):
    ns, n = c[k]; rate = ns / n
    tag = "low-n" if n < a.min_n else ("FLAG" if rate > a.flag and k != "overall" else "")
    print("%-18s %5.1f%% n=%d %s" % (k, 100 * rate, n, tag))
