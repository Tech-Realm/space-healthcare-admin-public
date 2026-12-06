#!/usr/bin/env python3
import csv, sys, argparse, datetime as dt
ap = argparse.ArgumentParser(); ap.add_argument("appts"); ap.add_argument("--offsets", default="72,24"); ap.add_argument("--quiet", default="21-08")
ap.add_argument("--now"); a = ap.parse_args()
now = dt.datetime.fromisoformat(a.now) if a.now else dt.datetime.now(); qs, qe = map(int, a.quiet.split("-"))
def in_quiet(t): return t.hour >= qs or t.hour < qe
w = csv.writer(sys.stdout); w.writerow(["appointment", "channel", "offset_h", "send_at", "note"])
for r in csv.DictReader(open(a.appts)):
    start = dt.datetime.fromisoformat(r["start"])
    for off in map(int, a.offsets.split(",")):
        t = start - dt.timedelta(hours=off); note = ""
        if in_quiet(t):
            later = t.replace(hour=qe, minute=0) + (dt.timedelta(days=1) if t.hour >= qs else dt.timedelta())
            if later < start - dt.timedelta(hours=1): t, note = later, "moved after quiet hours"
            else: t, note = (t.replace(hour=qs - 1, minute=0) - (dt.timedelta(days=1) if t.hour < qe else dt.timedelta())), "moved before quiet hours"
        if t <= now: w.writerow([r["id"], r["channel"], off, "", "skipped (past)"]); continue
        w.writerow([r["id"], r["channel"], off, t.strftime("%Y-%m-%d %H:%M"), note])
