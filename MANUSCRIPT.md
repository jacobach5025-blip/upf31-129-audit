# Independent computational audit of Claude Conjecture #129 — IncP-1 plasmid repressor Upf31: operator / base-15 geometry, a three-job (15-model) AlphaFold 3 operator-versus-scrambled DNA test with a template-free control, and the distance to the catalytic DPPY loop

**업데이트: 2026-12-28 11:36 KST** · **Version 1.0.0 — published (Release v1.0.0 · Zenodo record 25703264)** · **Resource type: Preprint (computational; not peer reviewed; no wet-lab data)**
**Author:** Gilboda (@gilboda1), Ph.D. · ORCID [0009-0007-7658-6561](https://orcid.org/0009-0007-7658-6561)
**DOI:** [10.5281/zenodo.25703264](https://doi.org/10.5281/zenodo.25703264) (v1.0.0 Version DOI; Concept DOI [10.5281/zenodo.25703263](https://doi.org/10.5281/zenodo.25703263); Zenodo record <https://zenodo.org/records/25703264>)
**Licence:** code MIT (`LICENSE`) · text, tables, figures CC BY 4.0 (`LICENSE-DATA`) · AlphaFold Server output under the AlphaFold Server Output Terms of Use (`terms_of_use.md`)
**Companion files:** `README.md` · `MANUSCRIPT_KO.pdf` (Korean typeset version) · `results/` · `figures/` · `scripts/` · `inputs/`

> **AlphaFold Server Output Terms of Use** apply to all AF3-derived numbers and figures (<https://alphafoldserver.com/output-terms>). No AF3 output coordinates (mmCIF), full-data JSON, PAE matrices or MSAs are redistributed.

---

## Abstract

**Background.** Claude Conjecture #129 (Version 3, 2026-12-17, <https://conjectures.claude.com/genome-gazing/129>; `content_sha256 157a30a4…b54be8`; status conjecture/Open) asks whether *"the plasmid repressor Upf31 may methylate DNA at a fixed distance outside its binding site"*. In IncP-1 plasmids, the 15th base from the centre of an 18-bp `ATCG-N₁₀-CGAT` operator — whether adenine or cytosine — is reported as frequently modified in public bisulfite, PacBio and nanopore reads, and the C-terminal helix residues Phe185 and Arg186 are reported to co-vary with operator bases 9 and 7. Upf31 is annotated as an N6-adenine methyltransferase (Dam family) with the catalytic motif IV `DPPY` at residues 92–95, yet cloned Upf31 alone gave no detectable methylation in *E. coli* [2]. We audited what public records and AlphaFold 3 (AF3, AlphaFold Server) can test.

**Methods.** *Phase 1 (public-record re-verification):* GenBank/RefSeq/UniProt/InterPro/AFDB records, operator regex scan of the 60,711 bp plasmid `CP014846.1` and of `NZ_OR146256.1` (pBP136), base-15 geometry, motif and homolog conservation (127 UniProt IPR012327 homologs, 200–245 aa), AFDB pLDDT and template records. *Phase 2 (AF3):* **three complex jobs × 5 models = 15 models** — (i) `op`, seed **129001**: Upf31 (224 aa) + operator 40 bp dsDNA (`CP014846.1:18190–18229`), `useStructureTemplate: true`; (ii) `opnt`, seed **129004**: the same complex with `useStructureTemplate: false` (template-free control; no `templates/` directory); (iii) `sc`, seed **129002**: Upf31 + composition-matched scrambled 40 bp dsDNA (no operator motif), template on. All metrics were recomputed from the raw AF3 output in Python. **Chain identity was verified from each output mmCIF and the full-data token counts: A = Upf31 (224 aa, MET…AVE; 224 tokens), B = 40 nt plus-strand DNA (40 tokens), C = 40 nt complementary DNA (40 tokens)** — not assumed from the input order.

**Results.** (1) *Phase 1 reproduces the sequence and geometry core.* `CP014846.1` carries **16** `ATCG-N₁₀-CGAT` operators (arrays 38125–38243, 59586–59673, nested 18201→18245 at 44 bp); the operator 36 bp upstream of the `upf31` start codon is 18201–18218 (`ATCGTCAGAAATGGCGAT`), and base 15 is **C on both strands** — plus orientation genome 18224 C, minus orientation 18195 C (plus G) — at window position 35, 14.5 bp (1.38 turn, ≈49 Å) from the operator centre (20.5). The catalytic `DPPY` 92–95 is invariant (D 127/127, P 127/127, P 126/127, Y 127/127) and F185 is aromatic in 125/127 homologs (98.4%; F 80, Y 45; 11/11 in ≥90 % identity) while R186 is Arg in 71/127 (55.9%; 11/11 in ≥90 %). The AFDB model `AF-A0A142JWL6-F1` v6 (mean pLDDT 89.78) rests on four **N6-adenine MTase templates** (2DPM, 2G1P, 4RTQ, 1YF3), so its fold is template-derived. Operational methylation statistics (bisulfite 31 %, PacBio 96/99, nanopore 57 % vs 12 %) and the 824-lineage co-variation were not recomputed (**[미확인]**). (2) *AF3, 15 models.* **The operator complex is separated from the scrambled control in 5/5 models on every interface metric, with and without templates.** Template-on `op`: ipTM **0.35–0.36**, pTM 0.76–0.77, chain-pair ipTM A–DNA 0.33–0.35, PAE min A→DNA **5.40–5.84 Å**, DNA→A **9.38–10.61 Å**, A pLDDT all-atom **88.74–90.13** (Cα 92.18–93.45), DNA pLDDT **58.66–62.51**, contacts <4 Å **119–170 atom pairs**. Template-free `opnt`: ipTM **0.30–0.42** (m0 **0.42**, the highest of all 15 models), pTM 0.75–0.78, pair ipTM A–B 0.28–0.40 / A–C 0.29–0.41, PAE min A→DNA **5.47–6.56 Å**, DNA→A **8.31–11.08 Å**, A pLDDT **88.39–88.78** (Cα 91.89–92.26), DNA pLDDT **57.89–61.08**, contacts **100–132**. Scrambled `sc`: ipTM **0.12–0.14**, pTM 0.67–0.68, pair ipTM 0.04–0.08, PAE min A→DNA 23.13–31.23 Å, DNA→A 27.14–31.59 Å, A pLDDT 86.46–87.70 (Cα 90.43–91.57), DNA pLDDT 55.45–57.82, contacts 100 and 65 in m0–m1 and **0** in m2–m4. (3) *Interface.* In all 10 operator models the same three protein segments contact DNA (10–14, 155–160, 184–197). **F185 contacts operator position 12–13 (base pair 9–8) at 1.67–2.51 Å in 10/10 models** and **R186 sits at base 7 (C27 or B27; 2.69–3.61 Å base contact in 9/10)** — matching the conjecture's Phe185↔base 9, Arg186↔base 7 placement. **The base-15 nucleobase is never within 4 Å of the protein in any of the 15 models** (nearest atom R157 main-chain O, 5.11–8.10 Å). (4) *Distance.* In all 10 operator models the catalytic **DPPY 92–95 lies on the base-15 side**: DPPY→near base-15 nucleotide **10.55–14.60 Å** (all atoms including sugar-phosphate), DPPY→near base-15 base **16.62–20.49 Å**, D92→base **17.85–21.58 Å**; the far base-15 nucleotide is 84.76–91.41 Å away. This is **far beyond a direct methyl-transfer geometry (~3–4 Å)**: AF3 does not model base-15 methylation by Upf31's own DPPY pocket. However, in the template-on job R157's main chain is jammed onto the phosphate of the adjacent base-15 nucleotide (sub-2 Å contacts, 0.61–1.33 Å, 5–11 pairs <2 Å) although AF3 reports `has_clash = 0.0`. (5) *Orientation.* The operator is pseudo-palindromic: **6/10 operator models are forward** (DPPY faces the plus-strand base-15 C, B35; op m1–m4, opnt m0–m1) and **4/10 are flipped 180°** (DPPY faces the minus-strand base-15 C, C35; op m0, opnt m2–m4), so which strand's base-15 C the catalytic loop approaches is not determined. (6) *Template circularity.* The template-free job (`useStructureTemplate: false`, no templates) reproduces the operator docking signal 5/5 (including the single highest ipTM, 0.42, and lowest DNA→A PAE, 8.31 Å) — the Phase-1 concern that the AFDB fold is template-derived does not extend to DNA docking.

**Conclusion.** AF3 supports a **sequence-specific docking signal of Upf31 on the operator relative to a composition-matched scrambled 40 bp DNA** (complete 5/5 separation in both template-on and template-free jobs) and places F185/R186 on operator outer base pairs 9 and 7 as hypothesized. It does **not** establish binding: the absolute ipTM (0.30–0.42) remains in the low-to-moderate confidence range, the orientation (which strand's base-15 C) is 6/10 forward vs 4/10 flipped, the base-15 base is ≥16.6 Å from the catalytic DPPY loop (no direct methyl-transfer geometry in the static model), and no methylation chemistry, SAM cofactor, or partner enzyme was tested. The precise claim supported is **"a 5/5 sequence-specific operator docking signal relative to composition-matched scrambled DNA, in 10/10 operator models with consistent C-terminal-helix base contacts, but low absolute confidence and orientation ambiguity"**.

**Keywords:** Claude Conjecture #129 · Upf31 · IncP-1 plasmid · Dam methyltransferase · DPPY motif · operator DNA · base 15 · AlphaFold 3 · AlphaFold Server · template-free control · structural audit

---

### Document information

| Item | Value |
| --- | --- |
| Title | An independent computational audit of Claude Conjecture #129 — IncP-1 plasmid repressor Upf31: operator / base-15 geometry, a three-job (15-model) AlphaFold 3 operator-versus-scrambled DNA test with a template-free control, and the distance to the catalytic DPPY loop |
| Author | Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561 |
| Version · resource type | v1.0.0 · **Preprint** (computational; not peer reviewed; no wet-lab data) |
| DOI | [10.5281/zenodo.25703264](https://doi.org/10.5281/zenodo.25703264) (v1.0.0 Version DOI) · [10.5281/zenodo.25703263](https://doi.org/10.5281/zenodo.25703263) (Concept DOI) |
| Status | Public preprint — GitHub [jacobach5025-blip/upf31-129-audit](https://github.com/jacobach5025-blip/upf31-129-audit), Release `v1.0.0` (id 500261367); Zenodo record [25703264](https://zenodo.org/records/25703264) (v1.0.0; Preprint) |
| **업데이트** | **업데이트: 2026-12-28 11:36 KST** |
| Data date | 2026-12-27 (KST) Phase-1 public snapshots + AF3 complex jobs 129001, 129002 (2026-12-27) and 129004 (2026-12-28) |
| AF3 inputs | 3 submitted complex jobs: (i) Upf31(224 aa)+operator 40 bp dsDNA, `useStructureTemplate: true`, seed **129001**; (ii) same complex, `useStructureTemplate: false`, seed **129004**; (iii) Upf31+composition-matched scrambled 40 bp dsDNA, template on, seed **129002** — 5 models each = 15 models. Monomer template-free input (seed 129003) prepared, not submitted |
| Chain map (verified) | **A = Upf31 (224 aa, MET…AVE; 1797 heavy atoms; 224 tokens) · B = 40 nt plus-strand DNA (827 heavy atoms; 40 tokens) · C = 40 nt complementary DNA (815 heavy atoms; 40 tokens)** — from each output mmCIF `label_asym_id` sequences and full-data token counts |
| Templates | AF3 template hits (op and sc, identical): **2DPM ×2 (query 2–84, 51–170), 7M6B ×2 (query 1–79, 56–177)** — all N6-adenine MTase; no DNA template. `opnt` job: **no templates/ directory, 0 template hits**; no `_ma_template` rows in any of the 15 mmCIF files |
| Licence | code MIT; text, tables, figures CC BY 4.0; AF3-derived data under AlphaFold Server Output Terms of Use |
| Honest-scope note | 0 prior audits in the searched public indexes (Zenodo, GitHub repos+issues, Europe PMC, OpenAlex, web; X not searched) — not a priority claim. Operational bisulfite/PacBio/nanopore statistics and 824-lineage co-variation **[미확인]**. No wet-lab data. Absolute ipTM of the operator jobs is low-to-moderate (0.30–0.42 in template-free, 0.35–0.36 in template-on). |

**Version history**

| Version | Date · update | Changes |
| --- | --- | --- |
| **v1.0.0** | 2026-12-28 · **업데이트: 2026-12-28 11:36 KST** | First build of the #129 package (single commit; subsequently published as GitHub Release v1.0.0 (id 500261367, tag on `5d5287f`) and Zenodo record 25703264 — v1.0.0 Version DOI 10.5281/zenodo.25703264; Concept DOI 10.5281/zenodo.25703263). Phase-1 re-verification (Upf31 224 aa, 16 operators, base-15 geometry 14.5 bp, DPPY conservation, F185/R186 conservation, AFDB template circularity). **AF3 three complex jobs × 5 models = 15 models** (operator 129001 template on; operator 129004 template-free; scrambled 129002), all metrics recomputed from raw output, chain identity verified from the mmCIF sequences and token counts (A=Upf31, B=40 nt plus-strand DNA, C=40 nt complementary DNA). Figures 1–4 (300 dpi PNG + PDF), 15-model table (Appendix A), verdict table (Appendix B), glossary (Appendix C). |
| — | **2026-12-28 11:20 KST** | Document update stamp of the v1.0.0 build — cover, document information table, every page header/footer, and this version history carry the same `업데이트` timestamp. |
| — | **2026-12-28 11:36 KST** | Metadata update (DOI recorded): v1.0.0 published as GitHub Release (id 500261367) and Zenodo record 25703264 (Version DOI 10.5281/zenodo.25703264; Concept DOI 10.5281/zenodo.25703263) in README, CITATION.cff, NOTICE, MANUSCRIPT, LICENSE and LICENSE-DATA — metadata only; scientific text, numbers, scripts, figures and PDF unchanged. |

---

## 1. Introduction

Claude Conjecture #129 [1] states: *"The plasmid repressor Upf31 may methylate DNA at a fixed distance outside its binding site."* Its card reads: *"In IncP-1 plasmids encoding Upf31, the 15th base from the center of its proposed binding site, whether adenine or cytosine, is often modified."* The evidence is observational and genomic: bisulfite sequencing of 13,838 reads (31 % resistant C at base 15 vs 0.3–1.2 % at other distances; 32,766 plasmid C scanned, all 18 resistant C at base 15), PacBio polymerase arrest (96/99 A/C at base 15 vs 0/19 G), nanopore modification calls (57 % with intact `upf31` vs 12 % transposon knockout), and co-variation of the C-terminal helix residues Phe185 and Arg186 with operator bases 9 and 7 in an 824-lineage alignment; ESMFold2 complex models were reported for 6/8 complexes [1]. Upf31 itself is annotated as a DNA methylase (Dam family, `DPPY` motif IV) but cloned Upf31 alone gave no detectable methylation in *E. coli* [2].

The audit has two parts. **Phase 1** re-verifies what published sequence and structure records determine: the Upf31 sequence and locus, the operator map of its plasmid, the geometry of base 15, the catalytic motif and the conservation of F185/R186, and the template provenance of the AlphaFold DB model. **Phase 2** asks whether AlphaFold 3 (AF3, AlphaFold Server) supports the structural hypothesis: that Upf31 docks specifically on the operator and that the catalytic loop is positioned to act on base 15. We ran **three complex jobs × 5 models = 15 models**: the operator 40 bp dsDNA complex with templates (`op`, seed 129001), the same complex without templates (`opnt`, seed 129004), and a composition-matched scrambled 40 bp dsDNA negative control with templates (`sc`, seed 129002).

**Scoped prior-audit statement.** Public indexes searched on 2026-12-27 (GitHub repository and issue search, Zenodo including all 36 "Claude Conjectures" records, Europe PMC, OpenAlex, web search) returned **no prior independent audit of #129 (0 teams)**; X/Twitter was not searched. The only "conjecture-129" GitHub hits were two unrelated repositories (Lean proofs for OEIS A129365; a references collection). This is not a priority claim.

---

## 2. Methods

### 2.1 Phase 1 — public-record re-verification

The Phase-1 audit (2026-12-27, 16:05–16:25 KST) queried NCBI GenBank/RefSeq/GenPept (`CP014846.1`, `NZ_OR146256.1`, `AMR82478.1`), UniProt/UniParc (`A0A142JWL6`, `A0A4D4JHJ0`), InterPro/PANTHER/Gene3D, the NCBI CDD annotation embedded in the GenPept record, AlphaFold DB v6 (`AF-A0A142JWL6-F1`), and UniProt for `xref:interpro-IPR012327` with length 200–245 (387 sequences downloaded; 127 kept at ≥150 aligned and ≥40 % identity to Upf31). The operator motif was searched with the regular expression `ATCG.{10}CGAT` on both strands of `CP014846.1` and `NZ_OR146256.1`; base-15 positions were derived from the 18-bp operator ends (6 bp beyond the 3′ end of the operator = 14.5 bp from the centre). AFDB template rows were read from the mmCIF `_ma_template_details` / `_ma_template_ref_db_details` loops. Result files are packaged in `results/sequence_verification.json`, `results/homolog_conservation.json`, `results/novelty_audit.json` and summarised in `results/phase1_headline.json`.

### 2.2 Phase 2 — AlphaFold Server jobs, inputs and chain identity

Three complex jobs were submitted on the AlphaFold Server (alphafoldserver.com; dialect `alphafoldserver`, version 3) with the verified Upf31 sequence (224 aa, `AMR82478.1`; SHA-256 of the sequence string `b2ce5a32…d6e9`). Each job has one protein chain (`count: 1`) and two `dnaSequence` chains (`count: 1` each; not modelled as a duplex object):

| Job key | Job name | Seed | Template flag | DNA chains (5′→3′) | Models |
| --- | --- | --- | --- | --- | --- |
| `op` | `UPF31_129_operator_complex_40bp` | 129001 | `useStructureTemplate: true` | B `ACTTGGCCAGCATCGTCAGAAATGGCGATGCTGTCAAGGA` · C `TCCTTGACAGCATCGCCATTTCTGACGATGCTGGCCAAGT` | 5 |
| `opnt` | `UPF31_129_operator_40bp_notemplate` | 129004 | `useStructureTemplate: false` | same operator 40 bp pair | 5 |
| `sc` | `UPF31_129_scrambled_complex_40bp` | 129002 | `useStructureTemplate: true` | B `GTACGGGGAGCAGAATCTGAAGGACTATTCCGCTTCCGAA` · C `TTCGGAAGCGGAATAGTCCTTCAGATTCTGCTCCCCGTAC` | 5 |

The 40 bp operator window is `CP014846.1:18190–18229` (plus strand; minus strand is the reverse complement); the operator 18201–18218 occupies window positions 12–29 and the two base-15 candidates are window position 35 on each strand (both C). The scrambled 40-mer keeps the exact composition (11 A, 9 C, 12 G, 8 T; GC 52.5 %), contains no `ATCG-N₁₀-CGAT` motif, shares no substring ≥7 nt with the operator window, and has 16/40 identity to it. The prepared monomer template-free input (`useStructureTemplate: false`, seed 129003) has not been submitted. The packaged `inputs/` JSON files were compared with each run's `job_request.json` and are identical (all three `packaged_input_identical: true`).

**Chain identity (verified, not assumed).** For every model the mmCIF `label_asym_id` chains were read and their sequences reconstructed from the coordinate file: **A = Upf31 (224 aa, CA atoms; MET…AVE), B = 40 nt plus-strand DNA (P atoms), C = 40 nt reverse-complement DNA**; full-data token counts are **A 224 / B 40 / C 40 tokens** and atom counts 1797 / 827 / 815 heavy atoms. `scripts/01_analyze_af3_10models.py` asserts these sequence and count identities for all 15 models before computing any metric. The summary `chain_ids` order is `[A, B, C]`, so chain-pair `chain_pair_iptm[0][1]` is A–B and `chain_pair_pae_min[0][1]` is A→B.

### 2.3 Recomputed metrics (`scripts/01_analyze_af3_10models.py`)

- **Confidence:** `iptm`, `ptm`, `ranking_score`, `has_clash`, `fraction_disordered`, `chain_iptm`, chain-pair `chain_pair_iptm` (A–B, A–C, B–C) and `chain_pair_pae_min` from the summary-confidences JSON. "PAE min A→DNA" is the per-model minimum of `chain_pair_pae_min[A][B]` and `[A][C]` (the range quoted over all ten entries — 5 models × 2 strands — is given separately); "DNA→A" is the minimum of `[B][A]` and `[C][A]`.
- **pLDDT:** atom-weighted mean per chain from the mmCIF B-factors; "protein A all-atom" averages all 1797 protein heavy atoms, "A Cα" averages the 224 Cα atoms, "DNA" averages all DNA atoms of B + C. Per-segment means (helix 184–199, DPPY 92–95, F185, R186, D92) are residue-atom means.
- **Contacts:** heavy-atom distances; "contacts <4 Å" counts protein–DNA atom pairs with distance <4.0 Å; contact residues are Upf31 residues with any atom within 4 Å of DNA; base contacts use base-only atoms (backbone P/O5′/C5′/C4′/O4′/C3′/O3′/C2′/O2′/C1′ excluded). Sub-2 Å and sub-1.5 Å pair counts are reported, as is the minimum protein–DNA atom distance.
- **F185 / R186 and operator base pairs:** minimum atom distance of residue 185 or 186 to each DNA nucleotide and to each base; operator base-pair shell k (k = 1 central pair … 9 terminal pair `ATCG…CGAT`) is measured as the minimum over the pair's two bases on both strands.
- **Base 15:** the operator window has two base-15 candidates, window position 35 on B (C; genome 18224, plus orientation) and position 35 on C (C; genome 18195, minus orientation; its plus-strand partner is G at window 6, and B35 pairs with C6). Distances are reported for DPPY (residues 92–95) and D92 to each candidate nucleotide (all atoms) and to its base only, and the nearest protein atom to each is listed. **Orientation** is assigned by F185 nucleotide contacts: F185 on C12/C13 = *forward* (DPPY on the plus-strand base-15 side, B35), F185 on B12/B13 = *flipped* (DPPY on the minus-strand base-15 side, C35).
- **Templates:** the `templates/` directory of each job is checked for presence; the template-hit JSON gives the query ranges and the template mmCIF `_entry.id` gives the PDB accession. `opnt` has no `templates/` directory (template-free) and no CIF contains `_ma_template` rows.

All calculations read only local raw files below `research/upf31-129/` (`--af3-root` override) and write `results/af3_10model_table.{json,csv}`, `results/af3_summary.json`, `results/verified_numbers.json`.

---

## 3. Results

### 3.1 Phase 1 — what reproduces, what does not, and what is new (Figure 2)

- **Upf31 sequence and locus.** `CP014846.1` (*Cupriavidus nantongensis* strain X1 plasmid, 60,711 bp) carries `upf31` at `complement(17491..18165)`, locus `A2G96_31905`, translation **identical to AMR82478.1** (224 aa; UniProt A0A142JWL6 = A0A4D4JHJ0, RefSeq WP_062804243.1, REBASE 143292). The second reference plasmid `NZ_OR146256.1` (pBP136, 42,389 bp) carries a 224-aa Upf31 at 15812–16486 (+), 89.7 % identical, F185/R186 present, 16 operators.
- **Operator map.** 16 `ATCG-N₁₀-CGAT` sites on `CP014846.1`: 11099, **18201**, 18245, 30763, 34679, 34711, 34757, 38125, 38153, 38197, 38243, 44945, 44973, 59586, 59635, 59673 — arrays at 18201→18245 (44 bp), 38125–38243 (28·44·46 bp), 59586–59673 (49·38 bp). The operator immediately upstream of `upf31` is **18201–18218 `ATCGTCAGAAATGGCGAT`**, 36 bp from the `upf31` start codon (18165) at its near end; the second is 18245–18262 `ATCGCCAGGAACGGCGAT`.
- **Base-15 geometry.** centre 20.5 (genome 18209.5); 3′ end of the operator 18218 → 5 bp spacer → **base 15 at window 35**: plus orientation **C (genome 18224)**, minus orientation **C (genome 18195; plus strand G at 18224 from the minus end = plus window 6)**. Centre-to-base-15 = **14.5 bp = 1.38 turn ≈ 49 Å** (B-DNA, 34.3°/bp, 3.4 Å/bp). Both strands are C, so the conjecture's "whether adenine or cytosine" is C at this operator. The plasmid has 14 base-15 C's in total (plus 11, minus 3); pBP136 has 11 (plus 4, minus 7).
- **Catalytic and specificity residues.** NCBI CDD annotates Region 2–167 as **Dam (DNA-adenine methylase, COG0338)**; InterPro IPR012327 (MeTrfase_D12) / IPR029063 / PANTHER PTHR30481 / Gene3D 3.40.50.150; **motif IV `DPPY` 92–95**. Among 127 UniProt IPR012327 homologs (200–245 aa; aligned ≥150 residues, ≥40 % identity): D92 127/127, P93 127/127, P94 126/127, Y95 127/127. **F185** is aromatic in **125/127 (98.4 %)** (F 80, Y 45, R 1, A 1) and **R186** is Arg in **71/127 (55.9 %)** (T 24, I 17, N 14, K 1); in the 11 homologs with ≥90 % identity both are 11/11 F/R. The published Phase-1 audit's identity-binned counts are in `results/homolog_conservation.json`.
- **AFDB model and template circularity.** `AF-A0A142JWL6-F1` v6: 224 aa, mean pLDDT **89.78**, median 93.38, 70.5 % of residues ≥90; per-residue pLDDT is high except at 92–95 (92.7/89.5/83.3/81.1) and around 95–110; F185 84.2, R186 86.7; a C-terminal **helix 184–199** (O–N(i+4) <3.5 Å) contains F185/R186. Its `_ma_template_details` records **four N6-adenine MTase templates — 2DPM (DpnM), 2G1P / 4RTQ (*E. coli* Dam–DNA), 1YF3 (T4 Dam–DNA)** — so the AFDB Dam fold is template-derived (the Phase-1 circularity caveat).
- **AF3 complex-job templates.** Both template-on jobs (op, sc) report the same **4 template hits: 2DPM ×2 (query residues 2–84, 51–170) and 7M6B ×2 (query 1–79, 56–177)** — 7M6B is Mcbe1, a *Caldicellulosiruptor bescii* site-specific DNA methyltransferase (EC 2.1.1.72; CASP14 target, 1.90 Å). All hits are protein-only N6-adenine MTases; **no DNA template**. The template-free job `opnt` has **no `templates/` directory** and no template rows.
- **Not reproduced ([미확인]).** Bisulfite 4,271/13,838 (31 %) vs 0.3–1.2 %; 32,766 C scan with 18 resistant C; PacBio 96/99, 0/19, GGC/GTC 21/21; nanopore 385/671 (57 %) vs 24/202 (12 %), 149/7,808; the 824-lineage co-variation (Phe185↔base 9, Arg186↔base 7; held-out 74/76 and 77/77; 52/62); ESMFold2 6/8 complexes; host-motif methylome counts. These require read-level re-analysis or the authors' non-public alignments and were left as **[미확인]**. The prior-audit search found 0 teams in the searched public indexes.

**Table 1. Phase-1 claim-by-claim verdict (details in Appendix B).**

| # | Claim of conjecture #129 [1] | This audit (public records) | Verdict |
| --- | --- | --- | --- |
| 1 | `upf31` is an IncP-1 plasmid gene encoding a predicted methylase; cloned Upf31 inactive *in vitro* | CP014846 complement(17491..18165) = AMR82478.1 224 aa; CDD Dam 2–167; DPPY 92–95; Elg 2025 negative result [2] | supported |
| 2 | Operator 18 bp `ATCG-N₁₀-CGAT`, in arrays | 16 operators in CP014846 (arrays 38125–38243, 59586–59673, nested 18201→18245); 16 in pBP136 | supported |
| 3 | Modified base = 15th from operator centre | window position 35 both strands = C; 14.5 bp = 1.38 turn ≈ 49 Å | supported (geometry) |
| 4 | Bisulfite 31 % resistant C, 13,838 reads; 32,766 C scan | not re-analysed | **[미확인]** |
| 5 | PacBio 96/99 arrest at base 15 | not re-analysed | **[미확인]** |
| 6 | Nanopore 57 % vs 12 % | not re-analysed | **[미확인]** |
| 7 | P185↔base 9, R186↔base 7 covariation; 824 lineage | conservation direction supported (F185 98.4 % aromatic, R186 55.9 % R; 11/11 at ≥90 %); alignment not public | partial / **[미확인]** |
| 8 | Upf31 is an N6-adenine MTase (Dam fold, DPPY) | CDD Dam 2–167; IPR012327; DPPY 127/127 conserved; AF3 template-free dock repeats MTase-consistent contacts | supported |
| 9 | AFDB model fold | templates 2DPM, 2G1P, 4RTQ, 1YF3 — all Dam MTase (circular) | circular; now tested by `opnt` |
| 10 | ESMFold2 6/8 complexes, 5/8 passes | conjecture data only | **[미확인]** |

### 3.2 AF3 job verification, chain identity and templates (Table 2)

**Table 2. Chain identity verified from output mmCIF sequences and full-data token counts (all 15 models).**

| Chain | mmCIF `label_asym_id` content | Sequence evidence | Heavy atoms · tokens | Identity |
| --- | --- | --- | --- | --- |
| **A** | protein, 224 aa | CA-atom sequence identical to Upf31 (MET…AVE) in 15/15 models | 1797 · **224** | Upf31 |
| **B** | 40 nt DNA | P-atom sequence = job plus-strand 40-mer in 15/15 | 827 · **40** | plus strand (5′→3′) |
| **C** | 40 nt DNA | P-atom sequence = reverse complement in 15/15 | 815 · **40** | complementary strand |

All three packaged AF3 input JSONs are identical (parsed JSON equality) to the run `job_request.json` files (name, seed, protein length 224, DNA sequences, `useStructureTemplate`, dialect `alphafoldserver`, version 3). Template status: `op` and `sc` have 4 template hits (2DPM, 7M6B) covering protein residues 1–177 only; `opnt` has none (no `templates/` directory; `useStructureTemplate: false`). AF3 reports `has_clash = 0.0` in 15/15 models (see §3.4 for the sub-2 Å atom contacts that this label does not reflect).

### 3.3 Global and interface confidence — 15 models (Figure 1; Table 3; Appendix A)

**Table 3. AF3 15-model summary (ranges over 5 models per job; chains A = Upf31, B/C = DNA strands).**

| Metric | `op` operator, template on (129001) | `opnt` operator, template-free (129004) | `sc` scrambled, template on (129002) | Separation |
| --- | --- | --- | --- | --- |
| ipTM | **0.35–0.36** | **0.30–0.42** (m0 0.42) | **0.12–0.14** | operator vs sc complete 5/5 (both jobs) |
| pTM | 0.76–0.77 | 0.75–0.78 | 0.67–0.68 | complete 5/5 (both jobs) |
| `ranking_score` | 0.46–0.47 | 0.42–0.52 | 0.26–0.27 | complete 5/5 |
| `has_clash` | 0.0 (5/5) | 0.0 (5/5) | 0.0 (5/5) | — |
| chain-pair ipTM A–B | 0.34–0.35 | 0.28–0.40 | 0.04–0.08 | complete 5/5 |
| chain-pair ipTM A–C | 0.33–0.35 | 0.29–0.41 | 0.04–0.08 | complete 5/5 |
| chain-pair ipTM B–C (duplex) | 0.40–0.44 | 0.40–0.44 | 0.33–0.39 | (duplex intact in all) |
| PAE min **A→DNA** (all 10 strand entries) | **5.40–5.84 Å** | **5.47–6.56 Å** | **23.13–31.23 Å** | complete 5/5 |
| PAE min **DNA→A** (all 10 strand entries) | **9.38–10.61 Å** | **8.31–11.08 Å** | **27.14–31.59 Å** | complete 5/5 |
| PAE min B–C / C–B (duplex) | 1.32–1.53 Å | 1.37–1.50 Å | 1.55–1.70 Å | — |
| pLDDT protein A, all-atom | **88.74–90.13** | **88.39–88.78** | **86.46–87.70** | complete 5/5 |
| pLDDT protein A, Cα | 92.18–93.45 | 91.89–92.26 | 90.43–91.57 | complete 5/5 |
| pLDDT DNA (B+C) | **58.66–62.51** | **57.89–61.08** | **55.45–57.82** | complete 5/5 |
| pLDDT helix 184–199 | 79.84–81.40 | 79.49–80.54 | 75.93–78.74 | complete 5/5 |
| pLDDT DPPY 92–95 | 88.87–92.32 | 88.14–89.13 | 85.36–90.15 | mostly |
| **Contacts <4 Å (atom pairs)** | **119–170** (5/5) | **100–132** (5/5) | 100 (m0), 65 (m1), **0 (m2–m4)** | operator complete 5/5 > sc m0–m1 |
| Sub-2 Å atom pairs | 5–11 (5/5) | 2–4 (5/5) | 8 (m0), 0 (m1–m4) | — |
| Min protein–DNA atom distance | 0.61–1.33 Å | 1.08–1.94 Å | 0.81 (m0), 2.06 (m1), 10.94–63.95 Å (m2–m4) | — |

- **Template-free control reproduces the operator signal.** `opnt` (seed 129004, no templates) gives ipTM **0.30–0.42** — its m0 (0.42) is the single highest of all 15 models — pTM 0.75–0.78, PAE min A→DNA 5.47–6.56 Å, DNA→A 8.31–11.08 Å (lowest single value 8.31 Å), contacts 100–132 pairs. Every `opnt` model separates completely from every `sc` model on ipTM, pTM, pair ipTM (A–B/A–C), PAE A→DNA and DNA→A, protein pLDDT, DNA pLDDT and contacts (compare ranges above). The Phase-1 template-circularity caveat therefore does not extend to DNA docking: the operator placement is produced without templates.
- **Template-free vs template-on are not different distributions** (descriptive): mean ipTM 0.346 vs 0.354; PAE A→DNA mean 5.58 vs 5.63 Å; contacts mean 118 vs 150 pairs; A pLDDT mean 88.55 vs 89.79. The template-on job is slightly more confident on average, the template-free job has the highest single model (m0 ipTM 0.42) — consistent with the same binding mode sampled with and without templates.
- **Absolute confidence is low-to-moderate.** ipTM 0.30–0.42 (and 0.35–0.36 template-on) is below the ~0.6–0.8 range usually taken as medium/high interface confidence for AF3; the high pTM (0.75–0.78) reflects the well-predicted protein fold (chain_ptm A ≈ 0.90) and the DNA duplex (B–C ipTM 0.40–0.44), not a high-confidence protein–DNA interface. The operator-versus-scrambled separation is nevertheless complete in 5/5 (both operator jobs) — the exact two-sided permutation probability for a complete 5-vs-5 separation is 2/C(10,5) = 0.0079, descriptive only because the 5 models of a job share one seed.
- **Scrambled control.** `sc` m2–m4 do not contact the protein at all (min distance 10.94, 63.85, 63.95 Å) and give ipTM 0.12–0.13, PAE 27–31 Å. `sc` m0 and m1 do form partial contacts (100 and 65 atom pairs <4 Å; 8 sub-2 Å pairs in m0) on the same C-terminal helix (contact residues overlapping the operator interface: 10, 11, 14, 155, 157, 185, 186, 189, 193, 197 + 2/201), but the DNA is displaced onto scrambled bases (F185 contacts B29–30 / C7–8; R186 contacts B30–31 / C10) with low confidence (ipTM 0.13–0.14, pair ipTM 0.07–0.08, PAE 23–28 Å). Thus the protein surface is DNA-sticky in isolation, but a full two-strand engagement with operator-end bases appears only for the operator DNA (10/10 models).

### 3.4 The DNA interface: operator outer base pairs, F185/R186 at base 9 and base 7, base 15 never base-contacted (Figure 3)

- **Same three protein segments in all 10 operator models.** Contact residues (≤4 Å) number 15–17 (`op`) and 12–18 (`opnt`); the union is {2, 10, 11, 13, 14, 155–160, 185, 186, 188–190, 192, 193, 197, 198} — the N-terminal segment 10–14, the loop 155–160 and the C-terminal helix 184–199. Core residues in all 5 models: `op` {10, 11, 14, 156, 157, 158, 160, 185, 186, 189, 190, 192, 193, 197}; `opnt` {10, 14, 155, 157, 160, 185, 186, 189, 193, 197}.
- **Operator base contacts at the two ends.** In every operator model the contacted nucleobases are window positions **12–15** on one strand and **25–28** on the other (i.e. the outer base pairs 9, 8 and 7–6 of the operator); 50–81 (`op`) and 65–73 (`opnt`) atom pairs of the <4 Å contacts are with operator nucleotides 12–29, the rest with the flanking duplex. **Base-15 position 35 is never among the base-contacted nucleotides in any of the 15 models** (Figure 3B; the orange line at 35).
- **F185 → base pair 9 (and 8).** F185 directly contacts operator position 12–13 (C12/C13 in forward models; B12/B13 in flipped models): position 12 (A of the terminal base pair, base pair 9) at **1.67–2.58 Å all-atom** (2.45–2.95 Å base-only) and position 13 (T, base pair 8) at 2.06–2.95 Å across the 10 operator models (base-pair shell scan, Figure 3C). The minimum F185–DNA distance is **2.23–2.51 Å (`op`) and 1.67–2.50 Å (`opnt`)**; the minimum over F185/R186 is **1.67–2.51 Å in 10/10 operator models**.
- **R186 → base pair 7.** R186 sits over the base-7 pair: base-only 3.24–3.61 Å to B27 (G) in `op` m1–m4 with B26 (C) 3.67–3.88 Å; 2.69–3.00 Å to C27 or B27 in `opnt` (plus 3.53–3.95 Å to the adjacent base 6). In `op` m0 R186 contacts C26/C27 at 3.58/3.97 Å (all atoms; the C27 base itself is 4.64 Å) — so direct base contact <4 Å is present in 9/10 operator models and the nucleotide contact in 10/10. This matches the conjecture's **Phe185↔base 9, Arg186↔base 7** placement at the residue level (the co-variation statistics themselves remain [미확인]).
- **Contacts at the base-15 nucleotide.** In the template-on operator models, the closest protein atom to the **near base-15 nucleotide** (B35 in forward, C35 in flipped) is **R157 at 0.61–1.33 Å**, involving the sugar-phosphate (P, OP1, OP2, O5′, C5′), not the base — and R157 gives 5–11 atom pairs <2 Å and 2–5 pairs <1.5 Å although AF3 reports `has_clash = 0.0`. The base-15 **base** itself is much farther: the nearest protein atom to it is the R157 main-chain O at **5.11–8.10 Å** (op 5.11–6.40; opnt 5.92–8.10 in the forward models, 6.43–6.93 in the flipped models) — no base contact. In `opnt` there are 2–4 sub-2 Å pairs (min protein–DNA distance 1.08–1.94 Å): at the base-15 nucleotide with R157 in m0, m3, m4, and elsewhere (F185 to operator base 12 in m1–m3, plus R193/I160/A10).
- **Scrambled m0–m1 contact note.** In `sc` m0, 8 sub-2 Å atom pairs occur at C17–C18 with R157/G158 (min 0.81 Å); no operator-like base pattern exists there (scrambled bases at those indices differ).

### 3.5 Base-15 geometry and the catalytic DPPY loop: a ≥16.6 Å gap (Figure 4)

- **Orientation classes.** F185 always contacts operator position 12–13, so each operator model has a definite orientation: **forward (DPPY on the plus-strand base-15 side, B35) in 6/10** — `op` m1–m4, `opnt` m0–m1 — and **flipped 180° (DPPY on the minus-strand base-15 side, C35) in 4/10** — `op` m0, `opnt` m2–m4. The operator is pseudo-palindromic (`ATCGTCAGAAATGGCGAT` is not a palindrome, but both ends are `ATCG`/`CGAT` and both base-15 sites are C), so both placements make the same base contacts at the operator ends.
- **DPPY→base 15 distances (Table 4).** Across the 10 operator models, DPPY (residues 92–95) reaches the **near base-15 nucleotide** at **10.55–14.60 Å** (all atoms including sugar-phosphate; `op` 10.55–12.44, `opnt` 12.59–14.60) and the **near base-15 base** at **16.62–20.49 Å** (`op` 16.62–18.35; `opnt` 18.25–20.49). The catalytic **D92→near base** distance is **17.85–21.58 Å**. The **far base-15 nucleotide** is **84.76–91.41 Å** away. In `sc` the same quantities are 25.45–119.43 Å (near nucleotide), 26.29–122.46 Å (near base) and 62.28–208.19 Å (far).
- **What this means.** AF3 places the catalytic DPPY loop on the **base-15 side** of the operator in every operator model (not on the far side), so the direction of the "fixed-distance" placement is reproduced; but the base itself is ≥16.6 Å from DPPY and ≥17.85 Å from D92 — far beyond the ~3–4 Å expected for direct methyl transfer from the flipped-adenine pocket (schematic scale in Figure 4). The static model therefore does **not** support direct methylation of base 15 by Upf31's own DPPY pocket; it is consistent with the conjecture's own caveat that the modification "could come from a partner enzyme" [1] or with a DNA-bending / loop-rearrangement step not captured in a single static prediction.
- **The R157 loop–phosphate overlap** (0.61–1.33 Å in `op`, 1.08–2.62 Å in `opnt` to the near base-15 nucleotide) is a steric overlap at the sugar-phosphate of the base-15 nucleotide; it may be an artifact of AF3 placing the loop 156–158 against the backbone, and it is reported as an observation (AF3 `has_clash = 0.0` contradicts it).

**Table 4. Base-15 geometry per operator model (Å; "near" = B35 in forward, C35 in flipped orientation).**

| Model | Orientation | DPPY→near nucleotide | DPPY→near base | D92→near base | DPPY→far nucleotide | Closest atom to near base (base only) | Closest atom to near nucleotide |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `op` m0 | flipped | 10.55 | 16.62 | 17.85 | 85.66 | R157 CG 5.11 | R157 1.27 |
| `op` m1 | forward | 11.34 | 17.35 | 18.66 | 89.45 | R157 O 5.72 | R157 N 1.33 |
| `op` m2 | forward | 12.44 | 18.35 | 20.22 | 90.80 | R157 O 5.69 | R157 C 0.61 |
| `op` m3 | forward | 12.10 | 18.19 | 19.37 | 88.52 | R157 O 6.40 | R157 CA 0.77 |
| `op` m4 | forward | 11.79 | 17.84 | 19.06 | 90.84 | R157 O 6.01 | R157 CB 0.67 |
| `opnt` m0 | forward | 12.59 | 18.25 | 19.83 | 84.89 | R157 O 5.92 | R157 CA 1.12 |
| `opnt` m1 | forward | 14.60 | 20.49 | 21.58 | 84.76 | R157 O 8.10 | R157 CB 2.62 |
| `opnt` m2 | flipped | 14.19 | 19.92 | 21.50 | 88.69 | R157 O 6.87 | R157 CB 2.07 |
| `opnt` m3 | flipped | 13.50 | 19.38 | 21.21 | 87.00 | R157 O 6.43 | R157 O 1.40 |
| `opnt` m4 | flipped | 12.86 | 18.83 | 19.78 | 91.41 | R157 O 6.93 | R157 CG 1.08 |

### 3.6 Template-free control — what changed and what stayed

| Question | Template-on `op` (129001) | Template-free `opnt` (129004) | Reading |
| --- | --- | --- | --- |
| Fold / DNA docking without templates? | templates 2DPM×2, 7M6B×2 (residues 1–177) | **no templates** | operator docking persists without templates |
| ipTM | 0.35–0.36 | **0.30–0.42** (m0 0.42) | same class; template-free highest model |
| PAE A→DNA / DNA→A | 5.40–5.84 / 9.38–10.61 | 5.47–6.56 / 8.31–11.08 | same class |
| Contacts <4 Å | 119–170 | 100–132 | same class |
| F185/R186–DNA min | 2.23–2.51 | **1.67–2.50** | same anchoring, tighter |
| F185 base position | 12–13 (C or B) | 12–13 (C or B) | identical |
| Orientation (forward / flipped) | 4 / 1 | 2 / 3 | ambiguous in both |
| DPPY→near base | 16.62–18.35 | 18.25–20.49 | same gap |

---

## 4. Discussion

**What this computation supports.**
1. **Sequence-specific docking signal.** Upf31 docks on the 40 bp operator dsDNA with a complete 5/5 separation from a composition-matched scrambled 40 bp dsDNA on every global and interface confidence metric, both with templates (`op`, 129001) and without templates (`opnt`, 129004) — ipTM 0.30–0.42 vs 0.12–0.14, PAE A→DNA 5.40–6.56 vs 23.13–31.23 Å, 100–170 vs 0–100 contacts. The template-free job excludes template circularity for DNA docking.
2. **Residue-level contact agreement with the conjecture.** F185 contacts operator position 12–13 (base pair 9) at 1.67–2.58 Å in 10/10 operator models; R186 sits on base pair 7 (2.69–3.61 Å base contact in 9/10). This matches the conjecture's Phe185↔base 9 and Arg186↔base 7 placement, although the covariation statistics themselves were not recomputed.
3. **Base-15 direction.** In 10/10 operator models the catalytic DPPY loop is on the base-15 side of the operator (near base-15 nucleotide 10.55–14.60 Å) rather than the far side (84.76–91.41 Å) — the fixed-distance placement has structural direction — but the base is ≥16.6 Å from DPPY and ≥17.85 Å from D92.

**What it does not establish.**
- **Binding itself:** absolute ipTM 0.30–0.42 (template-free) and 0.35–0.36 (template-on) remain in the low-to-moderate confidence range; AF3 confidence is not an affinity measurement, and the 5 models of a job share one seed (pseudo-replicates).
- **Direct methylation of base 15 by Upf31's own DPPY:** no direct methyl-transfer geometry in the static model (≥16.6 Å to the base); SAM cofactor and the catalytic chemistry were not modelled (no ligand in any input).
- **Which strand's base-15 C is modified:** orientation is 6 forward / 4 flipped; the operator's pseudo-palindromic ends give two equivalent placements. Both strands carry C at base 15, so AF3 cannot decide whether the plus-strand C (genome 18224) or the minus-strand C (genome 18195) is the substrate.
- **A partner 5mC enzyme or the host 561-aa C5 MTase** (CP014844.1:2143763..2145448, AMR78061.1) — not modelled.
- **Operational methylation data** — bisulfite 31%, PacBio 96/99, nanopore 57 % vs 12 %, co-variation across 824 lineages — were not reproduced (**[미확인]**).

**What would settle it.** In vitro methylation assays (SMRT/Bisulfite on reconstituted Upf31 ± partner, ± SAM), cryo-EM of the Upf31–operator complex to check the C-terminal-helix register and the orientation of the base-15 end, AF3 with SAM/SAH and longer DNA or bent DNA, and multiple independent seeds per job to convert "5/5" into a distribution. The template-free control (129004) and the template-on job (129001) should be repeated with further seeds.

---

## 5. Limitations

1. **No wet-lab data** and no methylation chemistry: AF3 is a static structural prediction and reports neither ΔΔG nor catalytic activity. Direct methyl transfer of base 15 by DPPY is not supported geometrically (≥16.6 Å to the base).
2. **Absolute confidence is low-to-moderate**: ipTM 0.30–0.42 (opnt) / 0.35–0.36 (op) vs 0.12–0.14 (sc). Only the relative operator-vs-scrambled contrast is strong.
3. **One seed per job** (129001, 129002, 129004): the 5 models of a job are not independent biological replicates. The complete-separation permutation probability (two-sided 0.0079) is descriptive.
4. **Orientation ambiguity**: 6/10 operator models forward and 4/10 flipped; the operator's `ATCG…CGAT` ends are equivalent, so the strand of the base-15 C adjacent to DPPY is not fixed (however, both strands' base-15 is C).
5. **`useStructureTemplate: true` in `op` and `sc`**: AF3 template hits 2DPM and 7M6B (protein residues 1–177; N6-adenine MTases; no DNA template). The template-free job `opnt` removes this concern for DNA docking; the fold itself remains template-derived in the template-on jobs.
6. **Sub-2 Å contacts with `has_clash = 0.0`**: in the template-on operator models the R157 main chain sits on the base-15 nucleotide phosphate (0.61–1.33 Å; 5–11 pairs <2 Å) although AF3 reports `has_clash = 0.0`; in `opnt` 2–4 sub-2 Å pairs occur (1.08–1.94 Å). No independent clash rescoring was done.
7. **Only one 40 bp DNA length and one scrambled sequence** were tested; no A-tract, no operator mutant (e.g. ATAG), no longer/shortened window, no base-15 variant, no SAM/SAH.
8. **Phase 1 non-reproducible items [미확인]**: bisulfite 31 % (13,838 reads), PacBio 96/99, nanopore 57 % vs 12 %, the 32,766-C scan, 824-lineage covariation (Phe185↔base 9, Arg186↔base 7; held-out 74/76, 77/77), ESMFold2 6/8. Homolog conservation (127 UniProt IPR012327 sequences) is an over-set, not the 824-lineage alignment.
9. **Prior-audit search** covers only the enumerated public indexes (Zenodo, GitHub repos+issues, Europe PMC, OpenAlex, web, 2026-12-27); X not searched; not a priority claim.
10. **Monomer template-free job (129003) was prepared but not submitted**; the phase-1 monomer fold statements rely on the AFDB model with its MTase templates.

---

## 6. Data and code availability

- **Package** `publish/upf31-129-audit/`: `MANUSCRIPT.md`, `MANUSCRIPT_KO.pdf`, `README.md`, `CITATION.cff`, `NOTICE.md`, `LICENSE` (MIT), `LICENSE-DATA` (CC BY 4.0), `terms_of_use.md`, `inputs/` (5 AF3 JSONs incl. the unsubmitted monomer 129003; verified FASTA; metadata; README), `scripts/`, `results/`, `figures/`. Public preprint: GitHub [jacobach5025-blip/upf31-129-audit](https://github.com/jacobach5025-blip/upf31-129-audit), Release v1.0.0 (id 500261367); Zenodo v1.0.0 Version DOI [10.5281/zenodo.25703264](https://doi.org/10.5281/zenodo.25703264) (Concept DOI [10.5281/zenodo.25703263](https://doi.org/10.5281/zenodo.25703263); record [25703264](https://zenodo.org/records/25703264)).
- **Inputs**: AF3 job-request JSONs for `op` (129001), `sc` (129002), `opnt` (129004), monomer template-free (129003, not submitted); `UPF31_129_sequences_verified.fasta`; `UPF31_129_sequence_metadata.json`.
- **Results**: `results/af3_10model_table.csv` / `.json` (15 rows + per-residue min distances + base min distances + sub-2 Å pairs + templates + input checks), `results/af3_summary.json` (ranges, comparisons, orientation summary), `results/verified_numbers.json` (chain-map evidence, ranges, SHA-256), `results/phase1_headline.json`, `results/sequence_verification.json`, `results/homolog_conservation.json`, `results/novelty_audit.json`, `results/zenodo_cc36_list.json`.
- **Raw AF3 outputs are not redistributed** (AlphaFold Server Output Terms of Use). The analysis script defaults to `../../research/upf31-129` (`--af3-root` to override). If the optional template-free job folder (`af3_operator_40bp_notemplate/`) is present, it is analysed automatically and the table grows from 10 to 15 rows.

**Reproduction commands**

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

Requirements: Python 3.12, `numpy`, `pandas`, `matplotlib`, `reportlab`, `pymupdf` (`requirements.txt`).

---

## 7. References

1. Anthropic. *Claude Conjectures — Conjecture #129: The plasmid repressor Upf31 may methylate DNA at a fixed distance outside its binding site.* Version 3, 17 December 2026, status conjecture/Open. <https://conjectures.claude.com/genome-gazing/129> (`content_sha256 157a30a4a87eb0af8ef4d8611512a8ded68c4bd636dccfc2d1b8ba04aab54be8`).
2. Elg, C.A., Mack, E., Rolfsmeier, M. et al. Evolution of a plasmid regulatory circuit ameliorates plasmid fitness cost. *Mol. Biol. Evol.* **42**(4), msaf062 (2025). doi:10.1093/molbev/msaf062 (PMC11997246).
3. NCBI GenBank `CP014846.1` — *Cupriavidus nantongensis* strain X1 plasmid, complete sequence (60,711 bp; BioProject PRJNA315593); protein `AMR82478.1` (A2G96_31905, 224 aa).
4. UniProt `A0A142JWL6` (= `A0A4D4JHJ0`); RefSeq `WP_062804243.1`; REBASE 143292 M.CnaX1ORF31905P.
5. NCBI GenBank `NZ_OR146256.1` — pBP136 (42,389 bp, IncP-1β; Kamachi et al. 2006); protein `WP_011666394.1`.
6. UniProt / InterPro `IPR012327` (MeTrfase_D12), `IPR029063`; NCBI CDD COG0338 Dam (2–167); Horton et al. (2006) and Bheemanaik et al. (2006) — motif IV DPPY / flipped-adenine pocket (as cited in the Phase-1 audit).
7. AlphaFold DB v6: `AF-A0A142JWL6-F1` (<https://alphafold.ebi.ac.uk/entry/A0A142JWL6>).
8. RCSB PDB: 2DPM (DpnM), 2G1P and 4RTQ (*E. coli* Dam–DNA), 1YF3 (T4 Dam–DNA), 7M6B (Mcbe1, *Caldicellulosiruptor bescii* MTase; CASP14 target, Alexander et al. *Proteins* **89**, 1647–1672, 2021).
9. Abramson, J. et al. Accurate structure prediction of biomolecular interactions with AlphaFold 3. *Nature* **630**, 493–500 (2024).
10. Google DeepMind / Isomorphic Labs. AlphaFold Server Output Terms of Use. <https://alphafoldserver.com/output-terms> (`terms_of_use.md`).

---

## Appendix A — AF3 15-model table (recomputed from raw output)

`op` = operator 40 bp dsDNA, template on (seed 129001); `opnt` = operator, template-free (seed 129004); `sc` = scrambled 40 bp dsDNA (seed 129002). Chains: A = Upf31 (224 aa), B = 40 nt plus-strand DNA, C = 40 nt complementary DNA. pAB / pAC = chain-pair ipTM A–B / A–C; PAE-AD = per-model min A→DNA; PAE-DA = per-model min DNA→A; pA = A all-atom pLDDT; pA-CA = A Cα pLDDT; pDNA = DNA (B+C) pLDDT; c<4 = atom pairs <4 Å; <2 = atom pairs <2 Å; min = min protein–DNA atom distance; F185 / R186 = min residue–DNA distance; ori = orientation (FWD/FLIP); near-nt / near-base / D92-base / far-nt = base-15 distances (§2.3).

| job | m | ipTM | pTM | pAB | pAC | pBC | PAE-AD | PAE-DA | pA | pA-CA | pDNA | c<4 | <2 | min | F185 | R186 | ori | near-nt | near-base | D92-base | far-nt |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| op | 0 | 0.36 | 0.77 | 0.35 | 0.35 | 0.40 | 5.40 | 10.40 | 88.74 | 92.18 | 58.66 | 165 | 8 | 1.27 | 2.45 | 3.58 | FLIP | 10.55 | 16.62 | 17.85 | 85.66 |
| op | 1 | 0.36 | 0.77 | 0.34 | 0.34 | 0.42 | 5.72 | 9.41 | 90.13 | 93.45 | 61.18 | 149 | 10 | 1.33 | 2.51 | 3.47 | FWD | 11.34 | 17.35 | 18.66 | 89.45 |
| op | 2 | 0.35 | 0.77 | 0.34 | 0.34 | 0.43 | 5.60 | 9.53 | 90.06 | 93.42 | 61.71 | 149 | 7 | 0.61 | 2.42 | 3.24 | FWD | 12.44 | 18.35 | 20.22 | 90.80 |
| op | 3 | 0.35 | 0.77 | 0.34 | 0.34 | 0.43 | 5.63 | 9.38 | 89.92 | 93.30 | 60.66 | 119 | 5 | 0.77 | 2.23 | 3.61 | FWD | 12.10 | 18.19 | 19.37 | 88.52 |
| op | 4 | 0.35 | 0.76 | 0.34 | 0.33 | 0.44 | 5.79 | 9.79 | 90.12 | 93.44 | 62.51 | 170 | 11 | 0.67 | 2.38 | 3.26 | FWD | 11.79 | 17.84 | 19.06 | 90.84 |
| opnt | 0 | 0.42 | 0.78 | 0.40 | 0.41 | 0.43 | 5.47 | 8.31 | 88.45 | 91.89 | 61.08 | 131 | 3 | 1.12 | 2.50 | 2.89 | FWD | 12.59 | 18.25 | 19.83 | 84.89 |
| opnt | 1 | 0.38 | 0.77 | 0.36 | 0.36 | 0.42 | 5.53 | 9.47 | 88.78 | 92.26 | 59.93 | 100 | 2 | 1.94 | 1.94 | 2.90 | FWD | 14.60 | 20.49 | 21.58 | 84.76 |
| opnt | 2 | 0.32 | 0.75 | 0.31 | 0.31 | 0.40 | 5.73 | 10.04 | 88.58 | 92.05 | 58.11 | 109 | 2 | 1.85 | 1.85 | 2.69 | FLIP | 14.19 | 19.92 | 21.50 | 88.69 |
| opnt | 3 | 0.31 | 0.75 | 0.30 | 0.30 | 0.44 | 5.54 | 10.68 | 88.39 | 91.90 | 58.32 | 119 | 4 | 1.40 | 1.67 | 3.00 | FLIP | 13.50 | 19.38 | 21.21 | 87.00 |
| opnt | 4 | 0.30 | 0.75 | 0.28 | 0.29 | 0.41 | 5.64 | 10.74 | 88.56 | 92.04 | 57.89 | 132 | 3 | 1.08 | 2.32 | 2.98 | FLIP | 12.86 | 18.83 | 19.78 | 91.41 |
| sc | 0 | 0.14 | 0.68 | 0.08 | 0.08 | 0.35 | 26.20 | 27.89 | 86.46 | 90.43 | 57.82 | 100 | 8 | 0.81 | 2.48 | 3.51 | — | 40.89 | 41.60 | 42.44 | 62.28 |
| sc | 1 | 0.13 | 0.68 | 0.07 | 0.08 | 0.33 | 23.13 | 27.14 | 87.70 | 91.57 | 57.34 | 65 | 0 | 2.06 | 2.79 | 3.73 | — | 25.45 | 26.29 | 26.38 | 107.75 |
| sc | 2 | 0.12 | 0.67 | 0.05 | 0.05 | 0.39 | 27.06 | 28.67 | 87.58 | 91.52 | 55.45 | 0 | 0 | 10.94 | 21.69 | 18.16 | — | 57.16 | 57.37 | 58.54 | 127.31 |
| sc | 3 | 0.13 | 0.67 | 0.04 | 0.04 | 0.39 | 31.09 | 31.39 | 87.65 | 91.54 | 56.12 | 0 | 0 | 63.85 | 98.37 | 99.46 | — | 102.85 | 104.35 | 104.35 | 199.82 |
| sc | 4 | 0.13 | 0.67 | 0.04 | 0.04 | 0.39 | 31.11 | 31.36 | 87.41 | 91.32 | 55.55 | 0 | 0 | 63.95 | 93.55 | 92.73 | — | 119.43 | 122.46 | 122.46 | 208.19 |

Note for `sc` rows: orientation "—" (no operator register); "near" = min(B35, C35) and "far" = max(B35, C35) distances; for `op`/`opnt` "near" = B35 (FWD) or C35 (FLIP), "far" = the other. Full per-residue min distances, base min distances and sub-2 Å atom pairs are in `results/af3_10model_table.json`.

---

## Appendix B — Claim-by-claim verdict

| Claim [1] | What this package tested | Result | Verdict |
| --- | --- | --- | --- |
| Upf31 = IncP-1β plasmid gene, predicted DNA methylase | CP014846 complement(17491..18165) = AMR82478.1; CDD Dam 2–167; IPR012327; DPPY 92–95 | 100 % identical; 127 homologs DPPY 100 %; Elg 2025 negative methylation [2] | **supported** |
| Operator 18 bp `ATCG-N₁₀-CGAT` in arrays | regex on CP014846.1 and NZ_OR146256.1 | 16 operators each; arrays; nested 18201→18245 | **supported** |
| Base 15 = 15th base from operator centre | 14.5 bp = 1.38 turn ≈ 49 Å; window 35 both strands C | plus 18224 C, minus 18195 C | **supported** (geometry) |
| Bisulfite 31 % (13,838 reads), 32,766 C scan | not re-analysed | — | **[미확인]** |
| PacBio 96/99 arrest | not re-analysed | — | **[미확인]** |
| Nanopore 57 % vs 12 % | not re-analysed | — | **[미확인]** |
| Phe185↔base 9, Arg186↔base 7 covariation (824 lineage) | 127 UniProt homologs; AF3 geometry | conservation: F185 98.4 % aromatic, R186 55.9 % R; AF3: F185→base pair 9, R186→base pair 7 | **partial** (geometry yes; covariation [미확인]) |
| Upf31–operator docking | AF3 3 jobs × 5 models (op, opnt, sc) | complete 5/5 separation on ipTM, pTM, pair ipTM, PAE, pLDDT, contacts; template-free reproduces | **supported** (relative), absolute ipTM 0.30–0.42 **low–moderate** |
| Methylation of base 15 by Upf31 | DPPY→base 15 geometry in AF3 | near base-15 nucleotide 10.55–14.60 Å; base 16.62–20.49 Å; D92–base 17.85–21.58 Å; no direct transfer geometry | **not supported** in static model |
| Which strand (plus 18224 C vs minus 18195 C) | orientation F185 contact | 6 FWD / 4 FLIP | **ambiguous** |
| AFDB fold as independent evidence | AFDB templates 2DPM, 2G1P, 4RTQ, 1YF3; AF3 templates 2DPM, 7M6B; template-free job 129004 | template circularity for fold; DNA docking template-free | **circular for fold; docking is not** |
| ESMFold2 6/8 complexes | — | not re-analysed | **[미확인]** |
| Prior independent audit | Zenodo, GitHub repos+issues, Europe PMC, OpenAlex, web (2026-12-27) | 0 teams (X not searched) | **0 teams** (not a priority claim) |

---

## Appendix C — Glossary

| Term | Definition |
| --- | --- |
| Operator | 18-bp motif `ATCG-N₁₀-CGAT` (`ATCG.{10}CGAT`); 16 copies in CP014846.1; the chosen one is 18201–18218 `ATCGTCAGAAATGGCGAT`, 36 bp upstream of the `upf31` start codon. |
| Window | 40 bp dsDNA `CP014846.1:18190–18229`; plus strand B and reverse-complement strand C (positions 1–40 each, 5′→3′). Operator = window 12–29. |
| Base 15 | The 15th base from the operator centre (14.5 bp, 1.38 turn ≈ 49 Å); window position 35 on both strands: B35 = plus-orientation C (18224), C35 = minus-orientation C (18195). B35 pairs with C6 (G); C35 pairs with B6 (G). |
| Base-pair shell k | k = 1 central pair … 9 terminal `A–T` pair of the 18-bp operator; shell k comprises nucleotides (20−k, 20+k) on B and their partners on C. |
| DPPY | Motif IV of N6-adenine MTases, Upf31 residues 92–95 (D92, P93, P94, Y95); catalytic Asp is D92. |
| Orientation | *forward*: F185 contacts C12/C13 → DPPY faces the plus-strand base-15 C (B35). *flipped*: F185 contacts B12/B13 → DPPY faces the minus-strand base-15 C (C35). |
| Chain map (verified) | A = Upf31 (224 aa, 224 tokens) · B = 40 nt plus-strand DNA (40 tokens) · C = 40 nt complementary DNA (40 tokens) — output mmCIF sequences and token counts, all 15 models. |
| ipTM / pTM | AF3 interface / predicted TM-score; chain-pair ipTM and chain-pair PAE min from `summary_confidences`. |
| `has_clash` | AF3 summary flag (0.0 in all 15 models) — does not reflect the sub-2 Å contacts counted here. |
| Template-free job (`opnt`) | AF3 job 129004 with `useStructureTemplate: false`; no `templates/` directory, no template hits. |
| [지지] / [미확인] | Supported by this audit / not reproduced (data not public or read-level re-analysis not done). |

---

**문서 최종 업데이트: 2026-12-28 11:36 KST.** All numbers in this manuscript were recomputed from the raw AF3 outputs (3 jobs × 5 models = 15 models; seeds 129001, 129002, 129004) and the Phase-1 result JSONs by the scripts in `scripts/`. This is a computational preprint (v1.0.0 published preprint; Version DOI 10.5281/zenodo.25703264; Concept DOI 10.5281/zenodo.25703263); no wet-lab data; not medical advice. AlphaFold Server output is subject to the AlphaFold Server Output Terms of Use.
