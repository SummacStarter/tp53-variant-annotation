# Missense vs truncating — the pathogenic TP53 set, split by consequence

Source: `data/tp53_clinvar_grch38.tsv` (ClinVar snapshot 2026-11-10, GRCh38, 3,969 TP53 records).
Set analysed here: the 1,173 records classified **Pathogenic**, **Pathogenic/Likely pathogenic**, **Likely pathogenic**, or **Pathogenic/Likely pathogenic/Pathogenic, low penetrance** — the clean pathogenic set from the first pass (756 + 215 + 201 + 1). The 536 "Conflicting classifications" records are *not* in this split, even though ClinVar's numeric code puts 203 of them in the pathogenic bucket — mixing them in would blur the picture.
Checked 2026-11-14 (America/Toronto) by parsing the HGVS protein notation in each record's `Name` field. Counts verified to sum to 1,173.

## The split

| Consequence | n | % of 1,173 |
|---|---|---:|
| Frameshift | 528 | 45.0% |
| Missense | 256 | 21.8% |
| Splice-site / splice-region | 153 | 13.0% |
| Nonsense (stop-gain) | 126 | 10.7% |
| In-frame deletion | 67 | 5.7% |
| Large genomic deletion/duplication | 16 | 1.4% |
| In-frame delins | 12 | 1.0% |
| Synonymous | 7 | 0.6% |
| In-frame insertion | 3 | 0.3% |
| In-frame duplication | 2 | 0.2% |
| Start-loss | 1 | 0.1% |
| Stop-loss / extension | 1 | 0.1% |
| Unknown (p.?) | 1 | 0.1% |

**Headline: truncating wins by a lot.** Frameshift (528) + nonsense (126) = **654 records, 55.7%** of the pathogenic set — more than half. Missense is second at 256 (21.8%), splice-site third at 153 (13.0%). In-frame changes of all kinds together are 84 (7.2%).

## What that means

- **TP53 pathogenicity is mostly loss of function.** A frameshift or a premature stop codon destroys the protein outright, so ClinVar can call it pathogenic on the mechanism alone. That is why the pathogenic set skews truncating — it is the easiest class to call with confidence.
- **Missense is the hard class, and it shows in the evidence.** Only 86 of the 256 pathogenic missense records (34%) are straight "Pathogenic"; most sit at "Pathogenic/Likely pathogenic" (122). And missense carries most of the expert-panel weight: 64 of 256 missense records (25%) are expert-panel reviewed, versus just 4 of 654 truncating records (0.6%). Truncating variants rarely need an expert panel — 419 of 654 rest on a single submitter, and 575 of 654 are called straight "Pathogenic" anyway, because loss-of-function logic (the PVS1-style argument) does the work.
- **The VUS pile is the mirror image.** Of the 962 Uncertain significance records, 600 (62%) are missense, while only 72 are frameshift and 5 are nonsense. So the variants ClinVar *cannot* call are overwhelmingly missense — a single amino-acid swap whose effect has to be proven case by case, unlike a frameshift. That is the same lesson as the hotspot walkthrough's R175H (pathogenic) vs R175C (uncertain) contrast, now at dataset scale.
- **The 7 "pathogenic synonymous" records are a trap worth knowing.** All seven read as silent at the protein level (e.g. three separate changes all giving p.Thr125=, plus p.Glu224= and p.Gln331=) — but they sit at exon-boundary positions, so they most likely break splicing rather than the amino-acid code. "Synonymous" in the protein notation does not mean "no effect" when the base is the last one of an exon.

## How the classes were assigned (methods, so it can be checked)

Parsed the `(p.…)` protein notation in `Name`:
- `fs` → frameshift; `…Ter` at the end → nonsense; `Ter…ext` / `p.Ter…` → stop-loss/extension; `…=` → synonymous; `p.Aaa123Bbb` (different amino acid) → missense; `del` / `ins` / `delins` / `dup` without `fs` → in-frame.
- No protein notation and an intronic `+`/`−` in the `c.` notation (e.g. `c.920-2A>G`, or a deletion spanning an exon/intron boundary such as `c.283_375+21del`) → splice-site / splice-region. That group is 153: 129 with a plain splice-site notation plus 24 boundary-spanning deletions/duplications/delins with no protein annotation.
- `NC_…` / `GRCh38…` genomic coordinates with no HGVS protein → large genomic deletion/duplication (16).
- One record has `(p.?)` and is left as unknown rather than guessed.

Caveats: this is a ClinVar-notation parse, not a re-annotation with a tool like VEP — a frameshift very near the C-terminus, or a splice variant that in reality preserves the reading frame, would still land in its notation class here. The split describes *what kind of change ClinVar's records carry*, which is the right level for a portfolio write-up; it is not a functional assay result.

## Files

- `results/pathogenic_by_consequence.csv` — all 1,173 records with their assigned consequence
- `results/consequence_x_significance.csv` — consequence × clinical-significance cross-tab

## What this adds to the portfolio story

The first pass said *how many* TP53 variants are pathogenic (1,173 of 3,969). This pass says *what kind* they are: mostly protein-destroying changes, with missense as the minority that needs the most evidence — and the VUS pile proves the point, because it is almost all missense. That is a clean, quotable finding for a clinical-research or bioinformatics application: "In ClinVar's TP53 set, 56% of pathogenic variants are truncating, while 62% of VUS are missense."

Next step after this: the same consequence split for the 536 conflicting-classification records — do they look missense-heavy like the VUS set, or truncating-heavy like the pathogenic set?
