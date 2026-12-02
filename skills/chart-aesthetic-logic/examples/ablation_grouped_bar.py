"""Golden Recipe: Single-column IEEE/NeurIPS grouped comparison & ablation bar chart."""
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np

STYLE = Path(__file__).resolve().parents[1] / "assets" / "ieee-neurips.mplstyle"
plt.style.use(STYLE)

benchmarks = ["Task 1", "Task 2", "Task 3"]
methods = [
    ("Random",      [41.2, 35.8, 44.0], [2.1, 2.4, 1.9], "#CBD5E1", None),
    ("Baseline A",  [68.5, 62.1, 70.4], [1.8, 2.0, 1.6], "#93C5FD", "///"),
    ("Baseline B",  [74.3, 69.8, 76.2], [1.5, 1.7, 1.4], "#3B82F6", "..."),
    ("Ours",        [86.7, 81.4, 88.9], [1.1, 1.3, 1.0], "#C0392B", None),
]

fig, ax = plt.subplots(figsize=(3.50, 2.35))
x = np.arange(len(benchmarks))
width = 0.19

# Bar charts override 4-sided box slightly: drop top/right spines & x-grid for clean headroom
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.tick_params(axis="x", top=False, length=0)
ax.tick_params(axis="y", right=False)
ax.xaxis.grid(False)

for idx, (label, vals, errs, color, hatch) in enumerate(methods):
    offset = (idx - (len(methods) - 1) / 2) * width
    is_ours = label == "Ours"
    bars = ax.bar(
        x + offset, vals, width,
        yerr=errs,
        label=label,
        color=color,
        edgecolor="#1F2937",
        linewidth=0.65 if is_ours else 0.5,
        hatch=hatch,
        error_kw=dict(ecolor="#1F2937", elinewidth=0.75, capsize=1.8, capthick=0.75),
        zorder=3,
    )
    # Annotate ONLY Ours (focal readout without cluttering every bar)
    if is_ours:
        for b, e in zip(bars, errs):
            ax.text(
                b.get_x() + b.get_width() / 2, b.get_height() + e + 1.8,
                f"{b.get_height():.1f}",
                ha="center", va="bottom", fontsize=7.2, fontweight="bold", color="#991B1B",
            )

ax.set_xticks(x, benchmarks)
ax.set_ylabel(r"F1 Score (\%, Mean $\pm$ SD)")
ax.set_ylim(0, 104)  # Zero baseline preserved + headroom for top legend
ax.legend(loc="upper center", bbox_to_anchor=(0.5, 1.15), ncol=4, frameon=False, handlelength=1.2)

fig.savefig("fig_ablation_bar.pdf")
