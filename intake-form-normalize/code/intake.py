#!/usr/bin/env python3
import re, sys, json
dmy = "--dmy" in sys.argv; src = [x for x in sys.argv[1:] if not x.startswith("--")][0]
KEYS = {"name": "name", "full name": "name", "date of birth": "dob", "dob": "dob", "phone": "phone", "mobile": "phone", "emergency contact": "emergency_contact",
        "insurance id": "insurance_id", "member id": "insurance_id", "allergies": "allergies", "medications": "medications", "consent": "consent"}
rec = {"other": {}}
for l in open(src):
    if ":" not in l: continue
    k, v = [x.strip() for x in l.split(":", 1)]
    key = KEYS.get(k.lower())
    if key: rec[key] = v
    elif v: rec["other"][k] = v
if "dob" in rec:
    m = re.match(r"(\d{1,2})[/-](\d{1,2})[/-](\d{4})", rec["dob"])
    if m:
        a, b, y = m.groups(); mo, d = (b, a) if dmy else (a, b); rec["dob"] = "%s-%02d-%02d" % (y, int(mo), int(d))
if "phone" in rec: rec["phone"] = "+" + ("1" if len(re.sub(r"\D", "", rec["phone"])) == 10 else "") + re.sub(r"\D", "", rec["phone"])
for k in ("allergies", "medications"):
    v = rec.get(k, "")
    rec[k] = [] if re.fullmatch(r"(?i)(none|nkda|n/a|-)?", v) else [x.strip() for x in re.split(r"[;,]", v) if x.strip()]
rec["consent"] = rec.get("consent", "").lower() in ("yes", "y", "signed", "true")
rec["missing"] = [k for k in ("name", "dob", "phone", "insurance_id") if not rec.get(k)]
print(json.dumps(rec, indent=1, sort_keys=True))
