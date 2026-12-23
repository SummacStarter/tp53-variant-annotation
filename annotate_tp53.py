#!/usr/bin/env python3
"""Extract TP53 variants from ClinVar's variant_summary and summarize them.

Steps: filter (gene + assembly) -> save dataset -> summary tables -> charts.
Re-runnable whenever ClinVar updates the file.
"""
import pandas as pd

SRC = "data/variant_summary.txt.gz"
OUT_TSV = "data/tp53_clinvar_grch38.tsv"
RES = "results"

KEEP = ["VariationID", "Name", "Type", "ClinicalSignificance", "ClinSigSimple",
        "ReviewStatus", "NumberSubmitters", "PhenotypeList", "OriginSimple",
        "Chromosome", "Start", "Stop", "ReferenceAlleleVCF", "AlternateAlleleVCF"]

frames = []
for chunk in pd.read_csv(SRC, sep="\t", compression="gzip", chunksize=250_000,
                         usecols=lambda c: c in KEEP + ["GeneSymbol", "Assembly"],
                         dtype=str, low_memory=False):
    hit = chunk[(chunk["GeneSymbol"] == "TP53") & (chunk["Assembly"] == "GRCh38")]
    if len(hit):
        frames.append(hit[KEEP])

df = pd.concat(frames, ignore_index=True)
df.to_csv(OUT_TSV, sep="\t", index=False)
print(f"TP53 GRCh38 records: {len(df):,}")

def save(series, name, header):
    series.to_csv(f"{RES}/{name}", header=[header])
    print(f"\n== {name} ==\n{series.to_string()}")

save(df["ClinicalSignificance"].value_counts(), "by_clinical_significance_text.csv", "n")
# ClinSigSimple is coded: 1 = pathogenic/likely pathogenic, 0 = benign/likely
# benign, -1 = uncertain/conflicting/other (per ClinVar's variant_summary docs)
sig_label = {"1": "Pathogenic / Likely pathogenic", "0": "Benign / Likely benign",
             "-1": "Uncertain / conflicting / other"}
save(df["ClinSigSimple"].astype(str).map(sig_label).value_counts(),
     "by_clinical_significance.csv", "n")
save(df["Type"].value_counts(), "by_variant_type.csv", "n")
save(df["ReviewStatus"].value_counts(), "by_review_status.csv", "n")

ct = pd.crosstab(df["Type"], df["ClinSigSimple"])
ct.to_csv(f"{RES}/type_x_significance.csv")
print(f"\n== type_x_significance ==\n{ct.to_string()}")

pheno = (df["PhenotypeList"].dropna()
         .str.split("|").explode().str.strip())
pheno = pheno[~pheno.isin(["not provided", "not specified", "-"])]
save(pheno.value_counts().head(15), "top_conditions.csv", "n")

try:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    s = df["ClinSigSimple"].astype(str).map(sig_label).value_counts()
    fig, ax = plt.subplots(figsize=(9, 4.5))
    s.plot.bar(ax=ax, color="#4C72B0")
    ax.set_ylabel("Variants")
    ax.set_xlabel("")
    ax.set_title("TP53 variants in ClinVar (GRCh38) by clinical significance")
    plt.tight_layout()
    plt.savefig(f"{RES}/significance_chart.png", dpi=150)
    print("\nchart saved: results/significance_chart.png")
except ImportError:
    print("\nmatplotlib not available - tables only")
