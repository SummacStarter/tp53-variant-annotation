# Hotspot walkthrough — the famous TP53 variants in your own dataset

Source: `data/tp53_clinvar_grch38.tsv` (ClinVar snapshot 2026-11-10, GRCh38, 3,969 TP53 records).
Checked 2026-11-10 (evening, America/Toronto) by grepping the extracted dataset for the three hotspot codons.

## The three classics — all Pathogenic, all expert-panel reviewed

| Variant | HGVS (NM_000546.6) | ClinVar ID | Classification | Review status | Submitters | Position (chr17, GRCh38) |
|---|---|---|---|---|---|---|
| R175H | c.524G>A (p.Arg175His) | 12374 | Pathogenic | reviewed by expert panel | 40 | 7675088, C>T |
| R248Q | c.743G>A (p.Arg248Gln) | 12356 | Pathogenic | reviewed by expert panel | 51 | 7674220, C>T |
| R273H | c.818G>A (p.Arg273His) | 12366 | Pathogenic | reviewed by expert panel | 46 | 7673802, C>T |

All three list Li-Fraumeni syndrome 1 as the top associated condition, with origin germline/somatic.
R248Q has the most submitters of the three (51) — the strongest consensus signal in the set.

## The twist worth noticing (same codon, different verdict)

- **R175C** — c.523C>T (p.Arg175Cys), ID 245851: **Uncertain significance**, also expert-panel reviewed, 14 submitters.
  Same codon as R175H, one base away, different amino-acid change — and ClinVar will not call it pathogenic.
  That is the cleanest illustration in the whole dataset that classification follows the *specific* change, not just the position.

## Two more contrasts at the same codons

- **R248W** (c.742C>T, p.Arg248Trp), ID 12347: Pathogenic, expert-panel, 41 submitters.
- **R273C** (c.817C>T, p.Arg273Cys), ID 43594: Pathogenic/Likely pathogenic, multiple submitters, no conflicts, 30 submitters.
- **Silent changes are not automatically benign:** c.819T>C (p.Arg273=), ID 619925, is *Conflicting classifications*; c.742C>A (p.Arg248=), ID 918353, is Likely benign, single submitter.

## How to do the walkthrough (20 min)

1. Open `data/tp53_clinvar_grch38.tsv`, filter Name for `Arg175His`, `Arg248Gln`, `Arg273His`.
2. For each, read across: ClinicalSignificance → ReviewStatus → NumberSubmitters → PhenotypeList.
3. Compare R175H vs R175C side by side and note what changes (the amino acid, the classification) and what does not (the codon, the expert-panel tier).
4. Next step after this: missense vs truncating split — group the 1,173 pathogenic/likely pathogenic records by variant type and see how much of the pathogenic set is deletions/frameshifts vs missense.

## What this adds to the portfolio story

The hotspots are the rare corner of the dataset where evidence is *strong*: only 191 of 3,969 records are expert-panel reviewed, and these three are among them, with 40–51 submitters each. Most of the dataset rests on a single submitter — the hotspots show what high-confidence ClinVar evidence looks like, and the R175C contrast shows why VUS exists even at a famous codon.
