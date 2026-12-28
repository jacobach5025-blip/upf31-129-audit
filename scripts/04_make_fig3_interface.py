#!/usr/bin/env python3
# 업데이트: 2026-12-28 11:20 KST
"""04_make_fig3_interface.py — Figure 3: AF3 DNA interface (15 models).

Panels:
  A  protein-residue contact footprint heatmap (residue x 15 models; min atom distance, <=4 A)
  B  base-level contact map: DNA position (1-40) x 15 models (base atoms <4 A; B strand ●, C strand ▲)
  C  F185 / R186 distance to operator base-pair shell k (1 = centre ... 9 = terminal pair), 10 operator models
  D  protein-DNA contacts <4 A per model (bars) with sub-2 A atom-pair counts

Reads results/af3_10model_table.json, writes figures/fig3_dna_interface_contacts.{png,pdf}.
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

T = json.load(open(os.path.join(RES, "af3_10model_table.json")))
rows = T["rows"]
extras = T["extras"]
JOBCOL = {"op": "#1B7837", "opnt": "#1F6F8B", "sc": "#7B4FA0"}
JOBS = ["op", "opnt", "sc"]
models = [(r["job"], r["model"]) for r in rows]

def mlab(j, m):
    return ("op" if j == "op" else ("opn" if j == "opnt" else "sc")) + str(m)
row_by = {(r["job"], r["model"]): r for r in rows}
ex_by = {f"{r['job']}_m{r['model']}": extras[f"{r['job']}_m{r['model']}"] for r in rows}

contact_union = sorted(set(
    int(res) for job in JOBS for k, v in ex_by.items() if k.startswith(job)
    for res in v["contact_res"]))

fig = plt.figure(figsize=(13.2, 9.6))
gs = fig.add_gridspec(2, 2, height_ratios=[1.05, 1.0], hspace=0.32, wspace=0.22,
                      left=0.075, right=0.985, top=0.93, bottom=0.07)

# ---------------- A: residue contact footprint ----------------
ax = fig.add_subplot(gs[0, 0])
M = np.full((len(contact_union), 15), np.nan)
for j, (job, m) in enumerate(models):
    e = ex_by[f"{job}_m{m}"]
    for i, res in enumerate(contact_union):
        v = e["res_min_dist"].get(str(res), 99.0)
        if v <= 4.0:
            M[i, j] = v
cmap = matplotlib.colormaps["viridis_r"].copy()
cmap.set_bad("white")
ax.imshow(np.ma.masked_invalid(M), aspect="auto", cmap=cmap, vmin=2.0, vmax=4.0,
          interpolation="nearest")
for j in range(1, 15):
    ax.axvline(j - 0.5, color="#FFFFFF", lw=0.8)
for j in (5, 10):
    ax.axvline(j - 0.5, color="#1B2A41", lw=1.6)
ax.set_xticks(range(15))
ax.set_xticklabels([mlab(j, m) for j, m in models], fontsize=5.8, rotation=90)
ax.set_yticks(range(len(contact_union)))
ax.set_yticklabels([str(r) for r in contact_union], fontsize=5.9)
ax.set_ylabel("Upf31 residue", fontsize=7.8)
ax.set_title("A  Contact footprint residues (min atom distance ≤4 Å): op · opn · sc",
             loc="left", fontweight="bold", fontsize=8.4)
cb = fig.colorbar(ax.images[0], ax=ax, fraction=0.035, pad=0.02)
cb.set_label("min distance (Å)", fontsize=6.2)
cb.ax.tick_params(labelsize=5.6)
ax.text(0.5, -0.145, "residues 10–14 · 155–160 · 185–198 (C-terminal helix 184–199) — the same three segments in operator models",
        transform=ax.transAxes, ha="center", fontsize=6.0, color="#333333")

# ---------------- B: base-level contact map ----------------
ax = fig.add_subplot(gs[0, 1])
ax.add_patch(Rectangle((11.5, -0.5), 18, 15, facecolor="#F4E3B8", alpha=0.55, zorder=0))
ax.axvline(35, color="#B05A3C", lw=1.2, ls="--", zorder=1)
for i, (job, m) in enumerate(models):
    e = ex_by[f"{job}_m{m}"]
    xb = [int(p) for p, v in e["base_min_dist_B"].items() if v < 4.0]
    xc = [int(p) for p, v in e["base_min_dist_C"].items() if v < 4.0]
    if xb:
        ax.scatter(xb, [i] * len(xb), s=22, marker="o", color=JOBCOL[job], zorder=3)
    if xc:
        ax.scatter(xc, [i] * len(xc), s=24, marker="^", facecolors="white", edgecolors=JOBCOL[job],
                   linewidths=1.0, zorder=4)
ax.set_yticks(range(15))
ax.set_yticklabels([mlab(j, m) for j, m in models], fontsize=6.0)
ax.set_xlim(0.5, 40.5)
ax.set_ylim(14.5, -0.5)
ax.set_xticks([1, 5, 10, 12, 15, 20, 25, 29, 35, 40])
ax.set_xlabel("DNA position in the 40-nt window (5′→3′ = B; C numbering is its own 5′→3′)", fontsize=7.2)
ax.set_title("B  Base contacts (<4 Å): operator 12–29 (gold); base-15 site 35 (orange) not contacted",
             loc="left", fontweight="bold", fontsize=8.0)
ax.text(0.99, 0.03, "● B strand   ▲ C strand (open)", transform=ax.transAxes, ha="right", va="bottom",
        fontsize=6.2, color="#333333")
for s in ("top", "right"):
    ax.spines[s].set_visible(False)

# ---------------- C: F185/R186 base-pair shell distances ----------------
ax = fig.add_subplot(gs[1, 0])
ks = np.arange(1, 10)
for resn, mk, col, lab in [(185, "o", "#1B7837", "F185"), (186, "^", "#B05A3C", "R186")]:
    for ki, k in enumerate(ks):
        vals = []
        for job in ("op", "opnt"):
            for m in range(5):
                sh = row_by[(job, m)][f"{'F185' if resn == 185 else 'R186'}_basepair_shell"]
                vals.append(min(sh[f"B_basepair_k{k}"], sh[f"C_basepair_k{k}"]))
        x = k + np.random.default_rng(40 + ki).uniform(-0.18, 0.18, len(vals))
        ax.scatter(x, vals, s=14 if resn == 185 else 18, marker=mk,
                   color=col if resn == 185 else "white",
                   edgecolors=col if resn == 186 else "white",
                   linewidths=0.9 if resn == 186 else 0, alpha=0.85, zorder=3)
        if resn == 185:
            ax.plot([k - 0.25, k + 0.25], [np.mean(vals)] * 2, color=col, lw=1.4)
        else:
            ax.plot([k - 0.25, k + 0.25], [np.mean(vals)] * 2, color=col, lw=1.1, ls="--")
ax.axvspan(8.5, 9.5, color="#C8A45C", alpha=0.18)
ax.axvspan(6.5, 7.5, color="#B05A3C", alpha=0.12)
ax.set_xticks(ks)
ax.set_xlabel("operator base-pair shell k  (1 = centre pair … 9 = terminal A–T pair)", fontsize=7.8)
ax.set_ylabel("min distance (Å)", fontsize=7.8)
ax.set_title("C  F185 (●) and R186 (○) to operator base-pair shell k — 10 operator models (op + opnt)",
             loc="left", fontweight="bold", fontsize=8.4)
ax.set_ylim(0, 12)
ax.grid(axis="y", alpha=0.16)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.text(9.0, 11.0, "base 9", ha="center", fontsize=6.2, color="#8A6A2C")
ax.text(7.0, 11.0, "base 7", ha="center", fontsize=6.2, color="#B05A3C")

# ---------------- D: contact counts ----------------
ax = fig.add_subplot(gs[1, 1])
xs = np.arange(15)
vals = [row_by[m]["contacts_lt4_total"] for m in models]
cols = [JOBCOL[j] for j, _ in models]
ax.bar(xs, vals, color=cols, width=0.72)
for i, m in enumerate(models):
    sub2 = row_by[m]["contacts_lt2"]
    ax.text(i, vals[i] + 3, f"<2 Å: {sub2}", ha="center", va="bottom", fontsize=5.4, color="#333333")
ax.set_xticks(xs)
ax.set_xticklabels([mlab(j, m) for j, m in models], fontsize=6.0)
ax.set_ylim(0, 215)
ax.set_ylabel("protein–DNA atom pairs <4 Å", fontsize=7.8)
ax.set_title("D  Contacts <4 Å per model (bars) and sub-2 Å atom pairs (labels)", loc="left",
             fontweight="bold", fontsize=8.4)
ax.axhline(0, color="#333333", lw=0.6)
ax.grid(axis="y", alpha=0.16)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.text(6.1, 58, "op: template on 129001\nopn: template-free 129004\nsc: scrambled 129002",
        fontsize=5.7, color="#333333", va="bottom", ha="left")

fig.suptitle("AF3 #129 — DNA interface of Upf31 across 15 models: same three protein segments, operator ends contacted, base-15 base never contacted",
             fontsize=10.2, fontweight="bold", y=0.978)
fig.text(0.5, 0.018,
         "Chains: A = Upf31 (224 aa) · B = 40 nt plus-strand DNA · C = 40 nt complementary DNA. Contacts = heavy-atom distances "
         "(mmCIF coordinates, recomputed). Distances in Å. Source: results/af3_10model_table.json (extras.res_min_dist / base_min_dist).",
         ha="center", fontsize=6.4, color="#555555")
out = os.path.join(FIG, "fig3_dna_interface_contacts")
fig.savefig(out + ".png", dpi=300)
fig.savefig(out + ".pdf")
print("wrote", out + ".png / .pdf")
