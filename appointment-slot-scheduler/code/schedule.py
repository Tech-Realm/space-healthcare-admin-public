#!/usr/bin/env python3
import csv, sys, argparse, datetime as dt
ap = argparse.ArgumentParser(); ap.add_argument("avail"); ap.add_argument("requests"); ap.add_argument("--buffer", type=int, default=5); a = ap.parse_args()
T = lambda d, t: dt.datetime.fromisoformat("%s %s" % (d, t))
free = {}
for r in csv.DictReader(open(a.avail)): free.setdefault(r["clinician"], []).append([T(r["date"], r["start"]), T(r["date"], r["end"])])
reqs = sorted(csv.DictReader(open(a.requests)), key=lambda r: (r["priority"] != "urgent", int(r["id"])))
w = csv.writer(sys.stdout); w.writerow(["request", "type", "clinician", "start", "end"]); unbooked = []
for r in reqs:
    need = dt.timedelta(minutes=int(r["minutes"])); done = False
    for c in ([r["clinician"]] if r.get("clinician") else sorted(free)):
        for win in sorted(free.get(c, [])):
            if win[1] - win[0] >= need:
                s = win[0]; win[0] = s + need + dt.timedelta(minutes=a.buffer)
                w.writerow([r["id"], r["type"], c, s.strftime("%Y-%m-%d %H:%M"), (s + need).strftime("%H:%M")]); done = True; break
        if done: break
    if not done: unbooked.append(r["id"])
print("unbooked=%s" % ",".join(unbooked))
