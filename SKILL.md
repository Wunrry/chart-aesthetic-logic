---
name: chart-aesthetic-logic
description: "Python data-visualization work in Matplotlib, Seaborn, or Plotly: use only when the user explicitly asks to create, modify, refactor, style, or technically review a chart or plot, or provides plotting code. Do not use for generic image viewing, image description, OCR, captioning, or non-chart image editing."
---

# Chart Aesthetic Logic

Improve the chart's communication without changing what its data says. Treat the rules below as defaults that yield to the chart type, output medium, accessibility needs, brand system, and explicit user constraints.

## Scope Gate

Proceed only when the request explicitly concerns a data visualization and includes a chart/plot task, Python plotting code, or a named plotting library. A request to view, describe, OCR, caption, classify, or edit a generic image is outside this skill; handle it without applying chart-aesthetic rules.

## Workflow

### 1. Inspect the intent and constraints

- Read the plotting code, data transformations, labels, scales, and export settings before editing.
- Identify the chart type, audience, output medium, dimensions, and intended comparison or focal message.
- Infer a takeaway only when the plotted data supports it. Otherwise use an accurate descriptive title or ask the user for the intended message.
- Preserve an established style guide, journal specification, theme, or user-requested aesthetic when one exists.

Complete this step when every visible encoding has a known purpose and the constraints that govern the result are accounted for.

### 2. Preserve semantics

Keep these properties unchanged unless the user requests a semantic change:

- source data, filtering, aggregation, ordering, and statistical calculations;
- axis variables, units, limits, zero baselines, and linear or logarithmic scales;
- uncertainty, missing values, reference lines, and category-to-color mappings;
- public function signatures, return values, output paths, and required file formats.

Make any necessary semantic change explicit in the response. Complete this step when the original and revised charts encode the same facts.

### 3. Build the visual hierarchy

- Use neutral structure, restrained context, and a small amount of emphasis. Treat 60-30-10 as a hierarchy heuristic, not a measurable area ratio.
- Match color to meaning:
  - nominal categories: distinct, similarly prominent hues;
  - ordered categories and low-to-high values: a perceptually uniform sequential palette such as `viridis` or `magma`;
  - change around a meaningful midpoint: a perceptually balanced diverging palette with the midpoint normalized correctly;
  - periodic values such as direction or phase: a cyclic palette.
- Reserve emphasis for data that carries the focal comparison. Use line style, marker shape, position, or text as a second cue when color alone is insufficient.
- Prefer colorblind-safe choices and sufficient text/background contrast. Avoid rainbow and `jet` maps for ordered values because their lightness changes create false boundaries.
- Use an insight title when evidence supports it; otherwise use a precise descriptive title. Keep units and necessary context in labels or a subtitle.
- Label series directly when labels remain legible and stable. Use a compact legend when direct labels would overlap, clip, or overload a dense or interactive chart.

Complete this step when viewers can identify the comparison, context, and emphasis without decoding decorative elements.

### 4. Apply chart-specific decluttering

- Cartesian charts: soften only the gridlines needed for value lookup; reduce non-data spines and borders; prefer horizontal bars when long category labels would otherwise rotate.
- Time series: retain gridlines or reference markers that aid temporal lookup; label endpoints only when spacing permits.
- Heatmaps and image plots: preserve cell boundaries, aspect ratio, colorbar, and axis structure needed to decode the matrix.
- Small multiples: keep scales, typography, and encodings consistent across panels; remove repetition only when shared context remains unambiguous.
- Dense, interactive, polar, geographic, 3D, dark-theme, and publication figures: adapt the defaults to their native coordinate system, interaction model, background, or specification instead of forcing Cartesian styling.
- Layout: allocate stable space for titles, labels, annotations, legends, and colorbars. Preserve useful whitespace without shrinking the data region unnecessarily.

Complete this step when every remaining non-data element helps orientation, comparison, or interpretation.

### 5. Render and verify

- Run the plotting code and render the actual target format whenever the environment permits.
- Check for exceptions, new warnings, clipped text, overlapping annotations, unreadable ticks, unstable direct labels, and misleading color normalization.
- Inspect the intended output size, not only an enlarged notebook preview. Verify dimensions, DPI, transparency, and file format when exporting.
- Confirm that the focal data is distinguishable, every encoding is explained, and the chart remains understandable without relying on color alone.
- Compare the revised chart with the original code to confirm that data and statistical semantics remain unchanged.

Finish only when the code runs and the rendered artifact passes every applicable check. If rendering is unavailable, state which visual checks remain unverified.
