"""Golden Recipe: Single-column IEEE/ICML multi-seed learning curve with 95% CI ribbons."""
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np

STYLE = Path(__file__).resolve().parents[1] / "assets" / "ieee-neurips.mplstyle"
plt.style.use(STYLE)

# Synthetic 5-seed training curves
steps = np.linspace(0, 100, 26)
curves = {
    "Ours (Hierarchical)": (92 - 42 * np.exp(-steps / 22), 1.8 + 0.8 * np.exp(-steps / 35)),
    "Baseline A":          (84 - 38 * np.exp(-steps / 28), 2.5 + 0.9 * np.exp(-steps / 40)),
    "Baseline B":          (78 - 35 * np.exp(-steps / 32), 2.9 + 1.0 * np.exp(-steps / 45)),
}

# DESIGN TOKEN: Exact IEEE single-column width (3.5 in), compact 1.45:1 aspect
fig, ax = plt.subplots(figsize=(3.50, 2.40))

specs = {
    "Ours (Hierarchical)": dict(color="#C0392B", ls="-",  lw=1.75, marker="o", ms=3.8, markevery=5, zorder=5),
    "Baseline A":          dict(color="#004488", ls="--", lw=1.25, marker="s", ms=3.5, markevery=5, zorder=4),
    "Baseline B":          dict(color="#52525B", ls=":",  lw=1.20, marker="^", ms=3.8, markevery=5, zorder=3),
}

for name, (mean, ci95) in curves.items():
    st = specs[name]
    ax.fill_between(steps, mean - ci95, mean + ci95, color=st["color"], alpha=0.14, lw=0, zorder=st["zorder"] - 2)
    ax.plot(steps, mean, label=name, **st)

# Reference ceiling line (clearly subordinate)
ax.axhline(94.0, color="#71717A", ls="-.", lw=0.75, zorder=1)
ax.text(2.5, 95.0, "Oracle upper bound (94.0%)", fontsize=7.0, color="#52525B")

ax.set_xlabel(r"Environment Steps ($\times 10^3$)")
ax.set_ylabel("Success Rate (%)")
ax.set_xlim(0, 100)
ax.set_ylim(42, 100)
ax.legend(loc="lower right", title=r"Mean $\pm$ 95% CI (5 seeds)")

fig.savefig("fig_learning_curve.pdf")
