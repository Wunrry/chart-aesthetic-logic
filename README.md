# Chart Aesthetic Logic

[English](README.md) | [简体中文](README.zh-CN.md)

An AI agent skill for creating, reviewing, and refining Python charts in Matplotlib, Seaborn, and Plotly. It guides an agent through visual hierarchy, scale-aware color, decluttering, annotation, accessibility, and rendered-output verification while protecting the chart's data and statistical meaning.

## Before and after

Each comparison uses the same data and chart semantics. The left side uses basic Matplotlib; the right side applies this skill's hierarchy, labeling, color, and decluttering logic.

### General examples

#### Categorical bars

![Basic Matplotlib bar chart compared with a skill-optimized horizontal bar chart](assets/comparisons/01-categorical-bars.png)

#### Time series

![Basic Matplotlib time series compared with a skill-optimized time series](assets/comparisons/02-time-series.png)

#### Diverging heatmap

![Basic Matplotlib heatmap compared with a skill-optimized diverging heatmap](assets/comparisons/03-diverging-heatmap.png)

### Research examples

These examples use illustrative synthetic data. Confidence intervals, reporting thresholds, reference lines, and logarithmic scales are identical before and after styling.

#### Longitudinal experiment

![Basic longitudinal experiment compared with a skill-optimized chart preserving 95% confidence intervals](assets/research-comparisons/01-longitudinal-experiment.png)

#### Differential-expression volcano plot

![Basic volcano plot compared with a skill-optimized plot preserving effect and significance thresholds](assets/research-comparisons/02-volcano-plot.png)

#### Forest plot

![Basic forest plot compared with a skill-optimized plot preserving odds ratios, confidence intervals, and log scale](assets/research-comparisons/03-forest-plot.png)

## Install

```bash
npx skills@latest add wunrry/chart-aesthetic-logic
```

You can also install the repository through any assistant that supports the Agent Skills format.

## Example prompts

```text
Beautify this Matplotlib plot for a quarterly report.
Make this Seaborn KDE chart publication-ready without changing its statistical meaning.
Review this Plotly dashboard chart for visual hierarchy and color accessibility.
Create a clear sales comparison chart from this dataframe.
```

## Behavior

The skill directs an agent to:

1. Inspect the chart's purpose, audience, medium, and existing constraints.
2. Preserve data transformations, scales, uncertainty, and public code behavior.
3. Match color and emphasis to the data's semantics.
4. Adapt decluttering decisions to the chart type rather than applying one fixed style.
5. Run the code and inspect the rendered output for clipping, overlap, accessibility, and export quality.

Design guidance is expressed as defaults with explicit exceptions. For example, direct labels are preferred when they remain legible, while dense or interactive charts may be clearer with a compact legend. Insight titles are used only when the underlying data supports the claimed conclusion.

## Maintenance checks

Before describing a release as production-ready, run the reusable cases in [`evals/cases.yaml`](evals/cases.yaml). They cover:

- a categorical bar chart with long labels;
- a dense multi-series time plot;
- a heatmap with a colorbar and meaningful midpoint;
- a faceted or small-multiple figure;
- a dark-theme or brand-constrained chart;
- a chart with uncertainty or missing values;
- an inaccessible palette that requires redundant visual cues;
- a request with insufficient evidence for a conclusion-style title.

For each case, confirm that the revised code runs, the output has no clipping or overlap, and data, scales, uncertainty, category mappings, and export behavior remain unchanged unless the prompt explicitly requests otherwise.

## License

MIT
