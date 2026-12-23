#!/usr/bin/env python3
"""Missense-vs-truncating split for the 536 Conflicting-classifications TP53
records, using the same HGVS-notation parsing rules documented in
results/missense_vs_truncating.md (the P/LP split). Run 2026-11-15."""
import csv, re
from collections import Counter

SRC = "data/tp53_clinvar_grch38.tsv"
OUT = "results/conflicting_by_consequence.csv"

def classify(name):
    m = re.search(r"\(p\.([^)]*)\)", name)
    if m:
        p = m.group(1)
        if p == "?":
            return "unknown"
        if "fs" in p:
            return "frameshift"
        if "ext" in p or p.startswith("Ter"):
            return "stop-loss/extension"
        if p.endswith("Ter"):
            return "nonsense"
        if "=" in p:
            return "synonymous"
        if re.match(r"Met1[A-Z]", p):
            return "start-loss"
        if "delins" in p:
            return "in-frame delins"
        if "del" in p:
            return "in-frame deletion"
        if "dup" in p:
            return "in-frame duplication"
        if "ins" in p:
            return "in-frame insertion"
        if re.match(r"[A-Z][a-z]{2}\d+[A-Z][a-z]{2}$", p):
            return "missense"
        return "other-protein"
    # no protein notation
    if re.search(r"(\+|-)\d", name) or re.search(r"c\.[\d_]+(\+|-)", name):
        return "splice-site/splice-region"
    if name.startswith("NC_") or "GRCh38" in name.split(":")[0]:
        return "large genomic deletion/duplication"
    if re.search(r"c\.", name) and ("del" in name or "dup" in name):
        return "splice-site/splice-region"
    return "other"

rows = list(csv.DictReader(open(SRC), delimiter="\t"))
conf = [r for r in rows if "Conflicting" in r["ClinicalSignificance"]]
print("conflicting records:", len(conf))
counts = Counter()
out_rows = []
for r in conf:
    c = classify(r["Name"])
    counts[c] += 1
    out_rows.append({k: r[k] for k in ("VariationID","Name","Type","ClinicalSignificance","ReviewStatus","NumberSubmitters")} | {"consequence": c})
with open(OUT, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out_rows[0].keys())); w.writeheader(); w.writerows(out_rows)
total = sum(counts.values())
print("sum:", total)
for c, n in counts.most_common():
    print(f"{c:35s} {n:4d}  {n/total*100:5.1f}%")
trunc = counts["frameshift"] + counts["nonsense"]
print("TRUNCATING total:", trunc, f"{trunc/total*100:.1f}%")
inframe = sum(v for k,v in counts.items() if k.startswith("in-frame"))
print("IN-FRAME total:", inframe, f"{inframe/total*100:.1f}%")
# review status for missense vs truncating
import collections
rev = collections.defaultdict(Counter)
for r in out_rows:
    grp = "missense" if r["consequence"]=="missense" else ("truncating" if r["consequence"] in ("frameshift","nonsense") else "other")
    rev[grp][r["ReviewStatus"]] += 1
for g in rev: print(g, dict(rev[g]))
