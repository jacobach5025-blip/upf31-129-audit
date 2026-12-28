#!/usr/bin/env python3
# 업데이트: 2026-12-28 11:20 KST
"""00_phase1_headline.py — packages the Phase-1 headline numbers of the #129 audit
from the packaged Phase-1 result JSONs (as produced 2026-12-27 KST) into
results/phase1_headline.json. Also reads the raw AlphaFold DB mmCIF (optional,
--raw-root) for the per-residue pLDDT profile and template-detail rows, and the
AF3 complex template hits from results/af3_10model_table.json when present.
No network calls; deterministic from packaged files.
"""
import argparse
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
RES = os.path.join(PKG, "results")
UPDATE_TS = "2026-12-28 11:20 KST"

ap = argparse.ArgumentParser()
ap.add_argument("--raw-root", default=os.path.join(os.path.dirname(os.path.dirname(PKG)),
                                                   "research", "upf31-129", "raw"))
args = ap.parse_args()


def parse_afdb_cif(path):
    """Per-residue pLDDT (metric_value) and template-detail rows from the AFDB mmCIF."""
    lines = open(path).read().splitlines()
    plddt, tpl = {}, []
    for i, l in enumerate(lines):
        if l.strip() == "_ma_qa_metric_local.label_asym_id":
            j = i + 7
            while j < len(lines) and not lines[j].startswith("#"):
                f = lines[j].split()
                if len(f) >= 6 and f[0] == "A":
                    plddt[int(f[2])] = float(f[4])
                j += 1
        if l.strip() == "_ma_template_ref_db_details.template_id":
            j = i + 1
            while j < len(lines) and not lines[j].startswith("#"):
                f = lines[j].split()
                if len(f) >= 3:
                    tpl.append({"accession": f[0], "db": f[1], "template_id": int(f[2])})
                j += 1
    return plddt, tpl


seqv = json.load(open(os.path.join(RES, "sequence_verification.json")))
hom = json.load(open(os.path.join(RES, "homolog_conservation.json")))
nov = json.load(open(os.path.join(RES, "novelty_audit.json")))

pos = hom["positions"]
f185 = pos["185"]["counts"]
r186 = pos["186"]["counts"]
arom = f185.get("F", 0) + f185.get("Y", 0)
n185 = pos["185"]["n"]
bins = hom["by_identity_bin"]
ge90 = bins.get(">=0.90", {})

afdb_cif = os.path.join(args.raw_root, "AF-A0A142JWL6-F1-model_v6.cif")
afdb_plddt = None
afdb_tpl = None
if os.path.isfile(afdb_cif):
    pl, tpl = parse_afdb_cif(afdb_cif)
    afdb_plddt = [pl.get(i) for i in range(1, 225)]
    afdb_tpl = tpl

af3_tbl_path = os.path.join(RES, "af3_10model_table.json")
af3_complex_templates = None
if os.path.isfile(af3_tbl_path):
    af3_complex_templates = json.load(open(af3_tbl_path)).get("templates")

out = {
    "update": UPDATE_TS,
    "upf31": seqv["upf31"],
    "plasmid_CP014846": {
        "accession": seqv["CP014846"]["accession"],
        "length": seqv["CP014846"]["length"],
        "organism": seqv["CP014846"]["organism"],
        "plasmid": seqv["CP014846"]["plasmid"],
        "upf31_location": seqv["CP014846"]["upf31_location"],
        "translation_equals_AMR82478.1": seqv["CP014846"]["translation_equals_AMR82478.1"],
        "n_operators": seqv["CP014846"]["n_operators"],
        "operator_starts": [o["start_1based"] for o in seqv["CP014846"]["operators"]],
        "operators": seqv["CP014846"]["operators"],
        "operator_array_near_upf31": seqv["CP014846"]["operator_array_near_upf31"],
        "operator_spacings_all": seqv["CP014846"]["operator_spacings_all"],
        "chosen_operator": seqv["CP014846"]["chosen_operator"],
        "chosen_operator_distance_to_start_codon": seqv["CP014846"]["chosen_operator_distance_to_start_codon"],
        "second_operator_18245": seqv["CP014846"]["second_operator_18245"],
        "n_base15_C_plus": seqv["CP014846"]["n_base15_C_plus"],
        "n_base15_C_minus": seqv["CP014846"]["n_base15_C_minus"],
    },
    "pBP136": seqv["pBP136_NZ_OR146256.1"],
    "window_18190_18229": seqv["window_18190_18229"],
    "scrambled": {
        "plus_5to3": "GTACGGGGAGCAGAATCTGAAGGACTATTCCGCTTCCGAA",
        "minus_5to3": "TTCGGAAGCGGAATAGTCCTTCAGATTCTGCTCCCCGTAC",
        "composition": seqv["window_18190_18229"]["composition"],
        "gc": 0.525,
        "identity_to_operator_window": 16,
        "operator_motif_present": False,
    },
    "homolog_conservation": {
        "dataset": hom["dataset"],
        "DPPY_92_95": {str(k): pos[str(k)]["counts"] for k in (92, 93, 94, 95)},
        "F185": {"counts": f185, "n": n185, "aromatic_FY": arom, "aromatic_frac": round(arom / n185, 4)},
        "R186": {"counts": r186, "n": n185, "R_frac": round(r186.get("R", 0) / n185, 4)},
        "identity_ge_90": {"n": ge90.get("n"), "pos185": ge90.get("pos185"), "pos186": ge90.get("pos186"),
                           "pos92": ge90.get("pos92")},
        "by_identity_bin": bins,
    },
    "AFDB_model": seqv["AFDB_AF_A0A142JWL6_F1_v6"],
    "afdb_plddt_per_residue": afdb_plddt,
    "afdb_template_details": afdb_tpl,
    "af3_complex_templates": af3_complex_templates,
    "novelty_audit": {
        "github_repos_queries": len(nov["github_repos"]),
        "github_repos_zero_hits": sum(1 for v in nov["github_repos"].values() if v["total_count"] == 0),
        "github_repos_nonzero": {k: {"query": v["query"], "total_count": v["total_count"]}
                                 for k, v in nov["github_repos"].items() if v["total_count"] > 0},
        "github_issues_zero": all(v["total_count"] == 0 for v in nov["github_issues"].values()),
        "zenodo_queries": len(nov["zenodo"]),
        "zenodo_cc_all_records": nov["zenodo"]["zenodo_cc_all.json"]["total"],
        "europepmc_claude_conjectures": nov["europepmc"]["epmc_cc.json"]["hitCount"],
        "europepmc_claude_conjectures_and_129": nov["europepmc"]["epmc_cc_129.json"]["hitCount"],
        "europepmc_incp1_upf31": nov["europepmc"]["epmc_incp1_upf31.json"]["hitCount"],
        "openalex_upf31_methylation": nov["openalex"]["oa_upf31_methylation.json"]["count"],
        "openalex_upf31_incp1": nov["openalex"]["oa_upf31_incp1.json"]["count"],
        "prior_audits_found": 0,
        "scope": "Zenodo, GitHub repos+issues, Europe PMC, OpenAlex, web search (2026-12-27); X not searched",
    },
}

json.dump(out, open(os.path.join(RES, "phase1_headline.json"), "w"), ensure_ascii=False, indent=1)
print("wrote results/phase1_headline.json")
print("F185 aromatic %d/%d = %.1f%%; R186 R %d/%d = %.1f%%" % (
    arom, n185, 100 * arom / n185, r186.get("R", 0), n185, 100 * r186.get("R", 0) / n185))
print("operators:", seqv["CP014846"]["n_operators"], "chosen:", seqv["CP014846"]["chosen_operator"]["seq"])
print("AFDB pLDDT per-residue:", "loaded (%d residues)" % sum(1 for x in afdb_plddt if x is not None)
      if afdb_plddt else "raw CIF not found — run with --raw-root")
print("AFDB template details:", afdb_tpl)
print("AF3 complex templates:", af3_complex_templates)
