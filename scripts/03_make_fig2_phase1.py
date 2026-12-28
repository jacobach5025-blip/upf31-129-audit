#!/usr/bin/env python3
# 업데이트: 2026-12-28 11:20 KST
"""03_make_fig2_phase1.py — Figure 2: Phase-1 sequence, operator/base-15 geometry,
homolog conservation, AFDB pLDDT and plasmid operator map.

Reads results/phase1_headline.json, writes figures/fig2_phase1_sequence_geometry.{png,pdf}.
"""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
RES = os.path.join(PKG, "results")
FIG = os.path.join(PKG, "figures")
os.makedirs(FIG, exist_ok=True)

H = json.load(open(os.path.join(RES, "phase1_headline.json")))
W = H["window_18190_18229"]
plus = W["plus_5to3"]
minus = W["minus_5to3"]
assert len(plus) == 40 and len(minus) == 40

fig = plt.figure(figsize=(13.2, 9.4))
gs = fig.add_gridspec(2, 2, height_ratios=[1.0, 1.10], hspace=0.46, wspace=0.26,
                      left=0.055, right=0.985, top=0.925, bottom=0.075)

# ---------------- A: 40 bp window schematic ----------------
ax = fig.add_subplot(gs[0, 0])
ax.set_xlim(0, 46)
ax.set_ylim(-1.9, 5.7)
ax.axis("off")
ax.set_title("A  Operator window 18190–18229: operator (12–29) and both base-15 sites (35)",
             loc="left", fontweight="bold", fontsize=8.8)

for i, (bp, bm) in enumerate(zip(plus, minus), start=1):
    x = i - 0.5
    fc = "#F4E3B8" if 12 <= i <= 29 else "#F4F7FA"
    if i == 35:
        fc = "#F0C9B8"
    ax.add_patch(Rectangle((x - 0.5, 3.0), 1.0, 0.95, facecolor=fc, edgecolor="#CBD3DD", lw=0.5))
    ax.text(x, 3.47, bp, ha="center", va="center", fontsize=5.3, family="monospace", color="#1F2937")
    ax.add_patch(Rectangle((x - 0.5, 1.55), 1.0, 0.95, facecolor=fc, edgecolor="#CBD3DD", lw=0.5))
    ax.text(x, 2.02, bm, ha="center", va="center", fontsize=5.3, family="monospace", color="#1F2937")
ax.text(-0.4, 3.47, "plus 5′→3′", ha="right", va="center", fontsize=5.8, color="#54657A")
ax.text(-0.4, 2.02, "minus 5′→3′", ha="right", va="center", fontsize=5.8, color="#54657A")

ax.add_patch(Rectangle((11.5, 4.12), 18, 0.26, facecolor="#C8A45C", edgecolor="none"))
ax.text(20.5, 4.72, "operator 18 bp  ATCG-N₁₀-CGAT  (genome 18201–18218; 36 bp upstream of upf31 start 18165)",
        ha="center", va="center", fontsize=6.2, color="#8A6A2C", fontweight="bold")
ax.plot([20.5, 20.5], [1.05, 4.05], color="#1B2A41", lw=0.9, ls="--")
ax.text(20.5, 0.78, "center 20.5", ha="center", va="center", fontsize=6.0, color="#1B2A41")

ax.annotate("plus-orientation base 15\nwindow 35 = C = genome 18224",
            xy=(35.5, 4.0), xytext=(35.8, 5.15), fontsize=6.2, color="#B05A3C", ha="left", va="center",
            arrowprops=dict(arrowstyle="-|>", color="#B05A3C", lw=1.0))
ax.annotate("minus-orientation base 15\nwindow 35 = C = genome 18195",
            xy=(35.5, 1.45), xytext=(35.8, 0.78), fontsize=6.2, color="#B05A3C", ha="left", va="center",
            arrowprops=dict(arrowstyle="-|>", color="#B05A3C", lw=1.0))

ax.annotate("", xy=(35.0, 0.35), xytext=(20.5, 0.35),
            arrowprops=dict(arrowstyle="<->", color="#54657A", lw=0.9))
ax.text(27.7, 0.05, "14.5 bp = 1.38 turn ≈ 49 Å", ha="center", va="center", fontsize=6.0, color="#54657A")
ax.text(0, -1.15, "both strands: base 15 is C · scrambled control: same composition 11A/9C/12G/8T (GC 52.5%), no operator motif, 16/40 identity",
        ha="left", va="center", fontsize=5.8, color="#555555")
ax.text(0, -1.60, "window plus 5′-ACTTGGCCAGCATCGTCAGAAATGGCGATGCTGTCAAGGA-3′  ·  area in gold = operator; salmon = base-15 nucleotide",
        ha="left", va="center", fontsize=5.6, color="#555555", family="monospace")

# ---------------- B: homolog conservation ----------------
ax = fig.add_subplot(gs[0, 1])
cons = H["homolog_conservation"]
pos = [("92\nD", cons["DPPY_92_95"]["92"]), ("93\nP", cons["DPPY_92_95"]["93"]),
       ("94\nP", cons["DPPY_92_95"]["94"]), ("95\nY", cons["DPPY_92_95"]["95"]),
       ("185\nF", cons["F185"]["counts"]), ("186\nR", cons["R186"]["counts"])]
aa_col = {"D": "#1B2A41", "P": "#2C4360", "Y": "#C8A45C", "F": "#2B6654", "R": "#B05A3C",
          "T": "#8A97A8", "I": "#A8B4C2", "N": "#CBD3DD", "K": "#D8C3A5", "S": "#E1E6EC", "A": "#E9EDF2"}
x = np.arange(len(pos))
bottom = np.zeros(len(pos))
for j in range(6):
    vals, labs = [], []
    for k, (nm, cnt) in enumerate(pos):
        items = sorted(cnt.items(), key=lambda t: -t[1])
        if j < len(items):
            vals.append(items[j][1]); labs.append(items[j][0])
        else:
            vals.append(0); labs.append("")
    vals = np.array(vals, dtype=float)
    cols = [aa_col.get(l, "#CBD3DD") for l in labs]
    ax.bar(x, vals, bottom=bottom, width=0.55, color=cols, edgecolor="white", linewidth=0.6)
    for k, (v, l) in enumerate(zip(vals, labs)):
        if v >= 12:
            ax.text(x[k], bottom[k] + v / 2, f"{l} {int(v)}", ha="center", va="center",
                    fontsize=5.9, color="white" if l in ("D", "P", "F", "R") else "#1F2937")
    bottom += vals
ax.set_xticks(x)
ax.set_xticklabels([p[0] for p in pos], fontsize=7.0)
ax.set_ylim(0, 152)
ax.set_ylabel("count among 127 homologs", fontsize=7.4)
ax.set_title("B  Homologs (IPR012327): DPPY fixed; F185 aromatic 98.4%; R186 55.9% R",
             loc="left", fontweight="bold", fontsize=8.8)
ax.text(0.99, 0.97, "identity ≥90% (n=11): F185 11/11 · R186 11/11 · D92 11/11",
        transform=ax.transAxes, ha="right", va="top", fontsize=6.2, color="#1B2A41")
ax.grid(axis="y", alpha=0.16)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)

# ---------------- C: AFDB pLDDT profile ----------------
ax = fig.add_subplot(gs[1, 0])
pl = H.get("afdb_plddt_per_residue")
if pl:
    y = np.array([np.nan if v is None else v for v in pl], dtype=float)
    xs = np.arange(1, 225)
    ax.plot(xs, y, color="#2C4360", lw=1.1)
    ax.fill_between(xs, 0, y, color="#2C4360", alpha=0.10)
    ax.axvspan(184, 199, color="#C8A45C", alpha=0.22)
    for r in (92, 93, 94, 95, 185, 186):
        ax.axvline(r, color="#B05A3C", lw=0.7, ls=":")
    ax.text(97, 100, "DPPY 92–95", fontsize=6.2, color="#B05A3C", ha="left")
    ax.text(191, 60, "helix 184–199", fontsize=6.2, color="#8A6A2C", ha="center")
    ax.annotate("F185 84.2\nR186 86.7", xy=(185.5, 84.2), xytext=(140, 52), fontsize=6.2, color="#B05A3C",
                arrowprops=dict(arrowstyle="->", color="#B05A3C", lw=0.7))
    ax.axhline(70, color="#888888", ls="--", lw=0.8)
    ax.axhline(90, color="#888888", ls=":", lw=0.8)
    ax.text(2, 91.0, "pLDDT 90", fontsize=5.8, color="#666666")
    ax.text(2, 71.0, "pLDDT 70", fontsize=5.8, color="#666666")
    ax.set_ylim(45, 106)
    ax.set_xlim(1, 224)
    ax.set_xlabel("Upf31 residue (1–224)", fontsize=7.8)
    ax.set_ylabel("AlphaFold DB per-residue pLDDT", fontsize=7.6)
    ax.set_title("C  AFDB AF-A0A142JWL6-F1 v6 pLDDT (mean 89.78; 70.5% ≥90)",
                 loc="left", fontweight="bold", fontsize=8.8)
    ax.grid(axis="y", alpha=0.16)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)

# ---------------- D: plasmid operator map + template summary ----------------
ax = fig.add_subplot(gs[1, 1])
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.axis("off")
ax.set_title("D  CP014846.1 operator map (16 sites) and template hits",
             loc="left", fontweight="bold", fontsize=8.8)

# template text block (top half)
txt = ("Templates — every hit is an N6-adenine MTase; no DNA template in any hit\n"
       "AFDB v6 (AF-A0A142JWL6-F1): 2DPM (DpnM) · 2G1P · 4RTQ (E. coli Dam) · 1YF3 (T4 Dam)\n"
       "AF3 operator job 129001 (template on): 4 hits — 2DPM ×2 (q 2–84, 51–170) · 7M6B ×2 (q 1–79, 56–177)\n"
       "AF3 scrambled job 129002: same 4 hits · AF3 template-free operator job 129004: no templates/ (5/5 models)\n"
       "   → template-free job reproduces the operator docking signal (Fig. 1, Table 2)")
ax.text(0.0, 0.99, txt, ha="left", va="top", fontsize=6.1, color="#1B2A41", family="monospace",
        linespacing=1.45)

# plasmid map (bottom half)
x0, x1 = 0.02, 0.98
L = H["plasmid_CP014846"]["length"]


def mx(p):
    return x0 + (x1 - x0) * p / L


my = 0.44
ax.add_patch(Rectangle((x0, my), x1 - x0, 0.035, facecolor="#E1E6EC", edgecolor="#8A97A8", lw=0.7,
                       transform=ax.transAxes))
ax.add_patch(Rectangle((mx(17491), my - 0.035), mx(18165) - mx(17491), 0.105, facecolor="#2C4360",
                       edgecolor="none", transform=ax.transAxes))
ax.text(mx(17828), my - 0.075, "upf31 17491–18165 (−)", ha="center", va="top", fontsize=5.8,
        color="#2C4360", transform=ax.transAxes)
ops = H["plasmid_CP014846"]["operator_starts"]
for o in ops:
    col = "#B05A3C" if o == 18201 else "#C8A45C"
    ax.plot([mx(o), mx(o)], [my - 0.02, my + 0.13], color=col, lw=1.3 if o == 18201 else 0.9,
            transform=ax.transAxes)
ax.annotate("chosen operator 18201 · second 18245 (44 bp)", xy=(mx(18201), my + 0.13),
            xytext=(0.55, 0.70), fontsize=6.0, color="#B05A3C",
            arrowprops=dict(arrowstyle="->", color="#B05A3C", lw=0.8), transform=ax.transAxes)
for o in (30763, 38125, 44945, 59586):
    ax.text(mx(o), my - 0.085, str(o), ha="center", va="top", fontsize=5.2, color="#54657A",
            transform=ax.transAxes)
ax.text(0.0, 0.14, "16 × ATCG-N10-CGAT across the 60,711 bp plasmid; arrays 38125–38243 (28·44·46), 59586–59673 (49·38);",
        ha="left", va="top", fontsize=5.7, color="#54657A", transform=ax.transAxes)
ax.text(0.0, 0.06, "nested array 18201→18245 (44 bp); base-15 C count plus 11 + minus 3 (CP014846); pBP136 42,389 bp: 16 operators, 4 + 7",
        ha="left", va="top", fontsize=5.7, color="#54657A", transform=ax.transAxes)

fig.suptitle("Phase 1 — Upf31 #129: operator / base-15 geometry, homolog conservation, AFDB pLDDT and template circularity",
             fontsize=10.6, fontweight="bold", y=0.975)
fig.text(0.5, 0.018,
         "Sources: research/upf31-129 Phase-1 results (sequence_verification.json, homolog_conservation.json, AFDB v6 mmCIF) → results/phase1_headline.json; "
         "AF3 template hits from results/af3_10model_table.json. NCBI CP014846.1; UniProt A0A142JWL6 / AMR82478.1.",
         ha="center", fontsize=6.5, color="#555555")
out = os.path.join(FIG, "fig2_phase1_sequence_geometry")
fig.savefig(out + ".png", dpi=300)
fig.savefig(out + ".pdf")
print("wrote", out + ".png / .pdf")
