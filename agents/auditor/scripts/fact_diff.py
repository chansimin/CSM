#!/usr/bin/env python3
"""Fact diff for Auditor's second pass (and Coach).

Extracts facts (numbers with units, percentages, currency amounts, dates,
links and capitalised names) from two versions of a document and lists what
appears in one but not the other. The model then reviews only the differences.

Usage: python3 fact_diff.py BEFORE AFTER   (each .docx, .md or .txt)
"""
import re, sys
from collections import Counter

def read(path):
    if path.lower().endswith(".docx"):
        import docx
        d = docx.Document(path)
        parts = [p.text for p in d.paragraphs]
        for t in d.tables:
            for r in t.rows:
                parts += [c.text for c in r.cells]
        rels = [r.target_ref for r in d.part.rels.values() if "hyperlink" in r.reltype]
        return "\n".join(parts) + "\n" + "\n".join(rels)
    return open(path, encoding="utf-8").read()

PATTERNS = {
    "money": r"(?:US\$|A\$|AUD|RM|¥|S\$|HK\$|€|£)\s?\d[\d,.]*\s?(?:bn|m|k|tn)?(?:/kW(?:/month)?)?",
    "percent": r"\d[\d.]*\s?(?:–\d[\d.]*)?\s?%",
    "quantity": r"\d[\d,.]*\s?(?:–\d[\d,.]*)?\s?(?:GW|MW|kW|bps|x|weeks|years|lenders|GPUs)\b",
    "date": r"\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\s(?:\d{1,2},?\s)?20\d\d\b|\b\d{1,2}\s(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s20\d\d\b|\bH[12]\s20\d\d\b|\bQ[1-4]\s20\d\d\b",
    "link": r"https?://[^\s)\]]+",
    "name": r"\b(?:[A-Z][a-zA-Z&.\-]+(?:\s(?:[A-Z][a-zA-Z&.\-]+|of|and|&))*)",
}
STOP = set("The A An In On At For To Of And But While As If This That These Those It Its Our We Upside Downside Examples Key So What Vantage Evidence Public Bottom Capital Costs Securing Record Regulation Policy Rising Higher Winners".split())

def facts(text):
    out = {}
    for k, p in PATTERNS.items():
        found = [re.sub(r"\s+", " ", m.group(0)).strip(" .,;") for m in re.finditer(p, text)]
        if k == "name":
            found = [f for f in found if f not in STOP and len(f) > 2]
        out[k] = Counter(found)
    return out

def main(a, b):
    fa, fb = facts(read(a)), facts(read(b))
    changed = False
    for k in PATTERNS:
        lost = fa[k] - fb[k]
        new = fb[k] - fa[k]
        if lost or new:
            changed = True
            print(f"## {k}")
            for f, n in sorted(lost.items()):
                tag = "fewer mentions" if f in fb[k] else "only in BEFORE"
                print(f"- {tag} ({n}x): {f}")
            for f, n in sorted(new.items()):
                tag = "more mentions" if f in fa[k] else "only in AFTER"
                print(f"+ {tag} ({n}x): {f}")
    if not changed:
        print("No fact differences found.")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
