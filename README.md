# #129 Upf31 (IncP-1 plasmid) — independent computational preprint package: operator / base-15 geometry and a three-job (15-model) AlphaFold 3 operator-versus-scrambled DNA test with a template-free control (v1.0.0 public preprint; Zenodo Version DOI 10.5281/zenodo.25703264; Concept DOI 10.5281/zenodo.25703263)

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25703264-brightgreen.svg)](https://doi.org/10.5281/zenodo.25703264)
[![Concept DOI](https://img.shields.io/badge/Concept%20DOI-10.5281%2Fzenodo.25703263-blue.svg)](https://doi.org/10.5281/zenodo.25703263)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0007--7658--6561-A6CE39.svg)](https://orcid.org/0009-0007-7658-6561)

**업데이트: 2026-12-28 11:36 KST** · **Version 1.0.0** · **Resource type: Preprint (computational; not peer reviewed; no wet-lab data)** · **v1.0.0 Version DOI: [10.5281/zenodo.25703264](https://doi.org/10.5281/zenodo.25703264)** · **Concept DOI: [10.5281/zenodo.25703263](https://doi.org/10.5281/zenodo.25703263)** (all versions)
**Author:** Gilboda (@gilboda1), Ph.D. · ORCID [0009-0007-7658-6561](https://orcid.org/0009-0007-7658-6561)
**Status:** public preprint — GitHub [jacobach5025-blip/upf31-129-audit](https://github.com/jacobach5025-blip/upf31-129-audit) · Release [`v1.0.0`](https://github.com/jacobach5025-blip/upf31-129-audit/releases/tag/v1.0.0) (id 500261367) · Zenodo record [25703264](https://zenodo.org/records/25703264) (v1.0.0, Preprint)
**Licence:** code MIT (`LICENSE`) · text, tables, figures CC BY 4.0 (`LICENSE-DATA`) · AF3-derived data under the AlphaFold Server Output Terms of Use (`terms_of_use.md`)
**English manuscript:** [`MANUSCRIPT.md`](MANUSCRIPT.md) · **Korean PDF:** [`MANUSCRIPT_KO.pdf`](MANUSCRIPT_KO.pdf) · **Audit notice:** [`NOTICE.md`](NOTICE.md)

> **AlphaFold Server Output Terms of Use** apply to all AF3-derived numbers and figures (<https://alphafoldserver.com/output-terms>). No AF3 coordinates (mmCIF), full-data JSON, PAE matrices or MSAs are redistributed.

---

## 1. What this package is (and is not)

An independent computational audit of **Claude Conjecture #129** (*The plasmid repressor Upf31 may methylate DNA at a fixed distance outside its binding site*, Version 3, 2026-12-17, <https://conjectures.claude.com/genome-gazing/129>; `content_sha256 157a30a4…b54be8`; status conjecture/Open).

1. **Phase 1 — public-record re-verification** (`results/phase1_headline.json`, `results/sequence_verification.json`, `results/homolog_conservation.json`, `results/novelty_audit.json`): Upf31 sequence and locus (`CP014846.1` complement(17491..18165) = `AMR82478.1`, 224 aa), operator map (16 `ATCG-N₁₀-CGAT` sites; chosen operator 18201–18218 `ATCGTCAGAAATGGCGAT`), base-15 geometry (window position 35, both strands C; 14.5 bp = 1.38 turn ≈ 49 Å from the operator centre), DPPY 92–95 and F185/R186 conservation in 127 UniProt IPR012327 homologs, AFDB v6 pLDDT and template records (2DPM, 2G1P, 4RTQ, 1YF3 — all N6-adenine MTase), scoped prior-audit ledger (0 teams in the searched public indexes; X not searched).
2. **Phase 2 — AF3, three complex jobs × 5 models = 15 models**:
   - `op` — operator 40 bp dsDNA (`CP014846.1:18190–18229`), `useStructureTemplate: true`, seed **129001**;
   - `opnt` — the same complex, `useStructureTemplate: false`, seed **129004** (template-free control; no `templates/` directory);
   - `sc` — composition-matched scrambled 40 bp dsDNA, template on, seed **129002**.

**Chain identity (verified, not assumed).** For every model the mmCIF `label_asym_id` chains were reconstructed from coordinates and asserted against the expected sequences: **A = Upf31 (224 aa, MET…AVE; 1797 heavy atoms; 224 tokens) · B = 40 nt plus-strand DNA (827 atoms; 40 tokens) · C = 40 nt complementary DNA (815 atoms; 40 tokens)**. `scripts/01_analyze_af3_10models.py` asserts this for all 15 models before any metric is computed.

**It does NOT claim** that Upf31 binds the operator (absolute ipTM 0.30–0.42 template-free, 0.35–0.36 template-on is low-to-moderate confidence); that base 15 is directly methylated by Upf31's DPPY loop (the base is ≥16.6 Å from DPPY, ≥17.85 Å from D92); which strand's base-15 C is the substrate (orientation 6 forward / 4 flipped); or that the conjecture's bisulfite/PacBio/nanopore statistics and 824-lineage covariation were reproduced (**[미확인]**). See `NOTICE.md` §5 and `MANUSCRIPT.md` §5.

---

## 2. Headline results

### 2.1 Phase 1 — sequence, operator, base 15, conservation, templates (Figure 2)

- **Upf31 / locus.** `CP014846.1` (*Cupriavidus nantongensis* X1 plasmid, 60,711 bp) `complement(17491..18165)` = `AMR82478.1` (224 aa; UniProt `A0A142JWL6`; RefSeq `WP_062804243.1`; REBASE 143292). CDD **Dam (COG0338) 2–167**; InterPro IPR012327; motif IV **DPPY 92–95**. Second plasmid pBP136 (`NZ_OR146256.1`, 42,389 bp): 224-aa Upf31 at 15812–16486 (+), 89.7 % identical, F/R at 185/186, 16 operators.
- **Operator map.** **16** `ATCG-N₁₀-CGAT` sites on `CP014846.1` (11099, **18201**, 18245, 30763, 34679, 34711, 34757, 38125, 38153, 38197, 38243, 44945, 44973, 59586, 59635, 59673); arrays 38125–38243 (28·44·46 bp), 59586–59673 (49·38), nested 18201→18245 (44 bp). Chosen operator **18201–18218** is **36 bp upstream** of the `upf31` start codon.
- **Base-15 geometry.** centre 20.5; operator 3′ end 18218 → 5 bp spacer → base 15 at **window position 35 on both strands: plus-orientation C (genome 18224) and minus-orientation C (genome 18195; plus strand G)**; centre→base-15 = **14.5 bp = 1.38 turn ≈ 49 Å**. 14 base-15 C's on CP014846 (11 plus, 3 minus); 11 on pBP136.
- **Conservation (127 UniProt IPR012327 homologs).** DPPY: D 127/127, P 127/127, P 126/127, Y 127/127. **F185 aromatic 125/127 (98.4 %)** (F 80, Y 45); **R186 Arg 71/127 (55.9 %)** (T 24, I 17, N 14, K 1); at ≥90 % identity (n=11) F185 11/11, R186 11/11, D92 11/11.
- **AFDB model `AF-A0A142JWL6-F1` v6.** 224 aa, mean pLDDT **89.78**, median 93.38, 70.5 % ≥90; helix **184–199** contains F185 (84.2) / R186 (86.7); `_ma_template_details` = **2DPM (DpnM), 2G1P / 4RTQ (E. coli Dam), 1YF3 (T4 Dam)** — all N6-adenine MTases (circular fold evidence).
- **AF3 templates.** `op` and `sc`: 4 hits each — **2DPM ×2 (query 2–84, 51–170), 7M6B ×2 (query 1–79, 56–177)** (7M6B = Mcbe1 MTase); protein-only, no DNA template. `opnt`: **no templates/ directory, 0 hits**; no `_ma_template` rows in any of the 15 mmCIF files.
- **Prior audits.** 0 teams (Zenodo incl. all 36 "Claude Conjectures" records, GitHub repos+issues, Europe PMC, OpenAlex, web; 2026-12-27; X not searched). Not a priority claim.

### 2.2 AF3 — three jobs, 15 models (Figures 1, 3, 4)

| Metric | `op` operator, template on (129001) | `opnt` operator, template-free (129004) | `sc` scrambled (129002) | Separation |
| --- | --- | --- | --- | --- |
| ipTM | **0.35–0.36** | **0.30–0.42** (m0 **0.42**) | **0.12–0.14** | complete 5/5 (both operator jobs) |
| pTM | 0.76–0.77 | 0.75–0.78 | 0.67–0.68 | complete 5/5 |
| chain-pair ipTM A–B / A–C | 0.34–0.35 / 0.33–0.35 | 0.28–0.40 / 0.29–0.41 | 0.04–0.08 / 0.04–0.08 | complete 5/5 |
| chain-pair ipTM B–C (duplex) | 0.40–0.44 | 0.40–0.44 | 0.33–0.39 | — |
| PAE min A→DNA (A→B/A→C entries) | **5.40–5.84 Å** | **5.47–6.56 Å** | **23.13–31.23 Å** | complete 5/5 |
| PAE min DNA→A (B→A/C→A entries) | **9.38–10.61 Å** | **8.31–11.08 Å** | **27.14–31.59 Å** | complete 5/5 |
| A pLDDT all-atom / Cα | **88.74–90.13** / 92.18–93.45 | **88.39–88.78** / 91.89–92.26 | **86.46–87.70** / 90.43–91.57 | complete 5/5 |
| DNA pLDDT (B+C) | **58.66–62.51** | **57.89–61.08** | **55.45–57.82** | complete 5/5 |
| contacts <4 Å (atom pairs) | **119–170** (5/5) | **100–132** (5/5) | 100 (m0), 65 (m1), **0 (m2–m4)** | complete 5/5 vs 0; > m0–m1 |
| sub-2 Å atom pairs | 5–11 | 2–4 | 8 (m0), 0 (m1–m4) | — |
| F185–DNA min | 2.23–2.51 Å | 1.67–2.50 Å | 2.48 / 2.79 / 21.69 / 98.37 / 93.55 Å | — |
| R186–DNA min | 3.24–3.61 Å | 2.69–3.00 Å | 3.51 / 3.73 / 18.16 / 99.46 / 92.73 Å | — |
| DPPY→near base-15 nucleotide | 10.55–12.44 Å | 12.59–14.60 Å | 25.45–119.43 Å | — |
| DPPY→near base-15 base | 16.62–18.35 Å | 18.25–20.49 Å | 26.29–122.46 Å | — |
| DPPY→far base-15 nucleotide | 85.66–90.84 Å | 84.76–91.41 Å | 62.28–208.19 Å | — |
| orientation (forward / flipped) | 4 / 1 | 2 / 3 | — | 6 F / 4 FLIP over 10 |

- **Template-free control reproduces the operator signal 5/5** (`opnt` has the single highest ipTM 0.42 and lowest DNA→A PAE 8.31 Å of all 15 models): the Phase-1 template-circularity concern does not extend to DNA docking. Template-on vs template-free are not different distributions (mean ipTM 0.354 vs 0.346; PAE A→DNA 5.63 vs 5.58 Å).
- **Same interface in 10/10 operator models:** contact residues in three segments — 10–14, 155–160, 184–197 (C-terminal helix). Base contacts are at the operator ends (window 12–15 and 25–28); **base-15 position 35 is never base-contacted in any of the 15 models** (nearest atom R157 main-chain O, 5.11–8.10 Å).
- **F185/R186 at base 9 / base 7:** F185 contacts operator position 12 (base pair 9) at 1.67–2.58 Å all-atom (2.45–2.95 Å base-only) and position 13 (base pair 8) at 2.06–2.95 Å; R186 sits at base 7 (C27 or B27; base-only 2.69–3.61 Å in 9/10 operator models) — matching the conjecture's Phe185↔base 9, Arg186↔base 7 placement.
- **R157 loop on the base-15 phosphate:** in `op`, R157 main chain sits at 0.61–1.33 Å from the near base-15 nucleotide's sugar-phosphate (5–11 pairs <2 Å; 2–5 pairs <1.5 Å) although AF3 reports `has_clash = 0.0`. In `opnt` there are 2–4 sub-2 Å pairs (1.08–1.94 Å), at the base-15 nucleotide in m0, m3, m4.
- **DPPY is on the base-15 side but far from the base:** DPPY→near base-15 nucleotide 10.55–14.60 Å, →base 16.62–20.49 Å, D92→base 17.85–21.58 Å; far side 84.76–91.41 Å. No direct methyl-transfer geometry (~3–4 Å) in the static model.
- **Orientation ambiguity:** 6/10 forward (DPPY faces plus-strand base-15 C, B35: `op` m1–m4, `opnt` m0–m1) and 4/10 flipped 180° (DPPY faces minus-strand base-15 C, C35: `op` m0, `opnt` m2–m4). Both strands' base-15 is C, so AF3 cannot say which C is modified.
- **Scrambled m0–m1** touch the same C-terminal helix but on scrambled bases (F185 contacts B29–30 / C7–8) with 100/65 contact pairs and low confidence (ipTM 0.13–0.14; pair ipTM 0.07–0.08); m2–m4 make no contact (10.94–63.95 Å).

**Figures**
- **Figure 1** — `figures/fig1_af3_10model_benchmark.png` (300 dpi, 3840 px wide): (A) global ipTM/pTM, (B) chain-pair ipTM A–B, A–C, B–C, (C) PAE min A→DNA and DNA→A, (D) pLDDT protein A (all-atom / Cα) and DNA — 3 jobs × 5 models.
- **Figure 2** — `figures/fig2_phase1_sequence_geometry.png` (300 dpi): (A) 40 bp operator window schematic (operator 12–29, base-15 sites 35), (B) homolog conservation (DPPY, F185, R186; 127 homologs), (C) AFDB per-residue pLDDT, (D) CP014846.1 operator map (16 sites) and template hits.
- **Figure 3** — `figures/fig3_dna_interface_contacts.png` (300 dpi): (A) contact-footprint heatmap (residues × 15 models), (B) base-level contact map (DNA position × model; base-15 site 35 never base-contacted), (C) F185/R186 to operator base-pair shell k, (D) contacts <4 Å and sub-2 Å pairs per model.
- **Figure 4** — `figures/fig4_base15_geometry.png` (300 dpi): (A) DPPY→near/far base-15 nucleotide and base, (B) D92→base-15 base, (C) closest protein atom to base-15 base / nucleotide, (D) orientation split.

---

## 3. Package map

| Path | Content |
| --- | --- |
| `MANUSCRIPT.md` | Full English manuscript (abstract, methods, results, discussion, limitations, references, Appendix A 15-model table, Appendix B verdict table, Appendix C glossary) |
| `MANUSCRIPT_KO.pdf` | Korean manuscript PDF (ReportLab, Noto Sans/Serif KR; cover, document information table, version history, header/footer with `업데이트` stamp, all four figures and tables) |
| `README.md` | This file |
| `CITATION.cff` | Citation metadata (author: Gilboda (@gilboda1), Ph.D.; ORCID 0009-0007-7658-6561; v1.0.0; Version DOI 10.5281/zenodo.25703264; Concept DOI 10.5281/zenodo.25703263) |
| `NOTICE.md` | Attribution, AI-collaboration notice, prior-work respect, AF3 terms, what the package does NOT claim |
| `LICENSE`, `LICENSE-DATA` | MIT (code) · CC BY 4.0 (text, tables, figures) |
| `terms_of_use.md` | AlphaFold Server Output Terms of Use (verbatim copy) |
| `inputs/` | AF3 job-request JSONs — `af3_upf31_129_operator_complex_40bp.json` (129001), `af3_upf31_129_scrambled_complex_40bp.json` (129002), `af3_upf31_129_operator_complex_40bp_notemplate.json` (129004), `af3_upf31_129_monomer_notemplate.json` (129003, prepared not submitted); `UPF31_129_sequences_verified.fasta`; `UPF31_129_sequence_metadata.json`; `README_inputs.md` |
| `scripts/00_phase1_headline.py` | Packages Phase-1 numbers → `results/phase1_headline.json` (reads packaged Phase-1 JSONs; optional `--raw-root` for AFDB per-residue pLDDT / template rows) |
| `scripts/01_analyze_af3_10models.py` | Recomputes all 15-model metrics, chain-identity assertions, contacts, orientation, base-15 distances, templates → `results/` (auto-detects the optional template-free job → 15 models; script/filename keeps the original `10models` stem) |
| `scripts/02_make_fig1_benchmark.py` | Figure 1 |
| `scripts/03_make_fig2_phase1.py` | Figure 2 |
| `scripts/04_make_fig3_interface.py` | Figure 3 |
| `scripts/05_make_fig4_base15.py` | Figure 4 |
| `scripts/06_build_ko_pdf.py` | Builds `MANUSCRIPT_KO.pdf` (needs Noto KR fonts in `reports/assets/fonts/`) |
| `scripts/README.md` | Script order, chain-mapping note, dependencies |
| `results/af3_10model_table.csv` / `.json` | 15-model (3 jobs × 5) table — filename keeps the original `10model` stem; 15 rows (op · opnt · sc) + per-residue min distances, base min distances, sub-2 Å pairs, templates, input checks |
| `results/af3_summary.json` | Per-job ranges, pred-vs-shuffle comparison, template-free comparison, orientation summary |
| `results/verified_numbers.json` | Chain-map evidence, ranges, comparison, SHA-256 of tables |
| `results/phase1_headline.json` | Phase-1 headline numbers (operators, base 15, conservation, AFDB pLDDT, templates, novelty ledger) |
| `results/sequence_verification.json`, `homolog_conservation.json`, `novelty_audit.json`, `zenodo_cc36_list.json` | Phase-1 per-topic results (as produced 2026-12-27 KST) |
| `figures/` | `fig1…`, `fig2…`, `fig3…`, `fig4…` each as `.png` (300 dpi) and `.pdf` |

Raw AF3 outputs are **not** in this package (AlphaFold Server Output Terms of Use). The analysis script defaults to `../../research/upf31-129` (`--af3-root` to override).

---

## 4. Reproduction

```bash
cd publish/upf31-129-audit
python3 scripts/00_phase1_headline.py
python3 scripts/01_analyze_af3_10models.py --af3-root ../../research/upf31-129
python3 scripts/02_make_fig1_benchmark.py
python3 scripts/03_make_fig2_phase1.py
python3 scripts/04_make_fig3_interface.py
python3 scripts/05_make_fig4_base15.py
python3 scripts/06_build_ko_pdf.py
```

Requirements: Python 3.12, `numpy>=1.24`, `pandas>=2.0`, `matplotlib>=3.7`, `reportlab>=4.0`, `pymupdf>=1.24` (see `requirements.txt`).

If the optional template-free folder `research/upf31-129/af3_operator_40bp_notemplate/` is present, `01_analyze_af3_10models.py` detects it and includes the job automatically (15 rows). Further jobs can be added the same way in `OPTIONAL_JOBS`.

---

## 5. Limitations in one paragraph

(1) **No wet-lab data / no methylation chemistry** — AF3 is a static structural prediction; the base-15 base is ≥16.6 Å from DPPY and ≥17.85 Å from D92, so direct methyl transfer by Upf31's own DPPY pocket is not supported geometrically. (2) **Absolute confidence is low-to-moderate**: ipTM 0.30–0.42 (opnt) / 0.35–0.36 (op) vs 0.12–0.14 (sc); only the relative contrast is strong. (3) **One seed per job** (129001, 129002, 129004): 5 models per job are not independent replicates; the complete-separation permutation probability (two-sided 0.0079) is descriptive. (4) **Orientation ambiguity**: 6/10 forward, 4/10 flipped; which strand's base-15 C is adjacent to DPPY is not fixed. (5) `useStructureTemplate: true` in `op` and `sc` (templates 2DPM, 7M6B; no DNA template); the template-free `opnt` removes template circularity for DNA docking. (6) **Sub-2 Å contacts with `has_clash = 0.0`** (R157 on the base-15 nucleotide phosphate, 0.61–1.33 Å in `op`; 1.08–1.94 Å in `opnt`). (7) **Only one 40 bp DNA length and one scrambled sequence** were tested — no operator mutant, no base-15 variant, no SAM/SAH. (8) **Phase 1 non-reproduced [미확인]**: bisulfite 31 %, PacBio 96/99, nanopore 57 % vs 12 %, 32,766-C scan, 824-lineage covariation, ESMFold2 6/8. (9) Prior-audit search covers only the enumerated public indexes; not a priority claim. (10) Monomer template-free job 129003 prepared but not submitted.

---

**Suggested citation:** Gilboda (@gilboda1), Ph.D. *Independent computational audit of Claude Conjecture #129 — IncP-1 plasmid repressor Upf31: operator / base-15 geometry, a three-job (15-model) AlphaFold 3 operator-versus-scrambled DNA test with a template-free control, and the distance to the catalytic DPPY loop.* Version 1.0.0, 2026-12-28 (업데이트: 2026-12-28 11:36 KST). Zenodo v1.0.0 Version DOI [10.5281/zenodo.25703264](https://doi.org/10.5281/zenodo.25703264) (Concept DOI [10.5281/zenodo.25703263](https://doi.org/10.5281/zenodo.25703263); record <https://zenodo.org/records/25703264>); GitHub Release v1.0.0 (<https://github.com/jacobach5025-blip/upf31-129-audit/releases/tag/v1.0.0>); ORCID 0009-0007-7658-6561.
