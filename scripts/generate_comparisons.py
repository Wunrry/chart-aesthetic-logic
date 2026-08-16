#!/usr/bin/env python3
"""Generate deterministic before/after images for the project README."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import TwoSlopeNorm
from matplotlib.ticker import NullFormatter


OUTPUT_DIR = Path(__file__).resolve().parents[1] / "assets" / "comparisons"
RESEARCH_OUTPUT_DIR = Path(__file__).resolve().parents[1] / "assets" / "research-comparisons"
INK = "#20262E"
MUTED = "#66717E"
GRID = "#D9DEE3"
CONTEXT = "#9AA5B1"
ACCENT = "#D45B45"
BLUE = "#2878B5"


def comparison_canvas(
    footer: str = "Same data | Same semantics | Clearer visual hierarchy",
) -> tuple[plt.Figure, np.ndarray]:
    fig, axes = plt.subplots(1, 2, figsize=(14, 6.8), dpi=160)
    fig.patch.set_facecolor("white")
    fig.subplots_adjust(left=0.075, right=0.965, bottom=0.21, top=0.75, wspace=0.30)
    fig.text(0.25, 0.94, "BEFORE", ha="center", color=MUTED, fontsize=11, weight="bold")
    fig.text(
        0.25,
        0.89,
        "Basic Matplotlib",
        ha="center",
        color=INK,
        fontsize=17,
        weight="bold",
    )
    fig.text(0.75, 0.94, "AFTER", ha="center", color=ACCENT, fontsize=11, weight="bold")
    fig.text(
        0.75,
        0.89,
        "Optimized with the skill",
        ha="center",
        color=INK,
        fontsize=17,
        weight="bold",
    )
    fig.text(
        0.5,
        0.04,
        footer,
        ha="center",
        color=MUTED,
        fontsize=9,
    )
    return fig, axes


def finish_after_axis(ax: plt.Axes) -> None:
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.tick_params(axis="both", length=0, colors=MUTED, labelsize=9)
    ax.title.set_color(INK)
    ax.title.set_fontweight("bold")
    ax.title.set_fontsize(13)


def save(fig: plt.Figure, filename: str, output_dir: Path = OUTPUT_DIR) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_dir / filename, facecolor="white", bbox_inches="tight")
    plt.close(fig)


def categorical_bars() -> None:
    regions = ["North America", "Western Europe", "Asia Pacific", "Latin America", "Middle East"]
    revenue = np.array([62, 48, 79, 54, 71])
    x = np.arange(len(regions))
    fig, (before, after) = comparison_canvas()

    before.bar(x, revenue)
    before.set_title("Quarterly Revenue")
    before.set_xlabel("Region")
    before.set_ylabel("Revenue ($k)")
    before.set_xticks(x, regions, rotation=45, ha="right")

    colors = [CONTEXT] * len(regions)
    colors[int(np.argmax(revenue))] = ACCENT
    y = np.arange(len(regions))
    after.barh(y, revenue, color=colors, height=0.62)
    after.set_yticks(y, regions)
    after.invert_yaxis()
    after.set_xlim(0, 90)
    after.set_title("Asia Pacific leads quarterly revenue", loc="left", pad=14)
    after.set_xlabel("Revenue ($k)", color=MUTED, fontsize=9, labelpad=9)
    after.xaxis.grid(True, color=GRID, linewidth=0.8)
    after.set_axisbelow(True)
    for yi, value in zip(y, revenue, strict=True):
        after.text(value + 1.2, yi, f"${value}k", va="center", color=INK, fontsize=9, weight="bold")
    finish_after_axis(after)
    after.spines["bottom"].set_color(GRID)

    save(fig, "01-categorical-bars.png")


def time_series() -> None:
    months = np.arange(12)
    labels = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    series = {
        "Pulse": np.array([12, 13, 15, 17, 18, 21, 23, 25, 27, 30, 33, 36]),
        "Core": np.array([24, 25, 24, 26, 27, 27, 28, 29, 29, 30, 30, 31]),
        "Studio": np.array([18, 19, 19, 20, 21, 22, 21, 23, 24, 24, 25, 26]),
        "Cloud": np.array([28, 27, 29, 30, 29, 31, 32, 32, 33, 34, 34, 35]),
    }
    fig, (before, after) = comparison_canvas()

    for name, values in series.items():
        before.plot(months, values, marker="o", label=name)
    before.set_title("Monthly Active Users")
    before.set_xlabel("Month")
    before.set_ylabel("Users (thousands)")
    before.set_xticks(months, labels, rotation=45)
    before.legend()

    context_styles = {"Core": "--", "Studio": ":", "Cloud": "-."}
    label_y = {"Pulse": 36.3, "Core": 31.0, "Studio": 26.0, "Cloud": 34.7}
    for name, values in series.items():
        if name == "Pulse":
            after.plot(months, values, color=ACCENT, linewidth=2.8, marker="o", markersize=4.5)
        else:
            after.plot(months, values, color=CONTEXT, linewidth=1.4, linestyle=context_styles[name])
        after.text(
            11.25,
            label_y[name],
            name,
            va="center",
            color=ACCENT if name == "Pulse" else MUTED,
            fontsize=9,
            weight="bold" if name == "Pulse" else "normal",
        )
    after.set_title("Pulse triples active users in one year", loc="left", pad=14)
    after.set_ylabel("Users (thousands)", color=MUTED, fontsize=9, labelpad=9)
    after.set_xlim(0, 12.3)
    after.set_ylim(8, 40)
    after.set_xticks([0, 2, 4, 6, 8, 10], [labels[i] for i in [0, 2, 4, 6, 8, 10]])
    after.yaxis.grid(True, color=GRID, linewidth=0.8)
    after.set_axisbelow(True)
    finish_after_axis(after)
    after.spines["bottom"].set_color(GRID)

    save(fig, "02-time-series.png")


def correlation_heatmap() -> None:
    features = ["Satisfaction", "Retention", "Usage", "Support", "Price"]
    corr = np.array(
        [
            [1.00, 0.68, 0.55, -0.38, -0.72],
            [0.68, 1.00, 0.61, -0.22, -0.51],
            [0.55, 0.61, 1.00, -0.18, -0.34],
            [-0.38, -0.22, -0.18, 1.00, 0.26],
            [-0.72, -0.51, -0.34, 0.26, 1.00],
        ]
    )
    fig, (before, after) = comparison_canvas()

    basic = before.imshow(corr)
    before.set_title("Correlation Heatmap")
    before.set_xticks(range(len(features)), features, rotation=45, ha="right")
    before.set_yticks(range(len(features)), features)
    fig.colorbar(basic, ax=before, fraction=0.046, pad=0.04)

    norm = TwoSlopeNorm(vmin=-1, vcenter=0, vmax=1)
    refined = after.imshow(corr, cmap="RdBu_r", norm=norm, aspect="equal")
    after.set_title("Price and satisfaction move in opposite directions", loc="left", pad=14)
    after.set_xticks(range(len(features)), features, rotation=35, ha="right")
    after.set_yticks(range(len(features)), features)
    after.set_xticks(np.arange(-0.5, len(features), 1), minor=True)
    after.set_yticks(np.arange(-0.5, len(features), 1), minor=True)
    after.grid(which="minor", color="white", linewidth=2)
    after.tick_params(which="minor", bottom=False, left=False)
    for row in range(len(features)):
        for col in range(len(features)):
            value = corr[row, col]
            text_color = "white" if abs(value) >= 0.55 else INK
            after.text(col, row, f"{value:.2f}", ha="center", va="center", color=text_color, fontsize=8.5)
    after.spines[:].set_visible(False)
    after.tick_params(axis="both", length=0, colors=MUTED, labelsize=8.5)
    colorbar = fig.colorbar(refined, ax=after, fraction=0.046, pad=0.04, ticks=[-1, -0.5, 0, 0.5, 1])
    colorbar.outline.set_visible(False)
    colorbar.ax.tick_params(length=0, colors=MUTED, labelsize=8)

    save(fig, "03-diverging-heatmap.png")


def longitudinal_experiment() -> None:
    weeks = np.array([0, 2, 4, 6, 8, 10, 12])
    control = np.array([100, 99, 101, 100, 98, 99, 100])
    treatment = np.array([100, 97, 92, 84, 77, 69, 63])
    control_ci = np.array([4, 4, 5, 4, 5, 4, 4])
    treatment_ci = np.array([4, 5, 5, 6, 6, 7, 7])
    fig, (before, after) = comparison_canvas(
        "Illustrative synthetic data | Means and 95% CIs preserved"
    )

    before.errorbar(weeks, control, yerr=control_ci, marker="o", capsize=3, label="Control")
    before.errorbar(weeks, treatment, yerr=treatment_ci, marker="o", capsize=3, label="Treatment")
    before.set_title("Biomarker Over Time")
    before.set_xlabel("Week")
    before.set_ylabel("Biomarker (% baseline)")
    before.legend()

    after.fill_between(
        weeks,
        control - control_ci,
        control + control_ci,
        color=CONTEXT,
        alpha=0.16,
        linewidth=0,
    )
    after.fill_between(
        weeks,
        treatment - treatment_ci,
        treatment + treatment_ci,
        color=BLUE,
        alpha=0.16,
        linewidth=0,
    )
    after.plot(weeks, control, color=CONTEXT, linewidth=1.8, linestyle="--")
    after.plot(weeks, treatment, color=BLUE, linewidth=2.6, marker="o", markersize=4.5)
    after.text(12.25, control[-1], "Control", va="center", color=MUTED, fontsize=9)
    after.text(12.25, treatment[-1], "Treatment", va="center", color=BLUE, fontsize=9, weight="bold")
    after.set_title("Treatment group is 37% below baseline at week 12", loc="left", pad=14)
    after.set_xlabel("Week", color=MUTED, fontsize=9, labelpad=9)
    after.set_ylabel("Biomarker (% baseline)", color=MUTED, fontsize=9, labelpad=9)
    after.set_xlim(0, 14.3)
    after.set_ylim(48, 110)
    after.set_xticks(weeks)
    after.yaxis.grid(True, color=GRID, linewidth=0.8)
    after.set_axisbelow(True)
    finish_after_axis(after)
    after.spines["bottom"].set_color(GRID)

    save(fig, "01-longitudinal-experiment.png", RESEARCH_OUTPUT_DIR)


def volcano_plot() -> None:
    rng = np.random.default_rng(24)
    log2_fold_change = rng.normal(0, 0.85, 240)
    neg_log10_p = rng.gamma(1.25, 1.15, 240)
    log2_fold_change[:4] = [2.45, -2.20, 1.88, -1.74]
    neg_log10_p[:4] = [7.60, 6.85, 5.95, 5.45]
    effect_threshold = 1.0
    significance_threshold = -np.log10(0.05)
    up = (log2_fold_change >= effect_threshold) & (neg_log10_p >= significance_threshold)
    down = (log2_fold_change <= -effect_threshold) & (neg_log10_p >= significance_threshold)
    background = ~(up | down)
    hit_count = int(np.count_nonzero(up | down))
    fig, (before, after) = comparison_canvas(
        "Illustrative synthetic data | Identical effect and significance thresholds"
    )

    before.scatter(log2_fold_change, neg_log10_p)
    before.axvline(-effect_threshold, linestyle="--")
    before.axvline(effect_threshold, linestyle="--")
    before.axhline(significance_threshold, linestyle="--")
    before.set_title("Volcano Plot")
    before.set_xlabel("log2 fold change")
    before.set_ylabel("-log10 adjusted p-value")

    after.scatter(
        log2_fold_change[background],
        neg_log10_p[background],
        s=18,
        color="#B8C0C8",
        alpha=0.72,
        linewidth=0,
    )
    after.scatter(log2_fold_change[down], neg_log10_p[down], s=25, color=BLUE, alpha=0.88, linewidth=0)
    after.scatter(log2_fold_change[up], neg_log10_p[up], s=25, color=ACCENT, alpha=0.88, linewidth=0)
    after.axvline(-effect_threshold, color=GRID, linestyle="--", linewidth=1)
    after.axvline(effect_threshold, color=GRID, linestyle="--", linewidth=1)
    after.axhline(significance_threshold, color=GRID, linestyle="--", linewidth=1)
    for index, name, offset in zip(
        range(4),
        ["GENE1", "GENE2", "GENE3", "GENE4"],
        [(5, 5), (-34, 5), (5, 5), (-34, 5)],
        strict=True,
    ):
        after.annotate(
            name,
            (log2_fold_change[index], neg_log10_p[index]),
            xytext=offset,
            textcoords="offset points",
            color=INK,
            fontsize=8,
            weight="bold",
        )
    after.text(-3.05, 8.25, "Lower in treatment", color=BLUE, fontsize=8.5, weight="bold")
    after.text(1.70, 8.25, "Higher in treatment", color=ACCENT, fontsize=8.5, weight="bold")
    after.set_title(f"{hit_count} genes pass both reporting thresholds", loc="left", pad=14)
    after.set_xlabel("log2 fold change", color=MUTED, fontsize=9, labelpad=9)
    after.set_ylabel("-log10 adjusted p-value", color=MUTED, fontsize=9, labelpad=9)
    after.set_xlim(-3.4, 3.4)
    after.set_ylim(0, 8.8)
    finish_after_axis(after)
    after.spines["bottom"].set_color(GRID)

    save(fig, "02-volcano-plot.png", RESEARCH_OUTPUT_DIR)


def forest_plot() -> None:
    studies = ["Study A", "Study B", "Study C", "Study D", "Study E", "Study F"]
    odds_ratio = np.array([0.72, 0.91, 0.64, 1.08, 0.78, 0.86])
    lower = np.array([0.55, 0.70, 0.48, 0.80, 0.60, 0.67])
    upper = np.array([0.94, 1.18, 0.86, 1.45, 0.96, 1.10])
    xerr = np.vstack([odds_ratio - lower, upper - odds_ratio])
    y = np.arange(len(studies))
    precise = upper < 1
    fig, (before, after) = comparison_canvas(
        "Illustrative synthetic data | Odds ratios, 95% CIs, and log scale preserved"
    )

    before.errorbar(odds_ratio, y, xerr=xerr, fmt="o", capsize=4)
    before.axvline(1, color="black", linestyle="--")
    before.set_xscale("log")
    before.set_yticks(y, studies)
    before.invert_yaxis()
    before.set_title("Forest Plot")
    before.set_xlabel("Odds ratio (95% CI)")

    for index in y:
        color = BLUE if precise[index] else CONTEXT
        after.plot([lower[index], upper[index]], [index, index], color=color, linewidth=2)
        after.scatter(odds_ratio[index], index, color=color, s=42, zorder=3, edgecolor="white", linewidth=0.8)
        after.text(
            1.58,
            index,
            f"{odds_ratio[index]:.2f} [{lower[index]:.2f}, {upper[index]:.2f}]",
            va="center",
            color=INK,
            fontsize=8.3,
        )
    after.axvline(1, color=MUTED, linestyle="--", linewidth=1.1)
    after.set_xscale("log")
    after.set_xlim(0.40, 2.15)
    after.set_yticks(y, studies)
    after.invert_yaxis()
    after.set_xticks([0.5, 1, 2], ["0.5", "1.0", "2.0"])
    after.xaxis.set_minor_formatter(NullFormatter())
    after.set_title("Most estimates favor treatment; uncertainty remains", loc="left", pad=14)
    after.set_xlabel("Odds ratio (95% CI, log scale)", color=MUTED, fontsize=9, labelpad=9)
    after.text(0.02, -0.13, "Favors treatment", transform=after.transAxes, color=BLUE, fontsize=8)
    after.text(0.78, -0.13, "Favors control", transform=after.transAxes, color=MUTED, fontsize=8)
    after.xaxis.grid(True, which="major", color=GRID, linewidth=0.8)
    after.set_axisbelow(True)
    finish_after_axis(after)
    after.spines["bottom"].set_color(GRID)

    save(fig, "03-forest-plot.png", RESEARCH_OUTPUT_DIR)


def main() -> None:
    plt.rcdefaults()
    categorical_bars()
    time_series()
    correlation_heatmap()
    longitudinal_experiment()
    volcano_plot()
    forest_plot()
    print(f"Generated 6 comparison images in {OUTPUT_DIR.parent}")


if __name__ == "__main__":
    main()
