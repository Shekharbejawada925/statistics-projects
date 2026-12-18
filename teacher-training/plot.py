"""Build the portfolio figure from the published report tables."""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent
pop = pd.read_csv(ROOT / "results/populations.csv")
samples = pd.read_csv(ROOT / "results/sampling.csv")
ink, blue, teal = "#152E49", "#315DB4", "#007567"
plt.rcParams.update({"text.color": ink, "xtick.color": ink, "ytick.color": ink,
                     "font.size": 11, "axes.edgecolor": "#D4DFEA"})
fig, (left, right) = plt.subplots(1, 2, figsize=(11, 3.8))
fig.subplots_adjust(left=.11, right=.96, bottom=.25, top=.73, wspace=.35)
for ax, title, subtitle in [
    (left, "Which schools are included?", "Pearson correlation between teacher counts"),
    (right, "How precise is the estimate?", "Standard deviation of sample correlations"),
]:
    ax.text(0, 1.28, title, transform=ax.transAxes, weight="bold", fontsize=14)
    ax.text(0, 1.11, subtitle, transform=ax.transAxes, fontsize=10)
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.tick_params(length=0, pad=7)
    ax.set_axisbelow(True)
left.barh([1, 0], pop.pearson_r, color=[blue, teal], height=.55)
left.set(yticks=[1, 0], yticklabels=pop.population, xlim=(0, 1), ylim=(-.6, 1.6))
left.grid(axis="x", color="#E4EAF0")
for y, r in zip([1, 0], pop.pearson_r):
    left.text(r-.035, y, f"{r:.4f}", ha="right", va="center", color="white", weight="bold")
right.set_xscale("log")
right.plot(samples.n, samples.sd_r, "o-", color=teal, lw=2.5, ms=7)
right.set(xticks=samples.n, xticklabels=samples.n, ylim=(0, .47), xlim=(4, 1400))
right.minorticks_off()
right.grid(axis="y", color="#E4EAF0")
for i in (0, 5):
    row = samples.iloc[i]
    right.text(row.n, row.sd_r+.035, f"{row.sd_r:.4f}", ha="center", weight="bold")
fig.text(.11, .07, "Maharashtra  •  UDISE 2025–26", fontsize=10)
fig.text(.61, .07, "Schools per sample (log scale)  •  100,000 draws per size", fontsize=9)
fig.savefig(ROOT / "findings.png", dpi=160)
