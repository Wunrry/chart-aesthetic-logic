"""Golden Recipe: Double-column (7.16 in) 1x2 engineering multipanel with shared top legend."""
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.ticker import NullLocator
import numpy as np

STYLE = Path(__file__).resolve().parents[1] / "assets" / "ieee-neurips.mplstyle"
plt.style.use(STYLE)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.16, 2.55))

# --- Panel (a): Accuracy vs. Latency Pareto Trade-off ---
methods_a = [
    ("Ours",       [8.2, 14.5, 24.0], [84.1, 88.6, 91.2], "#C0392B", "-",  "o", 1.75, 5),
    ("Baseline A", [11.0, 20.5, 36.0],[79.4, 84.2, 87.0], "#004488", "--", "s", 1.25, 4),
    ("Baseline B", [15.5, 29.0, 48.0],[77.8, 82.0, 85.1], "#1B7837", "-.", "^", 1.25, 3),
]
for name, lat, acc, col, ls, mk, lw, zo in methods_a:
    ax1.plot(lat, acc, label=name, color=col, ls=ls, marker=mk, lw=lw, ms=4.6, zorder=zo)

ax1.annotate(
    "Better", xy=(11.5, 90.8), xytext=(22.0, 87.2),
    arrowprops=dict(arrowstyle="->", color="#52525B", lw=0.8),
    fontsize=7.5, color="#52525B", style="italic",
)
ax1.set_title("(a) Accuracy–Latency Pareto Frontier", loc="left")
ax1.set_xlabel("Inference Latency (ms)")
ax1.set_ylabel("Top-1 Accuracy (%)")
ax1.set_xlim(5, 52)
ax1.set_ylim(76, 93.5)

# --- Panel (b): Log-Log Scaling Behavior ---
agents = np.array([4, 8, 16, 32, 64, 128])
t_ours = 0.045 * (agents ** 1.12)
t_a    = 0.055 * (agents ** 1.48)
t_b    = 0.040 * (agents ** 1.75)

for (name, _, _, col, ls, mk, lw, zo), y in zip(methods_a, [t_ours, t_a, t_b]):
    ax2.plot(agents, y, color=col, ls=ls, marker=mk, lw=lw, ms=4.4, zorder=zo)

ax2.set_xscale("log", base=2)
ax2.set_yscale("log")
ax2.set_xticks(agents, [str(a) for a in agents])
ax2.xaxis.set_minor_locator(NullLocator())
ax2.yaxis.set_minor_locator(NullLocator())
ax2.set_title(r"(b) Planning Time Scaling ($\log$-$\log$)", loc="left")
ax2.set_xlabel(r"Number of Agents ($N$)")
ax2.set_ylabel("Planning Time (s)")

# --- Shared Figure-Level Top Legend (Deduplicated) ---
handles, labels = ax1.get_legend_handles_labels()
fig.legend(
    handles, labels,
    loc="outside upper center",
    ncol=3,
    frameon=True,
    edgecolor="#D4D4D8",
    handlelength=2.2,
)

fig.savefig("fig_multipanel_scaling.pdf")
