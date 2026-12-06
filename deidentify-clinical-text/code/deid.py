#!/usr/bin/env python3
import re, sys, collections
t = open(sys.argv[1]).read(); n = collections.Counter()
names = [l.strip() for l in open(sys.argv[sys.argv.index("--names") + 1])] if "--names" in sys.argv else []
def sub(rx, tag, s, flags=0, fn=None):
    def r(m): n[tag] += 1; return fn(m) if fn else "[%s]" % tag
    return re.sub(rx, r, s, flags=flags)
t = sub(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+", "EMAIL", t)
t = sub(r"\b(?:MRN|Record|Acct)[#:\s]*\d{5,}\b", "MRN", t, re.I)
t = sub(r"\(?\b\d{3}\)?[-.\s]\d{3}[-.\s]\d{4}\b", "PHONE", t)
t = sub(r"\b(\d{1,2})/(\d{1,2})/(\d{4})\b", "DATE", t, fn=lambda m: "[DATE %s]" % m.group(3))
t = sub(r"\b(\d{4})-\d{2}-\d{2}\b", "DATE", t, fn=lambda m: "[DATE %s]" % m.group(1))
t = sub(r"\b(?:Mr|Mrs|Ms|Dr)\.?\s+[A-Z][a-z]+(?:\s[A-Z][a-z]+)?", "NAME", t)
for nm in names:
    if nm: t = sub(re.escape(nm), "NAME", t)
t = sub(r"\b\d+\s+[A-Z][a-z]+\s+(?:Street|St|Avenue|Ave|Road|Rd|Lane|Ln)\b", "ADDRESS", t)
t = sub(r"\b(\d{3})\d{2}(?:-\d{4})?\b(?=\s*$|\s*\n|,)", "ZIP3", t, fn=lambda m: "[ZIP3 %s]" % m.group(1))
t = sub(r"\b(9\d|1[0-4]\d)[- ]year[- ]old\b", "AGE90", t, fn=lambda m: "90+ year old")
sys.stdout.write(t); sys.stderr.write("redacted: %s\n" % dict(sorted(n.items())))
