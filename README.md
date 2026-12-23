# TP53 Variant Annotation — a ClinVar portfolio project

**Question:** Among all TP53 variants submitted to ClinVar, how does molecular consequence relate to clinical classification — and where do submitters disagree?

**Why TP53:** it is the gene behind Li-Fraumeni syndrome, and somatic TP53 variants appear constantly in cfDNA / liquid-biopsy work.

## Data

- Source: NCBI ClinVar `variant_summary.txt.gz` (https://ftp.ncbi.nlm.nih.gov/pub/clinvar/tab_delimited/variant_summary.txt.gz)
- Filter: GeneSymbol = TP53, Assembly = GRCh38
- Snapshot: 2026-11-10 — 3,969 TP53 records extracted to `data/tp53_clinvar_grch38.tsv`

## Method

1. **Extract** — stream ClinVar's full summary file in chunks (pandas), keep TP53/GRCh38 records and 14 annotation fields.
2. **Classify consequence** — parse the HGVS protein notation in each record's Name field into missense, frameshift, nonsense, splice-site/region, synonymous, in-frame indel, and other classes, using identical rules across every subset so the sets compare directly.
3. **Compare three sets** — Pathogenic/Likely pathogenic (1,173 records), Uncertain significance (962), and Conflicting classifications (536).
4. **Interpret** — write up what the landscape means, with caveats stated.

## Key findings

| Set | Missense | Truncating (frameshift + nonsense) |
|---|---:|---:|
| Pathogenic / Likely pathogenic (1,173) | 21.8% | 55.7% |
| Uncertain significance (962) | 62% | 8.0% |
| Conflicting classifications (536) | 84.7% | 0.6% |

- **Pathogenicity is mostly loss of function.** 56% of pathogenic TP53 variants are truncating; mechanism alone settles the call, so expert-panel review is rarely needed (4 of 654 truncating records vs 64 of 256 pathogenic missense).
- **Disagreement is a missense phenomenon.** 85% of conflicting-classification records are missense and only 0.6% truncating — the mirror image of the pathogenic set. A VUS is one submitter saying "not enough evidence"; a conflict is two submitters with evidence pulling opposite ways, which only happens where evidence is genuinely arguable.
- **Splice-region variants are the second disputed class** (51 of 536 conflicting): position near an exon boundary is suggestive, not decisive, without RNA data.
- Even "pathogenic synonymous" records (7) sit at exon boundaries — silent at protein level does not mean no effect.

Full write-ups: `results/missense_vs_truncating.md`, `results/conflicting_split.md`. Per-record tables in `results/*.csv`.

## Limitations

- Consequence is parsed from ClinVar's HGVS notation, not a VEP re-annotation; splice-region assignment follows the notation, not transcript-level prediction.
- "Conflicting" is ClinVar's aggregate label; the snapshot does not show each submitter's individual call, so this describes which variant *types* attract disagreement, not who disagreed or by how much.
- Counts are a dated snapshot (2026-11-10) and will drift as ClinVar updates.

## How to run

```bash
python3 annotate_tp53.py      # extract + summary tables/charts
python3 conflicting_split.py   # conflicting-set consequence split
```

Requires Python 3 and pandas. `annotate_tp53.py` expects `data/variant_summary.txt.gz` (download from the ClinVar FTP link above).

## Skills demonstrated

Public database mining (ClinVar), variant classification literacy (ACMG-style categories, ClinVar review status), Python/pandas data wrangling, reproducible documentation, and honest limitation reporting.
