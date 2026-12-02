---
name: chart-aesthetic-logic
description: "Create, refactor, or audit camera-ready academic figures (IEEE, NeurIPS, ICML, ICLR, CVPR) in Matplotlib, or LaTeX TikZ/PGFPlots. Excludes conceptual diagrams (architecture/flowcharts/UML), interactive dashboards (Plotly/Dash/Streamlit), generic image viewing, and OCR."
---

# Engineering Publication Figures (IEEE / NeurIPS / ICML)

Produce dense, precise, LaTeX-harmonized scientific figures at exact print column width. Rely on executable style assets and golden recipes rather than guesswork.

## Execution Protocol

1. **Load assets by task** (read ONLY what this figure needs):
   - Always apply `assets/ieee-neurips.mplstyle` for Python plots (or `assets/pgfplots-theme.tex` for `.tex` plots).
   - Pick the closest golden recipe from `examples/` (`learning_curve_ci.py`, `ablation_grouped_bar.py`, `multipanel_pareto_scaling.py`) to inherit exact proportions, line weights, marker sizes, and legend geometry.
   - Load `references/publication-specs.md`, `references/statistical-integrity.md`, or `references/tikz-pgfplots.md` only when venue dimensions, statistical uncertainty/distributions, or TeX compilation are involved.

2. **Non-Negotiable Invariants**:
   - **Semantic conservation**: Never alter data, filtering, sorting, estimators, units, or reference thresholds silently.
   - **Exact 1:1 print width**: Set `figsize=(W_col, H)` (IEEE `3.50 / 7.16 in`, NeurIPS `5.50 in`, ICML `3.25 / 6.75 in`) with `layout="constrained"`. Never use `bbox_inches="tight"` to drift physical width.
   - **Encoding honesty**: Zero baseline mandatory for bars/areas; optional for lines/scatters. No dual Y-axes (use stacked shared-X subplots). Every error bar/band must declare its definition ($\pm 1\,\text{SD}$, $\pm 1\,\text{SEM}$, $95\%\,\text{CI}$, or IQR).
   - **Ours vs. Baselines hierarchy**: Proposed method uses highest visual weight (`lw=1.7`, solid, focal color `#C0392B` or `#004488`, highest `zorder`); baselines recede (`lw=1.15–1.25`, distinct dashes/markers/hatching). Lock the `(color, linestyle, marker)` tuple across all figures in the same paper.
   - **Vector hygiene**: `pdf.fonttype: 42`, `ps.fonttype: 42`; rasterize only dense layers (`>3000` points) with `rasterized=True, dpi=300`.

3. **Hard Audit & 1-Round Visual Critique (Mandatory)**:
   - Run the deterministic gate:
     ```bash
     python scripts/audit_figure.py <output.pdf> --target-width-in <width> --out /tmp/figure_audit.png
     ```
     Fix any exit code `!= 0` (Type 3 font, unembedded font, or width drift `>3%`).
   - **Visual Critique Pass**: Open `/tmp/figure_audit.png` (when vision is available) and act as a strict IEEE/NeurIPS reviewer. Identify the **top 2 visual proportion, hierarchy, or whitespace flaws** (e.g., baseline overshadowing proposed method, colliding text/ticks, awkward floating labels, noisy log minor ticks), fix them once, and re-run `audit_figure.py`. If rendering/vision is unavailable, state which checks remain unverified.
