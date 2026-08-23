---
name: chart-aesthetic-logic
description: "Create, revise, style, or technically review data charts in Matplotlib, Seaborn, Plotly, or LaTeX TikZ/PGFPlots when the user explicitly requests chart or plot work, including requests that provide plotting code. Excludes generic image viewing, description, OCR, captioning, and non-chart image editing."
---

# Chart Aesthetic Logic

Improve the chart's communication without changing what its data says. Treat the rules below as defaults that yield to the chart type, output medium, accessibility needs, brand system, and explicit user constraints.

## Design Lenses

- **Signal economy**: Treat data-ink ratio as a decision test, not a score to maximize. Let each visible mark encode data or help viewers decode it. Remove decorative ink before adding styling; retain axes, scales, uncertainty, and reference cues that protect interpretation.
- **Perceptual honesty**: Make visual differences track data differences. Use coherent lightness progression and scale-aware color so the palette reveals structure without creating false boundaries or emphasis.

## Workflow

### 1. Inspect the intent and constraints

- Read the plotting code, data transformations, labels, scales, and export settings before editing.
- Identify the chart type, audience, output medium, dimensions, and intended comparison or focal message.
- **Publication**: Read [references/publication-figures.md](references/publication-figures.md) for figures constrained by publication layout or export requirements.
- **Distribution**: Read [references/distribution-plots.md](references/distribution-plots.md) before selecting histogram bins, smoothers, or fitted curves.
- **TikZ/PGFPlots**: Read [references/tikz-figures.md](references/tikz-figures.md) for data plots authored in `.tex` and compiled with LaTeX.
- Infer a takeaway only when the plotted data supports it. Otherwise use an accurate descriptive title or ask the user for the intended message.
- Preserve an established style guide, journal specification, theme, or user-requested aesthetic when one exists.

Complete this step when the chart type, audience, medium, dimensions, comparison, and purpose of every existing encoding are identified, and every triggered reference has been read.

### 2. Select the toolchain and dependencies

- Keep the existing plotting library when it can satisfy the output, interaction, and statistical requirements. Migrate only when another tool removes a real limitation, not merely to restyle a chart.
- For rapid EDA and statistical graphics over tidy Pandas data, prefer Seaborn when its figure-level mappings, distribution plots, categorical plots, KDE, aggregation, or error-bar APIs reduce manual work. Set and verify the estimator, error-bar meaning, bootstrap behavior, and category ordering rather than accepting statistical defaults blindly.
- For static papers, theses, and print-ready figures, prefer Matplotlib for precise control when the figure is authored in Python. Add SciencePlots when a `science`, `ieee`, `nature`, or related style matches the target format; apply it through a local style context, verify the journal's current dimensions and typography rules, and check LaTeX/font availability or use an appropriate `no-latex` combination.
- For data plots that must share the manuscript's LaTeX fonts, math typesetting, dimensions, and vector output, prefer TikZ/PGFPlots inside the `.tex` project. Use it for small-to-medium static data and diagrams that benefit from document-native styling; keep Python/Seaborn/Matplotlib for exploratory analysis, large data, or workflows whose source of truth is already Python.
- For web reports and interactive dashboards, prefer Plotly when hover, zoom, selection, or browser embedding is required. Use a host such as Dash or Streamlit when the task needs cross-filtering, application state, or controls across multiple figures.
- When the selected tool is missing and dependency changes are in scope, install it with the project's package manager, update the manifest and lockfile, and verify both import and rendering. Keep dependencies project-local. When environment changes are out of scope, use the best fitting installed tool or state the missing dependency.

Complete this step when the chosen stack fits the delivery medium and required semantics, and every added dependency has a necessary capability.

### 3. Preserve semantics

Keep these properties unchanged unless the user requests a semantic change:

- source data, filtering, aggregation, ordering, and statistical calculations;
- axis variables, units, meaningful bounds, zero baselines, and linear or logarithmic scales;
- uncertainty, missing values, reference lines, and category-to-color mappings;
- public function signatures, return values, output paths, and required file formats.

Make any necessary semantic change explicit in the response. Complete this step when the original and revised charts encode the same facts.

### 4. Diagnose structure before styling

- **Hierarchy**: Identify the element with the greatest visual weight and compare it with the intended focal data. Flag titles, labels, legends, or annotations that dominate the comparison.
- **Frame**: Compare the data extent with the axis domain and outer margins. Identify ranges required by zero baselines, shared comparisons, forecasts, or meaningful absence before treating empty space as waste.
- **Semantics**: Verify units, normalization, aggregation, smoothing, interpolation, uncertainty, and reference values before evaluating appearance.
- **Roles**: Classify each visible layer as primary data, context, structure, or emphasis. Flag unrelated layers that compete with equal color, lightness, or weight.
- **Scaffolding**: Identify minor ticks, gridlines, spines, borders, and repeated labels that do not improve orientation, lookup, or interpretation.

Complete this step when all five audit categories have an explicit pass or failure and every failure has a planned correction.

### 5. Build a perceptually honest hierarchy

- Use neutral structure, restrained context, and emphasis proportional to the intended comparison.
- Match color to meaning:
  - nominal categories: a qualitative palette with distinguishable hues of comparable visual weight and no implied order;
  - ordered categories and low-to-high values: a perceptually uniform sequential palette with monotonic lightness, such as `viridis`, `magma`, or `cividis`;
  - change around a meaningful domain midpoint: a perceptually balanced diverging palette normalized around that value; do not invent a midpoint merely because the data has a mean;
  - periodic values such as direction or phase: a cyclic palette.
- Reserve emphasis for data that carries the focal comparison. Use line style, marker shape, position, or text as a second cue when color alone is insufficient.
- Prefer colorblind-safe choices and sufficient text/background contrast. Use lightness as the primary ordering cue in continuous maps. Avoid rainbow and `jet` maps for ordered values because their uneven, non-monotonic lightness creates false boundaries and misleading emphasis.
- When the chart needs a new discrete palette and web research is in scope, use [Color Hunt](https://colorhunt.co/) for candidates. Assign only the needed swatches by function and lightness: background, ink, context, and focal accent. Record the palette URL and exact hex values for reproducibility.
- Treat decorative palettes as candidates, not validation. Test contrast, color-vision deficiencies, and grayscale output; use validated perceptually uniform colormaps rather than interpolating decorative swatches for continuous data.
- Use an insight title when evidence supports it; otherwise use a precise descriptive title. Keep units and necessary context in labels or a subtitle.
- Label series directly when labels remain legible and stable. Use a compact legend when direct labels would overlap, clip, or overload a dense or interactive chart.

Complete this step when every role uses a consistent encoding, emphasis follows the intended comparison, and labels or redundant cues make color-dependent meaning accessible.

### 6. Apply signal economy by chart type

- Start with flat data marks and a restrained background. Add an effect only when it encodes meaning or materially improves lookup, grouping, or comparison.
- Cartesian charts: keep gridlines on the axes needed for value lookup; lighten or remove spines that do not anchor a scale; remove duplicate ticks and labels; prefer horizontal bars when long category labels would otherwise rotate.
- Time series: retain gridlines or reference markers that aid temporal lookup; label endpoints only when spacing permits.
- Heatmaps and image plots: preserve cell boundaries, aspect ratio, colorbar, and axis structure needed to decode the matrix.
- Small multiples: keep scales, typography, and encodings consistent across panels; remove repetition only when shared context remains unambiguous.
- Apply only rules that match the chart's coordinate system and medium. Preserve required interactive affordances and established themes.
- Layout: allocate stable space for titles, labels, annotations, legends, and colorbars. Preserve useful whitespace without shrinking the data region unnecessarily.

Complete this step when every failed hierarchy, frame, or scaffolding audit item is corrected or retained for an explicit semantic reason.

### 7. Render and verify

- Run the plotting code and render the actual target format whenever the environment permits.
- Check for exceptions, new warnings, clipped text, overlapping annotations, unreadable ticks, unstable direct labels, and misleading color normalization.
- Inspect the intended output size, not only an enlarged notebook preview. Verify dimensions, DPI, transparency, and file format when exporting.
- Confirm that the focal data is distinguishable, every encoding is explained, and the chart remains understandable without relying on color alone.
- Compare the revised chart with the original code to confirm that data and statistical semantics remain unchanged.

Finish only after the code runs without new errors or warnings, the target-size layout has no clipping or collisions, export settings match the medium, color-dependent meaning has a redundant cue, and comparison with the original confirms semantic equivalence. If rendering is unavailable, state which checks remain unverified.
