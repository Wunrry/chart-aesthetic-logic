#!/usr/bin/env python3
"""Generate deterministic before/after comparison figures."""

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import TwoSlopeNorm
from matplotlib.ticker import NullFormatter, NullLocator


REPO_ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR = REPO_ROOT / "assets" / "comparisons"
RESEARCH_OUTPUT_DIR = REPO_ROOT / "assets" / "research-comparisons"
SKILL_ASSETS = REPO_ROOT / "skills" / "chart-aesthetic-logic" / "assets"
PAPER_STYLE = SKILL_ASSETS / "ieee-neurips.mplstyle"
CRIMSON = "#C0392B"
NAVY = "#004488"
INK = "#111827"
SLATE = "#52525B"
MUTED = "#71717A"

WEEKS = (0, 2, 4, 6, 8, 10, 12)
# Existing synthetic group means and 95% CI half-widths.
CONTROL = (100, 99, 101, 100, 98, 99, 100)
TREATMENT = (100, 97, 92, 84, 77, 69, 63)
CONTROL_CI = (4, 4, 5, 4, 5, 4, 4)
TREATMENT_CI = (4, 5, 5, 6, 6, 7, 7)


def comparison_canvas(
    footer: str = "", *, height: float = 2.55
) -> tuple[plt.Figure, plt.Axes, plt.Axes]:
    fig = plt.figure(figsize=(7.16, height), layout="constrained")
    with plt.style.context("default"):
        before = fig.add_subplot(1, 2, 1)
    after = fig.add_subplot(1, 2, 2)
    before.set_title("(a) Before: default Matplotlib", loc="left")
    after.set_title("(b) After: publication style", loc="left")
    if footer:
        fig.supxlabel(footer, fontsize=8)
    return fig, before, after


def save(fig: plt.Figure, filename: str, output_dir: Path = OUTPUT_DIR) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_dir / filename)
    plt.close(fig)


def categorical_bars() -> None:
    regions = ["North America", "Western Europe", "Asia Pacific", "Latin America", "Middle East"]
    revenue = np.array([62, 48, 79, 54, 71])
    x = np.arange(len(regions))
    fig, before, after = comparison_canvas()
    with plt.style.context("default"):
        before.bar(x, revenue)
    before.set_ylabel("Quarterly revenue ($k)")
    before.set_xticks(x, regions, rotation=35, ha="right")
    before.set_ylim(0, 94)

    focal = int(revenue.argmax())
    after.barh(
        x, revenue, color=[CRIMSON if row == focal else "#CBD5E1" for row in x],
        edgecolor=INK, linewidth=0.5, height=0.62, zorder=3,
    )
    after.set_yticks(x, regions)
    after.invert_yaxis()
    after.set(xlim=(0, 94), xlabel="Quarterly revenue ($k)")
    after.spines[["top", "right"]].set_visible(False)
    after.tick_params(axis="y", right=False, length=0)
    after.tick_params(axis="x", top=False)
    after.yaxis.grid(False)
    after.annotate(
        str(revenue[focal]), (revenue[focal], focal), xytext=(4, 0), textcoords="offset points",
        va="center", color=CRIMSON, fontsize=7.5, fontweight="bold",
    )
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
    fig, before, after = comparison_canvas()
    with plt.style.context("default"):
        for name, values in series.items():
            before.plot(months, values, marker="o", label=name)
        before.legend(loc="lower right", fontsize=7.5)
    before.set_xticks(months, labels, rotation=45, ha="right")

    encodings = {
        "Pulse": (CRIMSON, "-", "o"),
        "Core": (NAVY, "--", "s"),
        "Studio": (SLATE, ":", "^"),
        "Cloud": (MUTED, "-.", "D"),
    }
    for name, values in series.items():
        color, linestyle, marker = encodings[name]
        focal = name == "Pulse"
        after.plot(
            months, values, color=color, linestyle=linestyle, marker=marker, label=name,
            linewidth=1.75 if focal else 1.2, markersize=3.8 if focal else 3.5,
            zorder=5 if focal else 4,
        )
    after.legend(loc="lower right", ncols=2)
    after.xaxis.grid(False)
    ticks = [0, 2, 4, 6, 8, 11]
    after.set_xticks(ticks, [labels[i] for i in ticks])
    for ax in (before, after):
        ax.set(xlim=(-0.4, 11.4), ylim=(8, 40), ylabel="Monthly active users (thousands)")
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
    fig, before, after = comparison_canvas(height=3.05)
    edges = np.arange(len(features) + 1) - 0.5
    basic = before.pcolormesh(edges, edges, corr, cmap="viridis", vmin=-1, vmax=1)
    norm = TwoSlopeNorm(vmin=-1, vcenter=0, vmax=1)
    refined = after.pcolormesh(
        edges, edges, corr, cmap="RdBu_r", norm=norm, edgecolors="white", linewidth=0.6,
    )
    for ax, image in ((before, basic), (after, refined)):
        ax.set_aspect("equal")
        ax.invert_yaxis()
        ax.set_xticks(range(len(features)), features, rotation=45, ha="right")
        ax.set_yticks(range(len(features)), features)
        ax.tick_params(labelsize=7.5)
        ax.grid(False)
        # A relative inset keeps the color scale exactly as tall as the square matrix.
        bar = fig.colorbar(
            image, cax=ax.inset_axes([1.055, 0, 0.045, 1]),
            ticks=[-1, 0, 1] if ax is before else [-1, -0.5, 0, 0.5, 1],
            label="Correlation",
        )
        bar.solids.set_rasterized(False)
        # Slightly overlap adjacent vector swatches to suppress PDF antialiasing seams.
        bar.solids.set_edgecolor("face")
        bar.solids.set_linewidth(0.25)
        if ax is after:
            bar.outline.set_visible(False)
    after.spines[:].set_visible(False)
    after.tick_params(length=0)
    for row, col in np.ndindex(corr.shape):
        value = corr[row, col]
        rgb = np.asarray(refined.cmap(norm(value))[:3])
        linear = np.where(rgb <= 0.04045, rgb / 12.92, ((rgb + 0.055) / 1.055) ** 2.4)
        luminance = linear @ [0.2126, 0.7152, 0.0722]
        after.text(
            col, row, f"{value:.2f}", ha="center", va="center",
            color="white" if luminance < 0.22 else INK, fontsize=8,
        )
    save(fig, "03-diverging-heatmap.png")


def longitudinal_experiment() -> None:
    """Compare default rendering and the paper style on identical axes."""
    with plt.style.context(PAPER_STYLE):
        fig, before, after = comparison_canvas(
            "Synthetic data · group means with 95% confidence intervals"
        )
        with plt.style.context("default"):
            before.errorbar(WEEKS, CONTROL, yerr=CONTROL_CI, marker="o", capsize=3, label="Control")
            before.errorbar(
                WEEKS, TREATMENT, yerr=TREATMENT_CI, marker="o", capsize=3, label="Treatment"
            )
            before.legend(loc="lower left", fontsize=7.5)
            before.tick_params(labelsize=7.5)

        for name, values, ci, color, linestyle, marker, width, size, order in (
            ("Control", CONTROL, CONTROL_CI, NAVY, "--", "s", 1.25, 3.5, 4),
            ("Treatment", TREATMENT, TREATMENT_CI, CRIMSON, "-", "o", 1.75, 3.8, 5),
        ):
            mean = np.asarray(values)
            after.fill_between(WEEKS, mean - ci, mean + ci, color=color, alpha=0.14, lw=0, zorder=2)
            after.plot(
                WEEKS, mean, label=name, color=color, linestyle=linestyle, marker=marker,
                linewidth=width, markersize=size, zorder=order,
            )
        after.legend(loc="lower left")
        after.xaxis.grid(False)
        for ax in (before, after):
            ax.set(
                xlabel="Week", ylabel="Biomarker (% of baseline)",
                xticks=WEEKS, xlim=(-0.6, 12.6), yticks=range(50, 111, 10), ylim=(50, 110),
            )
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
    fig, before, after = comparison_canvas(
        r"Synthetic data · reporting thresholds: $|\log_2\mathrm{FC}| \geq 1$ and adjusted $p \leq 0.05$",
        height=2.90,
    )
    with plt.style.context("default"):
        before.scatter(log2_fold_change, neg_log10_p)
        before.axvline(-effect_threshold, linestyle="--")
        before.axvline(effect_threshold, linestyle="--")
        before.axhline(significance_threshold, linestyle="--")

    for mask, label, color, marker, size in (
        (background, "Not reported", "#94A3B8", "o", 9),
        (down, "Lower", NAVY, "v", 24),
        (up, "Higher", CRIMSON, "^", 24),
    ):
        after.scatter(
            log2_fold_change[mask], neg_log10_p[mask], s=size, color=color,
            marker=marker, edgecolors="white", linewidths=0.35, label=label,
            zorder=2 if marker == "o" else 4,
        )
    after.grid(False)
    for threshold in (-effect_threshold, effect_threshold):
        after.axvline(threshold, color=MUTED, linestyle="--", linewidth=0.8)
    after.axhline(significance_threshold, color=MUTED, linestyle="--", linewidth=0.8)
    after.legend(loc="upper center", ncols=3, fontsize=7, columnspacing=0.65)
    for index in range(4):
        on_right = log2_fold_change[index] > 0
        after.annotate(
            f"GENE{index + 1}",
            (log2_fold_change[index], neg_log10_p[index]),
            xytext=(-4 if on_right else 4, 1),
            textcoords="offset points",
            ha="right" if on_right else "left",
            va="center",
            fontsize=7.5,
        )
    for ax in (before, after):
        ax.set(
            xlim=(-3.4, 3.4), ylim=(0, 9.2),
            xlabel=r"$\log_2$ fold change", ylabel=r"$-\log_{10}$(adjusted $p$)",
        )
    save(fig, "02-volcano-plot.png", RESEARCH_OUTPUT_DIR)


def forest_plot() -> None:
    studies = ["Study A", "Study B", "Study C", "Study D", "Study E", "Study F"]
    odds_ratio = np.array([0.72, 0.91, 0.64, 1.08, 0.78, 0.86])
    lower = np.array([0.55, 0.70, 0.48, 0.80, 0.60, 0.67])
    upper = np.array([0.94, 1.18, 0.86, 1.45, 0.96, 1.10])
    xerr = np.vstack([odds_ratio - lower, upper - odds_ratio])
    y = np.arange(len(studies))
    fig, before, after = comparison_canvas(
        "Synthetic data · 95% CIs · After: filled excludes OR = 1; hollow includes OR = 1"
    )
    with plt.style.context("default"):
        before.errorbar(odds_ratio, y, xerr=xerr, fmt="o", capsize=4)
        before.axvline(1, color="black", linestyle="--")
    excludes_null = (upper < 1) | (lower > 1)
    for row in y[::2]:
        after.axhspan(row - 0.5, row + 0.5, color="#F1F5F9", zorder=0)
    for mask, color, face, edge in (
        (excludes_null, NAVY, NAVY, "white"),
        (~excludes_null, MUTED, "white", SLATE),
    ):
        after.errorbar(
            odds_ratio[mask], y[mask], xerr=xerr[:, mask], fmt="s", color=color,
            markerfacecolor=face, markeredgecolor=edge, markersize=5,
            elinewidth=1.3, capsize=0, zorder=4,
        )
    after.axvline(1, color=MUTED, linestyle="--", linewidth=0.9, zorder=1)
    after.grid(False)
    after.spines[["left", "right"]].set_visible(False)
    after.tick_params(axis="y", left=False, right=False)

    for ax in (before, after):
        ax.set_xscale("log")
        ax.set(xlim=(0.40, 1.60), ylim=(len(studies) - 0.5, -0.5), xlabel="Odds ratio (log scale)")
        ax.set_yticks(y, studies)
        ax.set_xticks([0.5, 0.75, 1, 1.5], ["0.5", "0.75", "1.0", "1.5"])
    before.xaxis.set_minor_formatter(NullFormatter())
    after.xaxis.set_minor_locator(NullLocator())
    save(fig, "03-forest-plot.png", RESEARCH_OUTPUT_DIR)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--longitudinal-only", action="store_true", help="Render only the longitudinal comparison."
    )
    args = parser.parse_args()
    plt.rcdefaults()
    if args.longitudinal_only:
        longitudinal_experiment()
        print(f"Updated 01-longitudinal-experiment.png in {RESEARCH_OUTPUT_DIR}")
    else:
        with plt.style.context(PAPER_STYLE):
            categorical_bars()
            time_series()
            correlation_heatmap()
            volcano_plot()
            forest_plot()
        longitudinal_experiment()
        print(f"Generated 6 comparison images in {OUTPUT_DIR.parent}")


if __name__ == "__main__":
    main()
