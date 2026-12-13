#!/usr/bin/env python3
"""Auditor: cheap source check. Fetch a page (HTML or PDF), strip to text, print only lines matching keywords.
Usage: python3 check_source.py URL "kw1|kw2|..." [context_chars]
Prints status, page date hints and up to 6 matching snippets. Avoids reading whole pages into context."""
import re, subprocess, sys, tempfile, html
url, pat = sys.argv[1], sys.argv[2]
ctx = int(sys.argv[3]) if len(sys.argv) > 3 else 160
f = tempfile.NamedTemporaryFile(delete=False).name
code = subprocess.run(["curl", "-sL", "-m", "25", "-A", "Mozilla/5.0", "-o", f, "-w", "%{http_code}", url], capture_output=True, text=True).stdout
raw = open(f, "rb").read()
if raw[:4] == b"%PDF":
    text = subprocess.run(["pdftotext", "-layout", f, "-"], capture_output=True, text=True).stdout
else:
    t = raw.decode("utf-8", "ignore")
    t = re.sub(r"(?is)<(script|style|noscript|svg)[^>]*>.*?</\1>", " ", t)
    text = html.unescape(re.sub(r"<[^>]+>", " ", t))
text = re.sub(r"\s+", " ", text)
dates = re.findall(r"(?:\d{1,2} )?(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* \d{1,2},? 20\d\d|\d{1,2} (?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* 20\d\d", text)
print(f"HTTP {code} · {len(text)} chars · dates seen: {sorted(set(dates))[:3]}")
n = 0
for m in re.finditer(pat, text, re.I):
    s = text[max(0, m.start() - ctx): m.end() + ctx]
    print("  …" + s + "…"); n += 1
    if n >= 6: break
if n == 0: print("  NO MATCH")
