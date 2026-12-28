#!/usr/bin/env python3
# 업데이트: 2026-12-28 11:20 KST
"""05_make_fig4_base15.py — Figure 4: base-15 geometry and DPPY across 15 models.

Panels:
  A  DPPY(92-95) → near base-15 nucleotide / near base-15 base / far base-15 nucleotide (log Å)
  B  D92 → near base-15 base (catalytic Asp to the target cytosine base; log Å)
  C  closest protein atom to the base-15 base and to the base-15 nucleotide (phosphate)
  D  orientation split (forward vs 180°-flipped) and its effect on DPPY→base-15 distance

Reads results/af3_10model_table.json, writes figures/fig4_base15_geometry.{png,pdf}.
"""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
RES = os.path.join(PKG, "results")
FIG = os.path.join(PKG, "figures")
os.makedirs(FIG, exist_ok=True)

T = json.load(open(os.path.join(RES, "af3_10model_table.json")))
rows = T["rows"]
JOBCOL = {"op": "#1B7837", "opnt": "#1F6F8B", "sc": "#7B4FA0"}
LBL = {"op": "op", "opnt": "opn", "sc": "sc"}
models = [(r["job"], r["model"]) for r in rows]
idx = {k: i for i, k in enumerate(models)}


def near_all_dist(r):
    if r["orientation"] == "forward":
        return r["closest_to_B35_all"]["dist"]
    if r["orientation"] == "flipped":
        return r["closest_to_C35_all"]["dist"]
    return min(r["closest_to_B35_all"]["dist"], r["closest_to_C35_all"]["dist"])


fig = plt.figure(figsize=(13.2, 9.0))
gs = fig.add_gridspec(2, 2, hspace=0.42, wspace=0.22, left=0.07, right=0.985, top=0.925, bottom=0.085)

# ---------------- A ----------------
ax = fig.add_subplot(gs[0, 0])
xs = np.arange(15)
ax.scatter(xs, [r["d_DPPY_near_base15"] for r in rows], s=36, color=[JOBCOL[j] for j, _ in models],
           edgecolors="white", linewidths=0.6, zorder=4, label="DPPY → near base-15 nucleotide (all atoms)")
ax.scatter(xs, [r["d_DPPY_near_base15_base"] for r in rows], s=34, marker="s", facecolors="white",
           edgecolors=[JOBCOL[j] for j, _ in models], linewidths=1.0, zorder=4,
           label="DPPY → near base-15 base only")
ax.scatter(xs, [r["d_DPPY_far_base15"] for r in rows], s=26, marker="x", color="#8A97A8", zorder=3,
           label="DPPY → far base-15 nucleotide")
ax.axhline(4.0, color="#B05A3C", ls="--", lw=0.9)
ax.text(0.01, 0.155, "~3–4 Å: direct methyl transfer scale (schematic)", ha="left", fontsize=5.8, color="#B05A3C",
        transform=ax.transAxes, bbox=dict(facecolor="white", edgecolor="none", alpha=0.85, pad=0.6))
ax.set_yscale("log")
ax.set_ylim(2.5, 400)
ax.set_yticks([3, 5, 10, 20, 50, 100, 200])
ax.set_yticklabels(["3", "5", "10", "20", "50", "100", "200"])
ax.set_xticks(xs)
ax.set_xticklabels([f"{LBL[j]}{m}" for j, m in models], fontsize=6.0)
for j in (5, 10):
    ax.axvline(j - 0.5, color="#CBD3DD", lw=1.0)
ax.set_ylabel("distance (Å, log scale)", fontsize=7.8)
ax.set_title("A  DPPY(92–95) to the base-15 nucleotide (near / far) and its base", loc="left",
             fontweight="bold", fontsize=8.8)
ax.grid(axis="y", alpha=0.16)
ax.legend(fontsize=5.8, frameon=True, facecolor="white", framealpha=0.85, edgecolor="#DDDDDD",
          loc="lower left", ncol=1)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
# ---------------- B ----------------
ax = fig.add_subplot(gs[0, 1])
ax.bar(xs, [r["d_D92_near_base15_base"] for r in rows], color=[JOBCOL[j] for j, _ in models], width=0.7)
for i, r in enumerate(rows):
    ax.text(i, r["d_D92_near_base15_base"] * 1.08, f"{r['d_D92_near_base15_base']:.1f}", ha="center",
            va="bottom", fontsize=5.4, color="#333333")
ax.axhline(4.0, color="#B05A3C", ls="--", lw=0.9)
ax.text(0.01, 0.155, "~3–4 Å direct methyl transfer scale (schematic)", ha="left", fontsize=5.8, color="#B05A3C",
        transform=ax.transAxes, bbox=dict(facecolor="white", edgecolor="none", alpha=0.85, pad=0.6))
ax.set_yscale("log")
ax.set_ylim(2.5, 500)
ax.set_yticks([3, 5, 10, 20, 50, 100, 200])
ax.set_yticklabels(["3", "5", "10", "20", "50", "100", "200"])
ax.set_xticks(xs)
ax.set_xticklabels([f"{LBL[j]}{m}" for j, m in models], fontsize=6.0)
for j in (5, 10):
    ax.axvline(j - 0.5, color="#CBD3DD", lw=1.0)
ax.set_ylabel("D92–base-15 base distance (Å, log)", fontsize=7.8)
ax.set_title("B  Catalytic Asp92 → base-15 cytosine base (≥17.9 Å, operator models)", loc="left",
             fontweight="bold", fontsize=8.4)
ax.grid(axis="y", alpha=0.16)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)

# ---------------- C ----------------
ax = fig.add_subplot(gs[1, 0])
ax.scatter(xs, [r["closest_to_near_base15_base"]["dist"] for r in rows], s=36, marker="o",
           facecolors="white", edgecolors=[JOBCOL[j] for j, _ in models], linewidths=1.1, zorder=4,
           label="nearest protein atom → base-15 base")
ax.scatter(xs, [near_all_dist(r) for r in rows], s=32, marker="o", color=[JOBCOL[j] for j, _ in models],
           zorder=3, label="nearest protein atom → base-15 nucleotide (incl. phosphate)")
for i, r in enumerate(rows[:10]):
    c = r["closest_to_near_base15_base"]
    ax.text(i, c["dist"] * 1.12, f"{c['prot_res']}{c['prot_aa']} {c['prot_atom']}", ha="center",
            va="bottom", fontsize=5.0, color="#333333", rotation=45)
ax.set_yscale("log")
ax.set_ylim(0.5, 400)
ax.set_yticks([1, 2, 5, 10, 20, 50, 100, 200])
ax.set_yticklabels(["1", "2", "5", "10", "20", "50", "100", "200"])
ax.set_xticks(xs)
ax.set_xticklabels([f"{LBL[j]}{m}" for j, m in models], fontsize=6.0)
for j in (5, 10):
    ax.axvline(j - 0.5, color="#CBD3DD", lw=1.0)
ax.set_ylabel("distance (Å, log scale)", fontsize=7.8)
ax.set_title("C  Closest protein atom to base-15: R157 O on the base, R157 on the phosphate",
             loc="left", fontweight="bold", fontsize=8.4)
ax.legend(fontsize=5.8, frameon=False, loc="upper left")
ax.grid(axis="y", alpha=0.16)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)

# ---------------- D ----------------
ax = fig.add_subplot(gs[1, 1])
d = {"op": {"forward": 0, "flipped": 0}, "opnt": {"forward": 0, "flipped": 0}}
for r in rows:
    if r["job"] in d and r["orientation"] in d[r["job"]]:
        d[r["job"]][r["orientation"]] += 1
y = np.arange(2)
fwd = [d["op"]["forward"], d["opnt"]["forward"]]
flp = [d["op"]["flipped"], d["opnt"]["flipped"]]
ax.barh(y, fwd, color="#1B7837", height=0.5, label="forward: DPPY faces plus-strand base-15 C (B35)")
ax.barh(y, flp, left=fwd, color="#B05A3C", height=0.5, label="flipped 180°: DPPY faces minus-strand base-15 C (C35)")
for i, (f, fl) in enumerate(zip(fwd, flp)):
    if f:
        ax.text(f / 2, i, f"forward {f}/5", ha="center", va="center", fontsize=6.6, color="white")
    if fl:
        ax.text(f + fl / 2, i, f"flipped {fl}/5", ha="center", va="center", fontsize=6.6, color="white")
ax.set_yticks(y)
ax.set_yticklabels(["op  129001\n(template on)", "opnt  129004\n(template-free)"], fontsize=7.0)
ax.set_xlim(0, 5)
ax.set_ylim(-0.95, 1.95)
ax.set_xlabel("number of models", fontsize=7.8)
ax.set_title("D  Orientation ambiguity: 6 forward / 4 flipped across the 10 operator models",
             loc="left", fontweight="bold", fontsize=8.6)
ax.legend(fontsize=5.8, frameon=False, loc="lower center", bbox_to_anchor=(0.5, -0.02), ncol=2)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.text(2.5, 1.62,
        "near base-15 nucleotide: forward 11.34–14.60 Å · flipped 10.55–14.19 Å\nfar side: 84.76–91.41 Å · F185 always contacts operator position 12–13",
        ha="center", va="center", fontsize=5.9, color="#333333")

fig.suptitle("AF3 #129 — base-15 geometry: DPPY is on the base-15 side of the operator in all 10 operator models, but >16 Å from the base",
             fontsize=10.2, fontweight="bold", y=0.978)
fig.text(0.5, 0.018,
         "Chains: A = Upf31 (224 aa) · B = 40 nt plus-strand DNA · C = 40 nt complementary DNA. DPPY = residues 92–95; D92 = catalytic Asp. "
         "Operator models = op (129001) + opnt (129004); sc = scrambled (129002). Source: results/af3_10model_table.json.",
         ha="center", fontsize=6.4, color="#555555")
out = os.path.join(FIG, "fig4_base15_geometry")
fig.savefig(out + ".png", dpi=300)
fig.savefig(out + ".pdf")
print("wrote", out + ".png / .pdf")
