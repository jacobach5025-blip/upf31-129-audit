#!/usr/bin/env python3
# 업데이트: 2026-12-28 11:20 KST
"""01_analyze_af3_10models.py — Claude Conjecture #129 (IncP-1 Upf31 DNA methylation)

Recomputes all AF3 metrics for the two completed complex jobs (5 models each = 10 models)
directly from the local raw AF3 output. Reads only local files; writes results/.

Raw input (default root ../../../research/upf31-129, override with --af3-root):
  af3_operator_complex_40bp/   Upf31(224 aa) + operator 40 bp dsDNA   (seed 129001)
  af3_scrambled_complex_40bp/  Upf31(224 aa) + scrambled 40 bp dsDNA  (seed 129002)

Chain identity (asserted from the output mmCIF label_asym_id + sequences, and from the
full-data token counts — NOT assumed from the input order):
  A = Upf31, 224 aa (MRY...EAVE)                   224 tokens
  B = 40 nt DNA strand (plus 5'->3' window sequence)  40 tokens
  C = 40 nt complementary DNA strand (reverse complement) 40 tokens

Outputs (results/):
  af3_10model_table.json / .csv
  af3_summary.json
  verified_numbers.json
"""
import argparse
import hashlib
import json
import os
from collections import Counter, defaultdict

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
RES = os.path.join(PKG, "results")
os.makedirs(RES, exist_ok=True)

UPDATE_TS = "2026-12-28 11:20 KST"

UPF31 = ("MRYPGGKGGAGVYQTIINNIPPHDTYIETHLGGGNILERKRPAARSIGIDIDREVIQAWQQLDVDGLELHCGDAVAWLEGHAFT"
         "GREFVYVDPPYVMDSRRGGKLYRHEYDDADHVRLLDVLAGLPCAVMVSGYDSPIYDSSPLATWRTIEFNAMTRGGIAIERLWMNYP"
         "EPDALHDLRYLGNNFRERERIKRKKARWQAKLAKLDPLERAAIMECLRELEAVE")
OP_PLUS = "ACTTGGCCAGCATCGTCAGAAATGGCGATGCTGTCAAGGA"   # CP014846.1:18190-18229 (+)
OP_MINUS = "TCCTTGACAGCATCGCCATTTCTGACGATGCTGGCCAAGT"
SC_PLUS = "GTACGGGGAGCAGAATCTGAAGGACTATTCCGCTTCCGAA"
SC_MINUS = "TTCGGAAGCGGAATAGTCCTTCAGATTCTGCTCCCCGTAC"

JOBS = {
    "op": {"dir": "af3_operator_complex_40bp", "stem": "fold_upf31_129_operator_complex_40bp",
           "seed": "129001", "name": "UPF31_129_operator_complex_40bp",
           "B": OP_PLUS, "C": OP_MINUS,
           "label": "operator 40 bp dsDNA (CP014846.1:18190-18229)"},
    "sc": {"dir": "af3_scrambled_complex_40bp", "stem": "fold_upf31_129_scrambled_complex_40bp",
           "seed": "129002", "name": "UPF31_129_scrambled_complex_40bp",
           "B": SC_PLUS, "C": SC_MINUS,
           "label": "composition-matched scrambled 40 bp dsDNA"},
}

# Optional third job: template-free operator complex (seed 129004). If its output folder
# exists under --af3-root it is analysed automatically and the table grows to 15 models.
OPTIONAL_JOBS = {
    "opnt": {"dir": "af3_operator_40bp_notemplate", "stem": "fold_upf31_129_operator_40bp_notemplate",
             "seed": "129004", "name": "UPF31_129_operator_40bp_notemplate",
             "B": OP_PLUS, "C": OP_MINUS,
             "label": "operator 40 bp dsDNA, useStructureTemplate=false (seed 129004)"},
}

AA3 = {"ALA": "A", "ARG": "R", "ASN": "N", "ASP": "D", "CYS": "C", "GLN": "Q", "GLU": "E", "GLY": "G",
       "HIS": "H", "ILE": "I", "LEU": "L", "LYS": "K", "MET": "M", "PHE": "F", "PRO": "P", "SER": "S",
       "THR": "T", "TRP": "W", "TYR": "Y", "VAL": "V"}
NT1 = {"DA": "A", "DC": "C", "DG": "G", "DT": "T"}
DNA_BACKBONE = {"P", "OP1", "OP2", "OP3", "O5'", "C5'", "C4'", "O4'", "C3'", "O3'", "C2'", "O2'", "C1'"}


def load_cif(path):
    lines = open(path).read().splitlines()
    i0 = [i for i, l in enumerate(lines) if l.strip() == "_atom_site.group_PDB"][0]
    cols = []
    j = i0
    while lines[j].startswith("_atom_site."):
        cols.append(lines[j].strip())
        j += 1
    atoms = []
    for l in lines[j:]:
        if l.startswith("#"):
            break
        f = l.split()
        if len(f) < len(cols):
            continue
        d = dict(zip(cols, f))
        atoms.append(dict(
            rec=d["_atom_site.group_PDB"], el=d["_atom_site.type_symbol"],
            atom=d["_atom_site.label_atom_id"].strip('"'), comp=d["_atom_site.label_comp_id"],
            chain=d["_atom_site.label_asym_id"],
            res=int(d["_atom_site.label_seq_id"]),
            x=float(d["_atom_site.Cartn_x"]), y=float(d["_atom_site.Cartn_y"]),
            z=float(d["_atom_site.Cartn_z"]),
            plddt=float(d["_atom_site.B_iso_or_equiv"])))
    return atoms


def xyz(atoms, res=None, base_only=False):
    sel = [a for a in atoms if (res is None or a["res"] in res)]
    if base_only:
        sel = [a for a in sel if a["atom"].replace("'", "") not in {b.replace("'", "") for b in DNA_BACKBONE}]
    return np.array([[a["x"], a["y"], a["z"]] for a in sel], dtype=float), sel


def dmat(X, Y):
    if len(X) == 0 or len(Y) == 0:
        return np.zeros((len(X), len(Y)))
    return np.sqrt(((X[:, None, :] - Y[None, :, :]) ** 2).sum(-1))


def seq_from_cif(atoms, chain):
    """Protein (CA atoms) or DNA (P atoms) sequence from the mmCIF."""
    seen = {}
    for a in atoms:
        if a["chain"] != chain or a["res"] in seen:
            continue
        if chain == "A" and a["atom"] == "CA":
            seen[a["res"]] = AA3[a["comp"]]
        elif chain != "A" and a["atom"] == "P":
            seen[a["res"]] = NT1[a["comp"]]
    return "".join(seen[k] for k in sorted(seen))


def fn_packaged(key):
    return {"op": "af3_upf31_129_operator_complex_40bp.json",
            "sc": "af3_upf31_129_scrambled_complex_40bp.json",
            "opnt": "af3_upf31_129_operator_complex_40bp_notemplate.json"}[key]


def verify_inputs(af3_root):
    checks = {}
    for key, j in JOBS.items():
        d = os.path.join(af3_root, j["dir"])
        raw = json.load(open(os.path.join(d, j["stem"] + "_job_request.json")))
        jr = (raw if isinstance(raw, list) else [raw])[0]
        prot = [s for s in jr["sequences"] if "proteinChain" in s][0]["proteinChain"]
        dnas = [s for s in jr["sequences"] if "dnaSequence" in s]
        packaged = json.load(open(os.path.join(PKG, "inputs", fn_packaged(key))))
        pj = (packaged if isinstance(packaged, list) else [packaged])[0]
        tdir = os.path.join(af3_root, j["dir"], "templates")
        checks[key] = dict(
            name=jr["name"], seed=str(jr["modelSeeds"][0]), seed_expected=j["seed"],
            template_dir_present=os.path.isdir(tdir),
            useStructureTemplate_expected=("opnt" not in key),
            protein_len=len(prot["sequence"]), protein_equals_Upf31=(prot["sequence"] == UPF31),
            useStructureTemplate=prot.get("useStructureTemplate"),
            dna_count=len(dnas),
            dna_seq_1=dnas[0]["dnaSequence"]["sequence"], dna_seq_2=dnas[1]["dnaSequence"]["sequence"],
            dna_sequences_match=(dnas[0]["dnaSequence"]["sequence"] == j["B"]
                                 and dnas[1]["dnaSequence"]["sequence"] == j["C"]),
            packaged_input_identical=(packaged == (raw if isinstance(raw, list) else [raw])),
            dialect=jr.get("dialect"), version=jr.get("version"))
        assert checks[key]["seed"] == j["seed"]
        assert checks[key]["protein_equals_Upf31"] and checks[key]["dna_sequences_match"]
        assert checks[key]["useStructureTemplate"] == checks[key]["useStructureTemplate_expected"], key
        assert checks[key]["template_dir_present"] == checks[key]["useStructureTemplate"], key
    return checks


def template_summary(af3_root, key):
    j = JOBS[key]
    d = os.path.join(af3_root, j["dir"], "templates")
    if not os.path.isdir(d):
        return {"present": False, "n_hits": 0, "hits": [],
                "note": "no templates/ directory in this AF3 output (useStructureTemplate=false)"}
    hits = json.load(open(os.path.join(d, j["stem"] + "_template_hits_chains_a_query_to_hit.json")))
    out = []
    for i, h in enumerate(hits):
        cif = os.path.join(d, h["name"])
        entry = None
        for line in open(cif):
            if line.startswith("_entry.id"):
                entry = line.split()[1].strip()
                break
            if line.startswith("data_"):
                entry = line.strip()[5:]
        qi = h["queryIndices"]
        out.append(dict(hit=i, entry=entry, n_aligned=len(qi),
                        query_range_0based=[min(qi), max(qi)],
                        query_range_1based=[min(qi) + 1, max(qi) + 1]))
    return {"present": True, "n_hits": len(out), "hits": out}


def analyze_model(af3_root, key, m):
    j = JOBS[key]
    d = os.path.join(af3_root, j["dir"])
    stem = j["stem"]
    s = json.load(open(os.path.join(d, f"{stem}_summary_confidences_{m}.json")))
    fd = json.load(open(os.path.join(d, f"{stem}_full_data_{m}.json")))
    atoms = load_cif(os.path.join(d, f"{stem}_model_{m}.cif"))

    A = [a for a in atoms if a["chain"] == "A"]
    B = [a for a in atoms if a["chain"] == "B"]
    C = [a for a in atoms if a["chain"] == "C"]

    # ---- chain identity verification from the CIF itself ----
    assert seq_from_cif(atoms, "A") == UPF31, "chain A is not Upf31 (224 aa)"
    assert seq_from_cif(atoms, "B") == j["B"], "chain B is not the job plus-strand 40-mer"
    assert seq_from_cif(atoms, "C") == j["C"], "chain C is not the job complementary 40-mer"
    comp_A, comp_B, comp_C = Counter(a["comp"] for a in A), Counter(a["comp"] for a in B), Counter(a["comp"] for a in C)
    assert len(comp_A) == 20 and set(comp_B) <= {"DA", "DC", "DG", "DT"} and set(comp_C) <= {"DA", "DC", "DG", "DT"}

    tokch = np.array(fd["token_chain_ids"])
    atomch = np.array(fd["atom_chain_ids"])
    pld = np.array(fd["atom_plddts"], dtype=float)
    token_counts = {c: int((tokch == c).sum()) for c in "ABC"}
    atom_counts = {c: int((atomch == c).sum()) for c in "ABC"}
    assert token_counts == {"A": 224, "B": 40, "C": 40}, token_counts
    assert s["chain_ids"] == ["A", "B", "C"], s["chain_ids"]

    # ---- pLDDT ----
    pA_all = round(float(np.mean([a["plddt"] for a in A])), 2)
    pA_ca = round(float(np.mean([a["plddt"] for a in A if a["atom"] == "CA"])), 2)
    pB = round(float(np.mean([a["plddt"] for a in B])), 2)
    pC = round(float(np.mean([a["plddt"] for a in C])), 2)
    pDNA = round(float(np.mean([a["plddt"] for a in atoms if a["chain"] in "BC"])), 2)

    def res_plddt(lo, hi):
        vals = [a["plddt"] for a in A if lo <= a["res"] <= hi]
        return round(float(np.mean(vals)), 2)

    pld_helix = res_plddt(184, 199)
    pld_dppy = res_plddt(92, 95)
    pld_F185 = res_plddt(185, 185)
    pld_R186 = res_plddt(186, 186)
    pld_D92 = res_plddt(92, 92)

    # ---- geometry ----
    XA, _ = xyz(A)
    XB, _ = xyz(B)
    XC, _ = xyz(C)
    XD = np.vstack([XB, XC])
    D_AD = dmat(XA, XD)
    n_AB = int((dmat(XA, XB) < 4.0).sum())
    n_AC = int((dmat(XA, XC) < 4.0).sum())
    n_lt4 = n_AB + n_AC
    n_lt2 = int((D_AD < 2.0).sum())
    n_lt15 = int((D_AD < 1.5).sum())
    min_AD = round(float(D_AD.min()), 2)

    # contact residues (protein <=4 A of any DNA heavy atom)
    resmin = {}
    for i, a in enumerate(A):
        r = a["res"]
        v = float(D_AD[i].min())
        resmin[r] = min(resmin.get(r, 1e9), v)
    contact_res = sorted(r for r, v in resmin.items() if v < 4.0)

    # sub-2 A atom pairs (residue-level summary)
    sub2_pairs = []
    idx = np.argwhere(D_AD < 2.0)
    DnaAtoms = B + C
    for i, jj in idx:
        pa = A[i]          # D_AD = dmat(XA, XD): rows = protein atoms, columns = DNA atoms
        dna = DnaAtoms[jj]
        sub2_pairs.append(dict(dna_chain=dna["chain"], dna_pos=dna["res"], dna_comp=dna["comp"],
                               dna_atom=dna["atom"], prot_res=pa["res"], prot_aa=pa["comp"],
                               prot_atom=pa["atom"], dist=round(float(D_AD[i, jj]), 2)))

    # base-only contacts per DNA strand (nucleotide position -> min distance to any protein atom)
    XBb, sb = xyz(B, base_only=True)
    XCb, sc = xyz(C, base_only=True)
    db = dmat(XA, XBb)
    dc = dmat(XA, XCb)
    b_base_min = defaultdict(lambda: 1e9)
    for i, a in enumerate(sb):
        b_base_min[a["res"]] = min(b_base_min[a["res"]], float(db[:, i].min()))
    c_base_min = defaultdict(lambda: 1e9)
    for i, a in enumerate(sc):
        c_base_min[a["res"]] = min(c_base_min[a["res"]], float(dc[:, i].min()))
    b_base_contacts = {int(p): round(float(v), 2) for p, v in sorted(b_base_min.items()) if v < 4.0}
    c_base_contacts = {int(p): round(float(v), 2) for p, v in sorted(c_base_min.items()) if v < 4.0}

    # F185 / R186 to DNA
    XF185, _ = xyz(A, res={185})
    XR186, _ = xyz(A, res={186})
    d_F185 = round(float(dmat(XF185, XD).min()), 2)
    d_R186 = round(float(dmat(XR186, XD).min()), 2)
    d_FR = round(min(d_F185, d_R186), 2)

    # F185 / R186 to DNA bases, per nucleotide position
    def res_to_dna_bases(Xr):
        out = {}
        for ch, Xbas, letters in (("B", XBb, j["B"]), ("C", XCb, j["C"])):
            dm = dmat(Xr, Xbas)
            pos_min = defaultdict(lambda: 1e9)
            for i, a in enumerate(sb if ch == "B" else sc):
                pos_min[a["res"]] = min(pos_min[a["res"]], float(dm[:, i].min()))
            for p, v in pos_min.items():
                if v < 4.0:
                    out[f"{ch}{p}({letters[p - 1]})"] = round(v, 2)
        return out

    F185_bases = res_to_dna_bases(XF185)
    R186_bases = res_to_dna_bases(XR186)

    # nucleotide-level (all heavy atoms, including sugar-phosphate) contacts < 4 A
    def res_to_dna_nucleotides(Xr):
        out = {}
        for ch, Xd, letters in (("B", XB, j["B"]), ("C", XC, j["C"])):
            dm = dmat(Xr, Xd)
            atoms_list = B if ch == "B" else C
            pos_min = defaultdict(lambda: 1e9)
            for i, a in enumerate(atoms_list):
                pos_min[a["res"]] = min(pos_min[a["res"]], float(dm[:, i].min()))
            for p, v in pos_min.items():
                if v < 4.0:
                    out[f"{ch}{p}({letters[p - 1]})"] = round(v, 2)
        return out

    F185_nt = res_to_dna_nucleotides(XF185)
    R186_nt = res_to_dna_nucleotides(XR186)

    # operator base-pair shell index: base==1 at the center (B20/C21 and B21/C20), base k = (20+k, 21-k)
    def shell_index(pos):
        return abs(pos - 20.5) + 0.5  # 1..20; pair k if shell = k

    def shell_dist(Xr):
        out = {}
        for ch, atoms_list, Xbas in (("B", B, XBb), ("C", C, XCb)):
            for k in range(1, 10):
                pos_pair = [p for p in (20 + k, 21 - k)]
                dm = dmat(Xr, Xbas)
                dmin = 1e9
                for i, a in enumerate(sb if ch == "B" else sc):
                    if a["res"] in pos_pair:
                        dmin = min(dmin, float(dm[:, i].min()))
                out[f"{ch}_basepair_k{k}"] = round(dmin, 2)
        return out

    F185_shells = shell_dist(XF185)
    R186_shells = shell_dist(XR186)

    # DPPY (92-95) and D92 to the base-15 nucleotide on strand B (window 35 = C) and its
    # paired nucleotide C6(G); also the symmetric minus-orientation base-15 nucleotide C35(C)
    XDPPY, _ = xyz(A, res={92, 93, 94, 95})
    XD92, _ = xyz(A, res={92})
    XB35, _ = xyz(B, res={35})
    XC6, _ = xyz(C, res={6})
    XC35, _ = xyz(C, res={35})
    XB6, _ = xyz(B, res={6})
    XB35b, _ = xyz(B, res={35}, base_only=True)
    XC6b, _ = xyz(C, res={6}, base_only=True)
    XC35b, _ = xyz(C, res={35}, base_only=True)
    XB6b, _ = xyz(B, res={6}, base_only=True)
    d_DPPY_B35 = round(float(dmat(XDPPY, XB35).min()), 2)
    d_DPPY_C6 = round(float(dmat(XDPPY, XC6).min()), 2)
    d_DPPY_B35_base = round(float(dmat(XDPPY, XB35b).min()), 2)
    d_DPPY_C6_base = round(float(dmat(XDPPY, XC6b).min()), 2)
    d_D92_B35_base = round(float(dmat(XD92, XB35b).min()), 2)
    d_D92_C6_base = round(float(dmat(XD92, XC6b).min()), 2)
    d_D92_B35 = round(float(dmat(XD92, XB35).min()), 2)
    d_B35_C6 = round(float(dmat(XB35, XC6).min()), 2)
    d_DPPY_C35 = round(float(dmat(XDPPY, XC35).min()), 2)
    d_DPPY_C35_base = round(float(dmat(XDPPY, XC35b).min()), 2)
    d_D92_C35_base = round(float(dmat(XD92, XC35b).min()), 2)
    d_C35_B6 = round(float(dmat(XC35, XB6).min()), 2)

    def closest_prot_to(Xtarget):
        dm = dmat(Xtarget, XA)
        jbest = int(dm.min(0).argmin())
        i = int(dm[:, jbest].argmin())
        return dict(prot_res=A[jbest]["res"], prot_aa=AA3[A[jbest]["comp"]], prot_atom=A[jbest]["atom"],
                    dist=round(float(dm[i, jbest]), 2))

    cp_B35_base = closest_prot_to(XB35b)
    cp_C6_base = closest_prot_to(XC6b)
    cp_B35_all = closest_prot_to(XB35)  # nucleotide including phosphate
    cp_C6_all = closest_prot_to(XC6)
    cp_C35_base = closest_prot_to(XC35b)
    cp_C35_all = closest_prot_to(XC35)

    if any(k.startswith("C12") or k.startswith("C13") for k in F185_nt):
        orientation = "forward"       # F185 on C12/C13 -> DPPY faces the plus-strand base-15 C (B35)
        near_dppy, near_base, near_d92base, near_closest = d_DPPY_B35, d_DPPY_B35_base, d_D92_B35_base, cp_B35_base
        far_dppy = d_DPPY_C35
    elif any(k.startswith("B12") or k.startswith("B13") for k in F185_nt):
        orientation = "flipped"       # F185 on B12/B13 -> DPPY faces the minus-strand base-15 C (C35)
        near_dppy, near_base, near_d92base, near_closest = d_DPPY_C35, d_DPPY_C35_base, d_D92_C35_base, cp_C35_base
        far_dppy = d_DPPY_B35
    else:
        orientation = "none"
        near_dppy = min(d_DPPY_B35, d_DPPY_C35)
        near_base = min(d_DPPY_B35_base, d_DPPY_C35_base)
        near_d92base = min(d_D92_B35_base, d_D92_C35_base)
        near_closest = cp_B35_base if d_DPPY_B35 <= d_DPPY_C35 else cp_C35_base
        far_dppy = max(d_DPPY_B35, d_DPPY_C35)

    # contacts to the operator vs outside (operator = B12..29 / C12..29 in the 40-bp window)
    op_B = set(range(12, 30))
    op_C = {41 - p for p in op_B}  # C positions paired with B12..29 = C12..29 (symmetric here)
    def contact_by_region():
        in_op = 0
        out_op = 0
        dmB = dmat(XA, XB)
        dmC = dmat(XA, XC)
        iB = np.argwhere(dmB < 4.0)
        iC = np.argwhere(dmC < 4.0)
        for i, jj in iB:
            if B[jj]["res"] in op_B:
                in_op += 1
            else:
                out_op += 1
        for i, jj in iC:
            if C[jj]["res"] in op_C:
                in_op += 1
            else:
                out_op += 1
        return in_op, out_op

    n_contact_operator, n_contact_outside = contact_by_region()

    # ---- confidence matrix summary ----
    cpi = s["chain_pair_iptm"]
    cpm = s["chain_pair_pae_min"]
    pair_iptm = dict(AB=float(cpi[0][1]), AC=float(cpi[0][2]), BC=float(cpi[1][2]))
    pair_pae = dict(A_to_B=float(cpm[0][1]), A_to_C=float(cpm[0][2]), B_to_A=float(cpm[1][0]),
                    C_to_A=float(cpm[2][0]), B_to_C=float(cpm[1][2]), C_to_B=float(cpm[2][1]))
    pae_A_to_DNA = round(min(pair_pae["A_to_B"], pair_pae["A_to_C"]), 2)
    pae_DNA_to_A = round(min(pair_pae["B_to_A"], pair_pae["C_to_A"]), 2)

    row = dict(
        job=key, model=m, seed=j["seed"], job_name=j["name"],
        iptm=s["iptm"], ptm=s["ptm"], ranking_score=s.get("ranking_score"),
        has_clash=s["has_clash"], fraction_disordered=s.get("fraction_disordered"),
        chain_iptm_A=float(s["chain_iptm"][0]), chain_iptm_B=float(s["chain_iptm"][1]),
        chain_iptm_C=float(s["chain_iptm"][2]),
        pair_iptm_AB=round(pair_iptm["AB"], 3), pair_iptm_AC=round(pair_iptm["AC"], 3),
        pair_iptm_BC=round(pair_iptm["BC"], 3),
        pae_min_A_to_DNA=pae_A_to_DNA, pae_min_DNA_to_A=pae_DNA_to_A,
        pae_min_A_to_B=pair_pae["A_to_B"], pae_min_A_to_C=pair_pae["A_to_C"],
        pae_min_B_to_A=pair_pae["B_to_A"], pae_min_C_to_A=pair_pae["C_to_A"],
        pae_min_B_to_C=pair_pae["B_to_C"], pae_min_C_to_B=pair_pae["C_to_B"],
        plddt_A_all=pA_all, plddt_A_CA=pA_ca, plddt_B=pB, plddt_C=pC, plddt_DNA=pDNA,
        plddt_helix_184_199=pld_helix, plddt_DPPY_92_95=pld_dppy,
        plddt_F185=pld_F185, plddt_R186=pld_R186, plddt_D92=pld_D92,
        contacts_lt4_AB=n_AB, contacts_lt4_AC=n_AC, contacts_lt4_total=n_lt4,
        contacts_lt2=n_lt2, contacts_lt15=n_lt15, min_atom_dist_A_DNA=min_AD,
        n_contact_res=len(contact_res), contact_res=contact_res,
        n_contact_operator=n_contact_operator, n_contact_outside=n_contact_outside,
        d_F185_DNA=d_F185, d_R186_DNA=d_R186, d_FR_DNA=d_FR,
        F185_base_contacts=F185_bases, R186_base_contacts=R186_bases,
        F185_nucleotide_contacts=F185_nt, R186_nucleotide_contacts=R186_nt,
        F185_basepair_shell=F185_shells, R186_basepair_shell=R186_shells,
        base_contacts_B=b_base_contacts, base_contacts_C=c_base_contacts,
        d_DPPY_B35=d_DPPY_B35, d_DPPY_C6=d_DPPY_C6,
        d_DPPY_B35_base=d_DPPY_B35_base, d_DPPY_C6_base=d_DPPY_C6_base,
        d_D92_B35_base=d_D92_B35_base, d_D92_C6_base=d_D92_C6_base, d_D92_B35=d_D92_B35,
        d_B35_C6=d_B35_C6,
        d_DPPY_C35=d_DPPY_C35, d_DPPY_C35_base=d_DPPY_C35_base, d_D92_C35_base=d_D92_C35_base,
        d_C35_B6=d_C35_B6,
        closest_to_B35_base=cp_B35_base, closest_to_C6_base=cp_C6_base,
        closest_to_B35_all=cp_B35_all, closest_to_C6_all=cp_C6_all,
        closest_to_C35_base=cp_C35_base, closest_to_C35_all=cp_C35_all,
        orientation=orientation,
        d_DPPY_near_base15=near_dppy, d_DPPY_near_base15_base=near_base,
        d_D92_near_base15_base=near_d92base, d_DPPY_far_base15=far_dppy,
        closest_to_near_base15_base=near_closest,
        sub2_pairs=sub2_pairs,
        token_counts=token_counts, atom_counts=atom_counts,
        chain_comp_A=dict(comp_A), chain_comp_B=dict(comp_B), chain_comp_C=dict(comp_C),
    )
    extra = dict(sub2_pairs=sub2_pairs, contact_res=contact_res,
                 res_min_dist={str(r): round(float(v), 2) for r, v in sorted(resmin.items())},
                 base_min_dist_B={str(p): round(float(v), 2) for p, v in b_base_min.items()},
                 base_min_dist_C={str(p): round(float(v), 2) for p, v in c_base_min.items()})
    return row, extra


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--af3-root", default=os.path.join(os.path.dirname(os.path.dirname(PKG)),
                                                        "research", "upf31-129"))
    args = ap.parse_args()
    af3_root = os.path.abspath(args.af3_root)
    assert os.path.isdir(af3_root), af3_root

    for k, v in OPTIONAL_JOBS.items():
        if os.path.isdir(os.path.join(af3_root, v["dir"])):
            JOBS[k] = v
            print("optional job found and included:", k, v["dir"])

    input_checks = verify_inputs(af3_root)
    templates = {k: template_summary(af3_root, k) for k in JOBS}

    rows, extras = [], {}
    for key in JOBS:
        for m in range(5):
            row, extra = analyze_model(af3_root, key, m)
            rows.append(row)
            extras[f"{key}_m{m}"] = extra

    flat_cols = [k for k in rows[0] if not isinstance(rows[0][k], (list, dict))]
    df = pd.DataFrame([{k: r[k] for k in flat_cols} for r in rows])
    df.to_csv(os.path.join(RES, "af3_10model_table.csv"), index=False)

    table = dict(
        update=UPDATE_TS,
        description="AF3 #129 — 2 complex jobs x 5 models; chains A=Upf31 (224 aa), B=40 nt plus-strand DNA, C=40 nt complementary DNA",
        chains={
            "A": "Upf31, 224 aa (AMR82478.1 / A0A142JWL6), 224 tokens",
            "B": "40 nt DNA strand, plus 5'->3' window (CP014846.1:18190-18229 for operator job), 40 tokens",
            "C": "40 nt complementary DNA strand (reverse complement of B), 40 tokens",
        },
        input_checks=input_checks,
        templates=templates,
        rows=rows,
        extras=extras,
    )
    json.dump(table, open(os.path.join(RES, "af3_10model_table.json"), "w"), ensure_ascii=False, indent=1)

    # ---------- summary ranges ----------
    def rng_of(v):
        return [float(min(v)), float(max(v))]

    def vals(key, field):
        return [r[field] for r in rows if r["job"] == key]

    def rng(key, field):
        v = vals(key, field)
        return [float(min(v)), float(max(v))]

    metrics = ["iptm", "ptm", "ranking_score", "pair_iptm_AB", "pair_iptm_AC", "pair_iptm_BC",
               "pae_min_A_to_DNA", "pae_min_DNA_to_A", "pae_min_A_to_B", "pae_min_A_to_C",
               "pae_min_B_to_A", "pae_min_C_to_A", "pae_min_B_to_C", "pae_min_C_to_B",
               "plddt_A_all", "plddt_A_CA", "plddt_B", "plddt_C", "plddt_DNA",
               "plddt_helix_184_199", "plddt_DPPY_92_95", "plddt_F185", "plddt_R186", "plddt_D92",
               "contacts_lt4_AB", "contacts_lt4_AC", "contacts_lt4_total", "contacts_lt2", "contacts_lt15",
               "min_atom_dist_A_DNA", "n_contact_res", "n_contact_operator", "n_contact_outside",
               "d_F185_DNA", "d_R186_DNA", "d_FR_DNA",
               "d_DPPY_B35", "d_DPPY_C6", "d_DPPY_B35_base", "d_DPPY_C6_base",
               "d_D92_B35_base", "d_D92_C6_base", "d_B35_C6",
               "d_DPPY_C35", "d_DPPY_C35_base", "d_D92_C35_base", "d_C35_B6",
               "d_DPPY_near_base15", "d_DPPY_near_base15_base", "d_D92_near_base15_base", "d_DPPY_far_base15"]

    summary = {"update": UPDATE_TS, "ranges": {}, "comparison": {}}
    for key in JOBS:
        summary["ranges"][key] = {m: rng(key, m) for m in metrics}
        # PAE-min values over all ten (model x strand) entries, as in the headline
        summary["ranges"][key]["pae_min_A_to_DNA_entries"] = [
            float(min(min(vals(key, "pae_min_A_to_B")), min(vals(key, "pae_min_A_to_C")))),
            float(max(max(vals(key, "pae_min_A_to_B")), max(vals(key, "pae_min_A_to_C"))))]
        summary["ranges"][key]["pae_min_DNA_to_A_entries"] = [
            float(min(min(vals(key, "pae_min_B_to_A")), min(vals(key, "pae_min_C_to_A")))),
            float(max(max(vals(key, "pae_min_B_to_A")), max(vals(key, "pae_min_C_to_A"))))]
        summary["ranges"][key]["contact_res_union"] = sorted(set(x for r in rows if r["job"] == key for x in r["contact_res"]))
        summary["ranges"][key]["contact_res_core_all5"] = sorted(set.intersection(*[
            set(r["contact_res"]) for r in rows if r["job"] == key]))
        summary["ranges"][key]["base_contacts_B_union"] = sorted(set(
            p for r in rows if r["job"] == key for p in r["base_contacts_B"]))
        summary["ranges"][key]["base_contacts_C_union"] = sorted(set(
            p for r in rows if r["job"] == key for p in r["base_contacts_C"]))
        summary["ranges"][key]["F185_base_contacts_union"] = sorted(set(
            x for r in rows if r["job"] == key for x in r["F185_base_contacts"]))
        summary["ranges"][key]["R186_base_contacts_union"] = sorted(set(
            x for r in rows if r["job"] == key for x in r["R186_base_contacts"]))
        summary["ranges"][key]["F185_nucleotide_contacts_union"] = sorted(set(
            x for r in rows if r["job"] == key for x in r["F185_nucleotide_contacts"]))
        summary["ranges"][key]["R186_nucleotide_contacts_union"] = sorted(set(
            x for r in rows if r["job"] == key for x in r["R186_nucleotide_contacts"]))
        summary["ranges"][key]["closest_to_B35_base_union"] = sorted(set(
            (r["closest_to_B35_base"]["prot_res"], r["closest_to_B35_base"]["prot_aa"]) for r in rows if r["job"] == key))
        summary["ranges"][key]["closest_to_B35_all_union"] = sorted(set(
            (r["closest_to_B35_all"]["prot_res"], r["closest_to_B35_all"]["prot_aa"]) for r in rows if r["job"] == key))
        summary["ranges"][key]["orientation_per_model"] = [r["orientation"] for r in rows if r["job"] == key]
        op_rows = [r for r in rows if r["job"] in ("op", "opnt")]
        summary["orientation_summary"] = {
            "operator_models_10": {
                "forward": [f"{r['job']}_m{r['model']}" for r in op_rows if r["orientation"] == "forward"],
                "flipped": [f"{r['job']}_m{r['model']}" for r in op_rows if r["orientation"] == "flipped"],
            },
            "d_DPPY_near_base15_operator": rng_of([r["d_DPPY_near_base15"] for r in op_rows if r["orientation"] != "none"]),
            "d_DPPY_near_base15_base_operator": rng_of([r["d_DPPY_near_base15_base"] for r in op_rows if r["orientation"] != "none"]),
            "d_DPPY_far_base15_operator": rng_of([r["d_DPPY_far_base15"] for r in op_rows if r["orientation"] != "none"]),
            "d_DPPY_near_base15_forward": rng_of([r["d_DPPY_near_base15"] for r in op_rows if r["orientation"] == "forward"]),
            "d_DPPY_far_base15_flipped": rng_of([r["d_DPPY_far_base15"] for r in op_rows if r["orientation"] == "flipped"]),
        }
        for kk in JOBS:
            rr = [r for r in rows if r["job"] == kk]
            summary["orientation_summary"][kk] = {
                "orientation_per_model": [r["orientation"] for r in rr],
                "d_DPPY_near_base15": rng_of([r["d_DPPY_near_base15"] for r in rr]),
                "d_DPPY_near_base15_base": rng_of([r["d_DPPY_near_base15_base"] for r in rr]),
                "d_DPPY_far_base15": rng_of([r["d_DPPY_far_base15"] for r in rr]),
                "closest_to_near_base15_base_res": sorted(set(
                    (r["closest_to_near_base15_base"]["prot_res"], r["closest_to_near_base15_base"]["prot_aa"]) for r in rr)),
            }

    compare_fields = ["iptm", "ptm", "ranking_score", "pair_iptm_AB", "pair_iptm_AC", "pair_iptm_BC",
                      "pae_min_A_to_DNA", "pae_min_DNA_to_A", "plddt_A_all", "plddt_A_CA", "plddt_DNA",
                      "contacts_lt4_total", "d_FR_DNA", "d_DPPY_B35", "d_DPPY_C6", "plddt_helix_184_199"]
    DIRECTION = {"iptm": 1, "ptm": 1, "ranking_score": 1, "pair_iptm_AB": 1, "pair_iptm_AC": 1,
                 "pair_iptm_BC": 0, "pae_min_A_to_DNA": -1, "pae_min_DNA_to_A": -1, "plddt_A_all": 1,
                 "plddt_A_CA": 1, "plddt_DNA": 1, "contacts_lt4_total": 0, "d_FR_DNA": 0,
                 "d_DPPY_B35": 0, "d_DPPY_C6": 0, "plddt_helix_184_199": 1}
    for f in compare_fields:
        pv = vals("op", f)
        sv = vals("sc", f)
        higher = "op" if np.mean(pv) > np.mean(sv) else ("sc" if np.mean(sv) > np.mean(pv) else "tie")
        separated = (min(pv) > max(sv)) or (max(pv) < min(sv))
        d = DIRECTION[f]
        if d > 0:
            nb = int(sum(1 for a, b in zip(pv, sv) if a > b))
        elif d < 0:
            nb = int(sum(1 for a, b in zip(pv, sv) if a < b))
        else:
            nb = None
        summary["comparison"][f] = dict(
            op_mean=round(float(np.mean(pv)), 3), sc_mean=round(float(np.mean(sv)), 3),
            higher_mean=higher, direction=d, complete_separation=bool(separated),
            n_models_op_better=nb,
            note="models within a job share one seed (pseudo-replicates)" if separated else None)
    summary["comparison"]["exact_permutation_p_one_sided_if_complete_separation"] = round(1 / 252, 5)
    summary["comparison"]["exact_permutation_p_two_sided_if_complete_separation"] = round(2 / 252, 5)
    # optional extra-job comparisons (e.g. template-free operator complex, seed 129004)
    for extra in [k for k in JOBS if k not in ("op", "sc")]:
        summary["comparison_%s" % extra] = {"job": JOBS[extra]["name"], "seed": JOBS[extra]["seed"], "ranges": summary["ranges"][extra]}
        for f in compare_fields:
            ov = vals("op", f); ev = vals(extra, f)
            summary["comparison_%s" % extra][f] = dict(
                op_mean=round(float(np.mean(ov)), 3), extra_mean=round(float(np.mean(ev)), 3),
                complete_separation=bool((min(ov) > max(ev)) or (max(ov) < min(ev))),
                note="models within a job share one seed (pseudo-replicates)")

    json.dump(summary, open(os.path.join(RES, "af3_summary.json"), "w"), ensure_ascii=False, indent=1)

    def sha(path):
        return hashlib.sha256(open(path, "rb").read()).hexdigest()

    verified = {
        "update": UPDATE_TS,
        "chain_map_evidence": {
            "cif_label_asym_id": {
                "A": "224 aa protein; CA-atom sequence identical to Upf31 (MRY...EAVE, 224 aa, 1797 heavy atoms)",
                "B": "40 nt DNA; P-atom sequence identical to the plus-strand 40-mer of the job",
                "C": "40 nt DNA; P-atom sequence identical to the reverse-complement 40-mer",
            },
            "token_counts_first_model": rows[0]["token_counts"],
            "atom_counts_first_model": rows[0]["atom_counts"],
            "summary_chain_ids": ["A", "B", "C"],
        },
        "templates": templates,
        "ranges": summary["ranges"],
        "comparison": summary["comparison"],
        "sha256": {
            "af3_10model_table.csv": sha(os.path.join(RES, "af3_10model_table.csv")),
            "af3_10model_table.json": sha(os.path.join(RES, "af3_10model_table.json")),
            "af3_summary.json": sha(os.path.join(RES, "af3_summary.json")),
        },
    }
    json.dump(verified, open(os.path.join(RES, "verified_numbers.json"), "w"), ensure_ascii=False, indent=1)

    print("== ranges ==")
    for key in JOBS:
        print(key)
        for f in ["iptm", "ptm", "pae_min_A_to_DNA", "pae_min_DNA_to_A", "plddt_A_all", "plddt_A_CA",
                  "plddt_DNA", "contacts_lt4_total", "d_F185_DNA", "d_R186_DNA", "d_DPPY_B35",
                  "d_DPPY_C6", "d_DPPY_B35_base"]:
            print("  %-22s %s" % (f, summary["ranges"][key][f]))
    print("== comparison ==")
    for f, v in summary["comparison"].items():
        if isinstance(v, dict):
            print("  %-22s op %.3f sc %.3f higher=%s sep=%s op_better=%s/5" % (
                f, v["op_mean"], v["sc_mean"], v["higher_mean"], v["complete_separation"], v["n_models_op_better"]))
    print("wrote results/af3_10model_table.{json,csv}, af3_summary.json, verified_numbers.json")


if __name__ == "__main__":
    main()
