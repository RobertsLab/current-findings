import sys, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
out = sys.argv[1]
B, O, A, G = "#257de0", "#f47230", "#00b894", "#9c9c9c"
INK, SEC, GRID, AX = "#191919", "#666666", "#e7e7e7", "#c2c2c2"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "text.color": INK,
    "axes.edgecolor": AX, "axes.labelcolor": SEC, "xtick.color": SEC, "ytick.color": INK,
    "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False,
    "axes.grid": True, "axes.grid.axis": "x", "grid.color": GRID, "grid.linewidth": 0.8,
    "axes.axisbelow": True, "ytick.left": False, "xtick.bottom": False,
    "legend.frameon": False, "savefig.dpi": 200, "savefig.bbox": "tight", "savefig.facecolor": "white"})

# 1. methylation vs expression, lead and check
st = ["Venkataraman 2024\n(WGBS, gonad)", "Downey-Wall 2020\n(MBD-BS, mantle)", "Johnson 2020 Dermo\n(epiGBS, gill)", "URI 2022\n(MBD-BS, gut)"]
lvl = [(0.63, 0.62), (0.43, 0.42), (0.38, 0.42), (0.47, 0.49)]
noi = [(-0.30, -0.35), (-0.36, -0.40), (-0.25, -0.27), (-0.21, -0.26)]
fig, axs = plt.subplots(1, 2, figsize=(9, 3.4), sharey=True)
for ax, d, t, xl in [(axs[0], lvl, "Expression level", "Spearman ρ, gene-body methylation vs expression"),
                     (axs[1], noi, "Expression noise", "Partial ρ at equal expression")]:
    for i, (l, c) in enumerate(d):
        y = len(d) - 1 - i
        ax.plot([l, c], [y, y], color=AX, lw=1.5, zorder=1)
        ax.scatter(l, y, s=70, color=B, zorder=3, edgecolor="white", linewidth=1.5, label="Lead: C_virginica-3.0" if i == 0 else None)
        ax.scatter(c, y, s=70, color=O, zorder=2, marker="D", edgecolor="white", linewidth=1.5, label="Check: 2025 assembly" if i == 0 else None)
    ax.axvline(0, color=AX, lw=1)
    ax.set_title(t, loc="left", fontsize=11, fontweight="bold"); ax.set_xlabel(xl)
    ax.set_yticks(range(len(st))); ax.set_yticklabels(st[::-1]); ax.set_ylim(-0.6, len(st) - 0.4)
axs[0].set_xlim(0, 0.75); axs[1].set_xlim(-0.5, 0.05)
axs[0].legend(loc="lower center", bbox_to_anchor=(1.0, -0.42), ncol=2)
fig.savefig(f"{out}/fig-methylation-expression.png"); plt.close(fig)

# 2. chemistry vs WGBS
cs = ["Johnson 2020 Dermo, gill", "Johnson & Kelly 2020 salinity, gill", "Downey-Wall 2020, mantle", "Roberts 2018, gill", "Venkataraman 2020, gonad", "URI 2022, gut"]
chem = ["epiGBS", "epiGBS", "MBD-BS", "MBD-BS", "MBD-BS", "MBD-BS"]
rho = [0.81, 0.84, 0.94, 0.90, 0.94, 0.91]; diff = [0.0, -0.2, 18.1, 9.4, 21.4, 15.6]; meas = [39, 7, 89, 85, 80, 49]
col = [A if c == "epiGBS" else B for c in chem]
fig, axs = plt.subplots(1, 3, figsize=(10.5, 3.2), sharey=True)
ys = list(range(len(cs)))[::-1]
for ax, v, t, fmt in [(axs[0], rho, "Rank agreement (ρ)", "{:.2f}"),
                      (axs[1], diff, "Median difference (points)", "{:+.1f}"),
                      (axs[2], meas, "Genes measured (%)", "{:d}")]:
    ax.barh(ys, v, height=0.55, color=col)
    for y, x in zip(ys, v):
        ax.text(max(x, 0), y, " " + fmt.format(x).replace("-", "−"), va="center", ha="left", fontsize=9, color=INK)
    ax.set_title(t, loc="left", fontsize=10, fontweight="bold"); ax.axvline(0, color=AX, lw=1)
axs[0].set_xlim(0, 1.12); axs[1].set_xlim(-2, 26); axs[2].set_xlim(0, 105)
axs[0].set_yticks(ys); axs[0].set_yticklabels(cs)
from matplotlib.patches import Patch
fig.legend(handles=[Patch(color=A, label="epiGBS"), Patch(color=B, label="MBD-BS")], loc="lower center", ncol=2, bbox_to_anchor=(0.55, -0.1))
fig.savefig(f"{out}/fig-chemistry-vs-wgbs.png"); plt.close(fig)

# 3. replication by kind of claim
kinds = [("Overall methylation level", 2, 0, 0, 0), ("Gene bodies against promoters", 4, 0, 0, 0),
         ("Share of genes or CpGs methylated", 0, 0, 0, 1), ("Overall difference between groups", 2, 2, 0, 0),
         ("Samples separate, or not, by group", 2, 0, 1, 0), ("How many loci respond", 0, 15, 1, 0),
         ("Direction of the responses", 2, 2, 1, 0), ("Named responsive genes", 0, 1, 11, 0)]
fig, ax = plt.subplots(figsize=(8, 3.6))
ys = list(range(len(kinds)))[::-1]
names = ["Replicated", "Partly", "Not replicated", "Inconclusive"]; cols = [B, A, O, G]
left = [0] * len(kinds)
for j in range(4):
    v = [k[j + 1] for k in kinds]
    ax.barh(ys, v, left=left, height=0.6, color=cols[j], edgecolor="white", linewidth=2, label=names[j])
    for y, x, l in zip(ys, v, left):
        if x: ax.text(l + x / 2, y, str(x), ha="center", va="center", fontsize=9, color="white" if j != 3 else INK)
    left = [a + b for a, b in zip(left, v)]
ax.set_yticks(ys); ax.set_yticklabels([k[0] for k in kinds]); ax.set_xlabel("Testable claims (47 of 115)")
ax.legend(loc="lower center", bbox_to_anchor=(0.35, -0.38), ncol=4)
fig.savefig(f"{out}/fig-replication-by-claim.png"); plt.close(fig)

# 4. single significant genes across assemblies
tests = [("WGBS 2024: methylation, sex", 84, 98), ("WGBS 2024: methylation, pCO2, females", 20, 93),
         ("WGBS 2024: methylation, pCO2, males", 16, 86), ("Downey-Wall: methylation, pCO2", 42, 98),
         ("Venkataraman 2020: methylation, pCO2", 28, 92.5), ("URI 2022: methylation, nutrients (confounded)", 36, 97),
         ("WGBS 2024: expression, pCO2, females", 75, 100), ("Downey-Wall: expression, pCO2", 77, 97),
         ("Dermo: expression, infection D", 39, 93), ("URI 2022: expression, nutrients (confounded)", 42, 95)]
fig, ax = plt.subplots(figsize=(8, 4))
ys = list(range(len(tests)))[::-1]
for i, (y, (n, h, d)) in enumerate(zip(ys, tests)):
    ax.plot([h, d], [y, y], color=AX, lw=1.5, zorder=1)
    ax.scatter(h, y, s=70, color=B, zorder=3, edgecolor="white", linewidth=1.5, label="Significant again, same direction" if i == 0 else None)
    ax.scatter(d, y, s=70, color=O, marker="D", zorder=2, edgecolor="white", linewidth=1.5, label="Same direction" if i == 0 else None)
ax.set_yticks(ys); ax.set_yticklabels([t[0] for t in tests]); ax.set_xlim(0, 104)
ax.set_xlabel("Comparable genes significant on the lead assembly (%)")
ax.legend(loc="lower center", bbox_to_anchor=(0.3, -0.32), ncol=2)
fig.savefig(f"{out}/fig-single-genes-across-assemblies.png"); plt.close(fig)
