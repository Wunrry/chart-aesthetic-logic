# Publication Specifications & Multipanel Layout

Treat the final printed column width as the design canvas. Never draw an oversized figure and shrink it in LaTeX.

## Target Physical Width Quick Reference

Verify against the current venue template (`\the\columnwidth` and `\the\textwidth` in LaTeX, where `1 in = 72.27 pt` in TeX and `72 pt` in PDF):

| Venue / Format | Single Column | Double Column / Full Width | Recommended Font Range (at 1:1) |
| :--- | :--- | :--- | :--- |
| **IEEE** (Transactions / ICRA / IROS / CVPR) | `3.50 in` (~252 pt) | `7.16 in` (~516 pt) | 7.5–9 pt (match 8 pt caption) |
| **ACM** (SIGGRAPH / CHI / two-column) | `3.33 in` (~240 pt) | `7.00 in` (~504 pt) | 7.5–9 pt |
| **NeurIPS / ICLR** (single-column) | — | `5.50 in` (~396 pt) | 8–10 pt (match 10 pt body) |
| **ICML** (two-column) | `3.25 in` (~234 pt) | `6.75 in` (~486 pt) | 7.5–9 pt |
| **Nature / Science** | `3.50 in` (89 mm) | `7.20 in` (183 mm) | 5–7 pt (Nature); 6–8 pt (Science) |
| **Springer LNCS** | — | `4.80 in` (122 mm) | 8–9 pt |

## Typography & Vector/Raster Hygiene

- **No `bbox_inches="tight"` scaling drift**: Exporting with `bbox_inches="tight"` changes the physical PDF width unpredictably, causing `\includegraphics[width=\columnwidth]` to rescale the entire graphic and distort font sizes. Instead:
  1. Set exact `figsize=(W_col, H)` in inches.
  2. Enable `layout="constrained"` (Matplotlib) or explicit `width` (PGFPlots).
  3. Export without `bbox_inches="tight"`; inspect padding with `scripts/audit_figure.py`.
- **Font family alignment**: Match the manuscript's visual register—serif (`Times` / `STIXGeneral` / Computer Modern) for traditional IEEE/Springer papers, clean sans-serif (`Helvetica` / `Arial` / `DejaVu Sans`) for Nature/Science/modern ML venues.
- **Hybrid vector/raster for dense data**: Keep axes, labels, legends, and summary lines as vector paths. For scatter plots $> 3000$ points, contour meshes, or heatmaps, pass `rasterized=True` on that specific artist and export at `dpi=300` (minimum `600` for fine line art if rasterized).
- **Avoid transparency traps**: Some strict print workflows (e.g., older IEEE PDF eXpress profiles) warn on PDF alpha channels. When printing compatibility is critical, simulate translucency by blending colors against white in RGB rather than relying on `alpha < 1`, or verify against the venue's PDF checker.

## Multipanel & Ablation Discipline

- **One argument per figure**: Order subpanels `(a), (b), (c)` along the experimental narrative (e.g., overall performance -> scaling -> ablation).
- **Consistent scales**: Share Y-axis limits across comparable panels whenever units match; if a panel requires a distinct scale, make its axis ticks explicit and note the scale change in the caption.
- **Shared legends**: Pull duplicated legends out into a single top-center or bottom-center figure legend (`fig.legend(..., ncol=...)`).
- **Panel labels**: Place `(a)`, `(b)` consistently at the upper-left corner outside the data region (`x=-0.12, y=1.06` in axes coords or via `subfigures`) in bold sans-serif matching caption style.
- **Caption boundary**: Put experimental setup, sample size $N$, uncertainty metric definition, and takeaway interpretation in the LaTeX `\caption{}`; keep in-figure text minimal for mark decoding.
