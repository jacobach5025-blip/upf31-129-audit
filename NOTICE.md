# NOTICE — attribution, AF3 terms, prior-work respect and licence scope

**Version 1.0.0 · 업데이트: 2026-12-28 11:36 KST**

> **Status note.** This is a **public preprint package** — GitHub [jacobach5025-blip/upf31-129-audit](https://github.com/jacobach5025-blip/upf31-129-audit) (Release [`v1.0.0`](https://github.com/jacobach5025-blip/upf31-129-audit/releases/tag/v1.0.0), id 500261367; single commit `5d5287f`) · Zenodo record [25703264](https://zenodo.org/records/25703264) (v1.0.0 Version DOI [10.5281/zenodo.25703264](https://doi.org/10.5281/zenodo.25703264); Concept DOI [10.5281/zenodo.25703263](https://doi.org/10.5281/zenodo.25703263); resource type Preprint). **Three** AlphaFold Server complex jobs were executed by the author (each 5 models, 15 models in total): (i) `UPF31_129_operator_complex_40bp` — Upf31 (224 aa) + operator 40 bp dsDNA (`CP014846.1:18190–18229`), `useStructureTemplate: true`, seed **129001**; (ii) `UPF31_129_operator_40bp_notemplate` — the same complex, `useStructureTemplate: false`, seed **129004** (template-free; no `templates/` directory); (iii) `UPF31_129_scrambled_complex_40bp` — Upf31 + composition-matched scrambled 40 bp dsDNA, template on, seed **129002**. The monomer template-free input (`af3_upf31_129_monomer_notemplate.json`, seed 129003) was prepared but **not submitted**.

## 1. Scope

This package is the record of a computational preprint prepared on 2026-12-28 (KST) that independently audits Claude Conjecture #129 (the plasmid repressor Upf31 may methylate DNA at a fixed distance outside its binding site). It contains no new wet-lab data and has not been peer reviewed. **Author:** Gilboda (@gilboda1), Ph.D. · **ORCID:** [0009-0007-7658-6561](https://orcid.org/0009-0007-7658-6561). **Status:** public preprint — GitHub Release v1.0.0 (id 500261367) · Zenodo record 25703264 (Version DOI [10.5281/zenodo.25703264](https://doi.org/10.5281/zenodo.25703264); Concept DOI [10.5281/zenodo.25703263](https://doi.org/10.5281/zenodo.25703263)).

## 2. AI collaboration notice

The analysis scripts, figures, manuscript text and this notice were prepared by Gilboda (@gilboda1), Ph.D., working with an AI research assistant (Claude-based agent, Anthropic) in the Gilboda one-person laboratory as a computational and editorial aid. All quantitative statements are traceable to the scripts in `scripts/` and the JSON/CSV files in `results/` and can be recomputed from public data and the local raw AF3 outputs. The author is responsible for all scientific claims, interpretations and errors. AI tools were not authors and are not listed as such.

## 3. Prior independent work — respect and citation

Conjecture #129 was searched in public indexes on 2026-12-27 (GitHub repository and issue search, Zenodo including all 36 "Claude Conjectures" records, Europe PMC, OpenAlex, web); **no prior independent audit was found (0 teams)** within those indexes (X not searched). This is a scoped index statement, not a priority claim. We explicitly acknowledge:

- **Anthropic** — *Claude Conjectures — Conjecture #129: The plasmid repressor Upf31 may methylate DNA at a fixed distance outside its binding site*, Version 3, 17 Dec 2026, <https://conjectures.claude.com/genome-gazing/129> (status conjecture/Open; content_sha256 157a30a4…b54be8).
- **Elg, C.A. et al.** — *Mol. Biol. Evol.* **42**(4), msaf062 (2025), doi:10.1093/molbev/msaf062 — Upf31 as a repressor of its own transcription and the plasmid regulatory circuit; cloned Upf31 alone gave no detectable methylation in *E. coli*.
- **NCBI** — `CP014846.1` (*Cupriavidus nantongensis* X1 plasmid, 60,711 bp), `AMR82478.1`, `NZ_OR146256.1` (pBP136, 42,389 bp), `WP_062804243.1`, `WP_011666394.1`; **UniProt** — `A0A142JWL6` / `A0A4D4JHJ0`; **InterPro** — IPR012327 (MeTrfase_D12), IPR029063; **REBASE** — 143292.
- **AlphaFold DB** model v6 `AF-A0A142JWL6-F1`; **RCSB PDB** — 2DPM (DpnM), 2G1P, 4RTQ (*E. coli* Dam–DNA), 1YF3 (T4 Dam–DNA), 7M6B (Mcbe1; Alexander et al. *Proteins* **89**, 1647–1672, 2021).
- **Horton et al. (2006)** and **Bheemanaik et al. (2006)** — motif IV DPPY / flipped-adenine pocket (as cited in the Phase-1 audit).
- **Abramson, J. et al.** — *Nature* **630**, 493–500 (2024) — AlphaFold 3.

Prior-work files were read for comparison only; their content remains under their authors' terms, and nothing from them is relicensed here.

## 4. AlphaFold terms and AF3 status

- **AlphaFold Server output (three completed complex jobs: `UPF31_129_operator_complex_40bp`, seed 129001, 5 models; `UPF31_129_operator_40bp_notemplate`, seed 129004, 5 models; `UPF31_129_scrambled_complex_40bp`, seed 129002, 5 models — 15 models total).** The summary confidence metrics (ipTM/pTM, chain-pair ipTM, chain-pair PAE minimum, fraction_disordered, has_clash), pLDDT values, distances, contacts, orientation and base-15 statistics reported in `MANUSCRIPT.md`, `MANUSCRIPT_KO.pdf`, `results/af3_10model_table.csv`, `results/af3_10model_table.json`, `results/af3_summary.json`, `results/verified_numbers.json` and `figures/fig1…`, `fig3…`, `fig4…` are derived from AlphaFold Server output and remain subject to the **AlphaFold Server Output Terms of Use** (`terms_of_use.md`; <https://alphafoldserver.com/output-terms>). Our use is non-commercial academic research with open publication; no commercial use, no automated ligand-docking, no model training. **No AF3 output coordinates (CIF), full_data JSON, PAE matrices or MSAs are redistributed.** AF3 reports neither ΔΔG nor binding affinity. AF3 does not prove binding or catalysis: **in vitro operator binding and methylation were not tested**.
- **Chain identity.** For every model the output mmCIF `label_asym_id` chains were reconstructed and asserted: **A = Upf31 (224 aa, MET…AVE; 224 tokens), B = 40 nt plus-strand DNA (40 tokens), C = 40 nt complementary DNA (40 tokens)**; heavy atoms 1797 / 827 / 815. All numbers use this verified mapping.
- **AlphaFold Server inputs.** The three complex job-request JSONs in `inputs/` are identical (parsed JSON equality) to the submitted `job_request.json` files (names, seeds 129001/129002/129004, protein 224 aa, DNA sequences, `useStructureTemplate` true/true/false, dialect alphafoldserver v3; checked by `scripts/01_analyze_af3_10models.py`, `results/verified_numbers.json → input_checks`). Submitting AF3 jobs requires compliance with the AlphaFold Server Output Terms of Use. The AF3 template hits (op and sc, identical) were **2DPM ×2 (query 2–84, 51–170) and 7M6B ×2 (query 1–79, 56–177)** covering protein residues only — no DNA template; `opnt` had **no templates/ directory** (template-free) and no `_ma_template` rows appear in any of the 15 mmCIF files.
- **Public databases.** UniProt/UniParc, InterPro, AlphaFold DB v6, RCSB PDB, NCBI RefSeq/GenBank were queried on 2026-12-27 and remain subject to their providers' terms. No individual-level human data are involved.

## 5. What this package does NOT claim

1. No priority claim ("first audit" beyond the scoped 0-team statement for the searched indexes; X not searched).
2. No claim that Upf31 binds the operator: absolute ipTM is 0.30–0.42 (template-free) and 0.35–0.36 (template-on) — low-to-moderate confidence; only the operator-vs-scrambled relative contrast is strong.
3. No claim that base 15 is directly methylated by Upf31's DPPY loop: the base-15 base is ≥16.6 Å from DPPY and ≥17.85 Å from D92 in all 10 operator models (no direct methyl-transfer geometry); no SAM/SAH, no chemistry, no partner enzyme modelled.
4. No claim about which strand's base-15 C is modified: orientation is 6 forward / 4 flipped (operator pseudo-palindrome).
5. No claim that the conjecture's operational statistics (bisulfite 31 %, 13,838 reads; 32,766-C scan; PacBio 96/99; nanopore 57 % vs 12 %; 149/7,808; 824-lineage covariation and held-out 74/76, 77/77) were reproduced — they are **[미확인]**.
6. No claim that the five models of a job are independent replicates (one seed per job).
7. No claim that the AF3 interfaces are clash-free: sub-2 Å heavy-atom contacts occur (0.61–1.33 Å in `op` at the base-15 nucleotide phosphate with R157; 1.08–1.94 Å in `opnt`; 0.81 Å in `sc` m0) although AF3 reports `has_clash = 0.0` in all 15 models.
8. No claim that the fold itself is template-free in `op`/`sc`: AF3 templates 2DPM/7M6B cover protein residues 1–177; the template-free job `opnt` addresses DNA docking, not the fold.
9. No wet-lab or clinical claim; not medical advice.

## 6. Licences

- **Code** (`scripts/`): MIT Licence — `LICENSE`.
- **Manuscript, derived results, figures and AF3 input JSONs** (`MANUSCRIPT.md`, `MANUSCRIPT_KO.pdf`, `results/`, `figures/`, `inputs/`): Creative Commons Attribution 4.0 International — `LICENSE-DATA`, except that AlphaFold Server output (and derivatives thereof) remains subject to the AlphaFold Server Output Terms of Use (§4).
- **Source data** remain subject to their providers' terms. No individual-level human data are redistributed.

---

**업데이트: 2026-12-28 11:36 KST** · v1.0.0 · published preprint · Version DOI 10.5281/zenodo.25703264 (Concept DOI 10.5281/zenodo.25703263) · Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561
