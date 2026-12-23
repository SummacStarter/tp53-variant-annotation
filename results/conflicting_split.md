# The conflicting set — same split, opposite picture

Source: `data/tp53_clinvar_grch38.tsv` (ClinVar snapshot 2026-11-10, GRCh38, 3,969 TP53 records).
Set analysed here: the 536 records whose ClinicalSignificance is **Conflicting classifications of pathogenicity** — submitters looked at the same variant and disagreed. Same HGVS-notation parsing rules as `missense_vs_truncating.md`, so the two splits are directly comparable. Checked 2026-11-15 (America/Toronto). Counts verified to sum to 536.

## The split

| Consequence | n | % of 536 |
|---|---:|---:|
| Missense | 454 | 84.7% |
| Splice-site / splice-region | 51 | 9.5% |
| Synonymous | 19 | 3.5% |
| In-frame deletion | 5 | 0.9% |
| Frameshift | 3 | 0.6% |
| In-frame delins | 2 | 0.4% |
| Other / unclassified | 2 | 0.4% |

**Truncating total: 3 records (0.6%).** In-frame changes of all kinds: 7 (1.3%). There are no nonsense (stop-gain) records in the conflicting set at all.

## The three-way comparison

| Set | Missense | Truncating |
|---|---:|---:|
| Pathogenic / Likely pathogenic (1,173) | 21.8% | 55.7% |
| Uncertain significance (962) | 62% | 8.0% |
| **Conflicting (536)** | **84.7%** | **0.6%** |

## What that means

- **Disagreement is a missense phenomenon.** The more a variant class depends on judgement rather than mechanism, the more submitters split. Truncating variants are almost never disputed (3 of 536): a frameshift's loss-of-function logic settles the call the same way for everyone, which is exactly why the pathogenic set is 56% truncating and why none of those records needed an expert panel to agree.
- **The conflicting set is even more missense-heavy than the VUS set** (84.7% vs 62%). That ordering makes sense: a VUS is one submitter saying "not enough evidence"; a conflict is two submitters with evidence pulling opposite ways, and that only happens where the evidence is genuinely arguable, which is single amino-acid changes.
- **Splice-region variants are the second disputed class** (51 records, 9.5%): position near an exon boundary is suggestive but not decisive without RNA data, so reasonable labs land on different sides.
- All 454 conflicting missense records carry the review status "criteria provided, conflicting classifications" — these are not data-entry accidents; they are criteria-based disagreements.

## Files

- `results/conflicting_by_consequence.csv` — all 536 records with their assigned consequence
- Script: `conflicting_split.py` (project root) — rerunnable against the snapshot

Caveats: same as the P/LP split — a ClinVar-notation parse, not a VEP re-annotation. "Conflicting" is ClinVar's aggregate label; the snapshot does not show each submitter's individual call, so this describes which variant *types* attract disagreement, not who disagreed or by how much.

## Portfolio line

"In ClinVar's TP53 set, disagreement is almost entirely a missense phenomenon: 85% of conflicting-classification records are missense and only 0.6% are truncating, the mirror image of the pathogenic set."
