#!/usr/bin/env python3
# 업데이트: 2026-12-28 11:20 KST
"""02_make_fig1_benchmark.py — Figure 1: AF3 15-model benchmark (3 complex jobs x 5 models).

  op   = operator 40 bp dsDNA, useStructureTemplate=true   (seed 129001)
  opnt = operator 40 bp dsDNA, useStructureTemplate=false  (seed 129004, template-free)
  sc   = composition-matched scrambled 40 bp dsDNA, template on (seed 129002)

Panels (one point per model; bar = mean):
  A  global ipTM and pTM
  B  chain-pair ipTM: A–B, A–C (protein–DNA strands) and B–C (DNA duplex)
  C  chain-pair PAE minimum: A->DNA and DNA->A (per-model minimum over the two strands)
  D  chain pLDDT: protein A (all-atom, C-alpha) and DNA (B+C)

Reads results/af3_10model_table.csv, writes figures/fig1_af3_10model_benchmark.{png,pdf}.
"""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
RES = os.path.join(PKG, "results")
FIG = os.path.join(PKG, "figures")
os.makedirs(FIG, exist_ok=True)

df = pd.read_csv(os.path.join(RES, "af3_10model_table.csv"))
JOBS = ["op", "opnt", "sc"]
COL = {"op": "#1B7837", "opnt": "#1F6F8B", "sc": "#7B4FA0"}
JOBLAB = {"op": "operator\ntemplate on", "opnt": "operator\ntemplate-free", "sc": "scrambled\ntemplate on"}


def jitter(n, seed):
    return np.random.default_rng(seed).uniform(-0.11, 0.11, n)


def strip(ax, groups, ylim, ylabel, title):
    """groups: list of (job, list of (column, marker, face, dx, size))."""
    for gi, (job, items) in enumerate(groups):
        for k, (col, mk, face, dx, size) in enumerate(items):
            v = df[df.job == job][col].astype(float).values
            x = gi + dx + jitter(len(v), 11 + gi * 7 + k * 3)
            if face == "open":
                ax.scatter(x, v, s=size, marker=mk, facecolors="white", edgecolors="#333333",
                           linewidths=0.9, zorder=4)
                ax.plot([gi + dx - 0.13, gi + dx + 0.13], [v.mean()] * 2, color="#333333",
                        lw=1.0, ls="--", zorder=2)
            else:
                ax.scatter(x, v, s=size, marker=mk, color=COL[job], edgecolors="white",
                           linewidths=0.7, zorder=3)
                ax.plot([gi + dx - 0.13, gi + dx + 0.13], [v.mean()] * 2, color=COL[job], lw=1.9, zorder=2)
    ax.set_xticks(range(len(groups)))
    ax.set_xticklabels([JOBLAB[j] for j, _ in groups], fontsize=6.8)
    ax.set_ylabel(ylabel, fontsize=8.0)
    ax.set_title(title, loc="left", fontweight="bold", fontsize=9.4)
    ax.set_ylim(*ylim)
    ax.grid(axis="y", alpha=0.16)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


fig, axes = plt.subplots(2, 2, figsize=(12.8, 8.1))

# ---- A: global ipTM / pTM ----
ax = axes[0, 0]
strip(ax, [(j, [("iptm", "o", "fill", 0.0, 30)]) for j in JOBS],
      (0.08, 0.86), "score", "A  Global ipTM (●) and pTM (◇, open)")
for gi, job in enumerate(JOBS):
    v = df[df.job == job]["ptm"].astype(float).values
    x = gi + jitter(len(v), 5 + gi)
    ax.scatter(x, v, s=26, marker="D", facecolors="white", edgecolors="#333333", linewidths=0.9, zorder=4)
    ax.plot([gi - 0.13, gi + 0.13], [v.mean()] * 2, color="#333333", lw=1.0, ls="--", zorder=2)
ax.text(0.5, 0.50, "● ipTM    ◇ pTM (open)   bar = mean", transform=ax.transAxes, ha="center",
        va="center", fontsize=6.6, color="#333333")

# ---- B: chain-pair ipTM ----
ax = axes[0, 1]
strip(ax, [(j, [("pair_iptm_AB", "o", "fill", -0.09, 28), ("pair_iptm_AC", "o", "fill", 0.09, 28)]) for j in JOBS],
      (-0.02, 0.52), "chain-pair ipTM", "B  Protein–DNA chain-pair ipTM")
for gi, job in enumerate(JOBS):
    v = df[df.job == job]["pair_iptm_BC"].astype(float).values
    x = gi + jitter(len(v), 21 + gi)
    ax.scatter(x, v, s=24, marker="D", facecolors="white", edgecolors="#333333", linewidths=0.9, zorder=4)
    ax.plot([gi - 0.13, gi + 0.13], [v.mean()] * 2, color="#333333", lw=1.0, ls="--", zorder=2)
ax.axhline(0.6, color="#888888", ls=":", lw=0.9)
ax.text(-0.42, 0.612, "ipTM 0.6 (guide)", fontsize=6.0, color="#666666", ha="left")
ax.text(0.5, 0.19, "● A–B · ● A–C (filled)   ◇ B–C DNA duplex (open)", transform=ax.transAxes,
        ha="center", va="center", fontsize=6.5, color="#333333")

# ---- C: chain-pair PAE min ----
ax = axes[1, 0]
strip(ax, [(j, [("pae_min_A_to_DNA", "o", "fill", 0.0, 30)]) for j in JOBS],
      (0.0, 36.0), "chain-pair PAE min (Å, lower = better)",
      "C  PAE min A->DNA (●) and DNA->A (◇, open)")
for gi, job in enumerate(JOBS):
    v = df[df.job == job]["pae_min_DNA_to_A"].astype(float).values
    x = gi + jitter(len(v), 31 + gi)
    ax.scatter(x, v, s=26, marker="D", facecolors="white", edgecolors="#333333", linewidths=0.9, zorder=4)
    ax.plot([gi - 0.13, gi + 0.13], [v.mean()] * 2, color="#333333", lw=1.0, ls="--", zorder=2)
ax.text(0.5, 0.56, "● A->DNA  (per-model min of A->B, A->C)\n◇ DNA->A  (per-model min of B->A, C->A)",
        transform=ax.transAxes, ha="center", va="center", fontsize=6.2, color="#333333")

# ---- D: pLDDT ----
ax = axes[1, 1]
strip(ax, [(j, [("plddt_A_all", "o", "fill", -0.18, 28), ("plddt_A_CA", "^", "open", 0.0, 24),
                 ("plddt_DNA", "s", "fill", 0.18, 24)]) for j in JOBS],
      (48, 98), "chain pLDDT (atom mean)", "D  Chain pLDDT: protein A (●), A Cα (△ open), DNA (■)")
ax.text(0.5, 0.45, "● A all-atom   △ A Cα (open)   ■ DNA (B+C)", transform=ax.transAxes,
        ha="center", va="center", fontsize=6.4, color="#333333")

fig.suptitle("AF3 #129 — 3 complex jobs × 5 models (seeds 129001 / 129004 / 129002): operator (template on · template-free) vs scrambled 40 bp dsDNA",
             fontsize=10.2, fontweight="bold", y=0.985)
fig.text(0.5, 0.012,
         "Chains verified from output mmCIF: A = Upf31 (224 aa) · B = 40 nt plus-strand DNA · C = 40 nt complementary DNA · "
         "one seed per job (5 models are not independent biological replicates). Source: results/af3_10model_table.csv",
         ha="center", fontsize=6.5, color="#555555")
fig.tight_layout(rect=[0, 0.03, 1, 0.96])
out = os.path.join(FIG, "fig1_af3_10model_benchmark")
fig.savefig(out + ".png", dpi=300)
fig.savefig(out + ".pdf")
print("wrote", out + ".png / .pdf")
