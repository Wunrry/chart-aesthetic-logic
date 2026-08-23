# TikZ and PGFPlots Figures

Use this reference when the chart source lives in a .tex project or the user explicitly chooses TikZ/PGFPlots. PGFPlots is built on TikZ and provides axes, ticks, legends, scaling, and 2D/3D plotting inside the LaTeX document. It is a strong fit for small-to-medium static scientific figures whose typography and dimensions must match the manuscript.

## Select the Boundary

- Choose TikZ/PGFPlots when document-native fonts and math, exact column dimensions, reusable TeX styles, and vector output matter more than interactive exploration or very large data volume.
- Keep the source of truth in Python when data cleaning, statistical estimation, bootstrapping, or repeated exploratory iteration is the hard part. Export a stable table or a publication-ready vector artifact rather than reimplementing analysis in TeX.
- Avoid forcing PGFPlots to render huge datasets, interactive charts, or rapidly changing exploratory views. Use a pre-aggregated table, downsampled display layer, or an external renderer while preserving the full data elsewhere.

## Establish a Reproducible Preamble

- Pin the tested PGFPlots compatibility level with \pgfplotsset{compat=<tested-version>} and record the TeX distribution/package version. Do not copy an old compat value without checking the installed package; compatibility settings control defaults and can change visual output.
- Define shared styles, colors, fonts, line widths, tick policies, and cycle lists once with \pgfplotsset{...}. Apply semantic styles such as modelA, uncertainty, or reference-line instead of repeating raw options in every axis.
- Load only the libraries the figure uses. Common choices include groupplots for aligned panels, fillbetween for interval bands, statistics for supported statistical plots, and units when axis-unit handling is needed.
- Keep dimensions in the figure source or a shared style file. Set width and height deliberately for the target column instead of relying on a default canvas.

## Keep Data and Drawing Separate

- Prefer \addplot table or pgfplotstable for tabular data and keep generated tables under version control or in a documented build step. Avoid manually transcribing many coordinates into drawing commands.
- Keep transformations, filtering, and statistical calculations in the analysis pipeline unless a simple deterministic coordinate transform is explicitly part of the figure source.
- Use groupplot with shared, intentionally chosen scales for model or condition comparisons. Share axes only when units and comparison semantics justify it; otherwise label the differing limits clearly.
- Use explicit axis labels, units, limits, baselines, and normalization. A visually consistent TikZ figure is still misleading if its axis semantics differ from the source analysis.

## Compile Efficiently and Inspect the PDF

- For many or expensive TikZ/PGFPlots figures, use the documented externalization library with \usepgfplotslibrary{external} and \tikzexternalize to cache each figure as a separate PDF. Configure the build's shell-escape permissions, output prefix, and clean/rebuild behavior explicitly; do not commit opaque caches as source.
- For an independently reusable figure, keep a minimal standalone TeX entry point or a figure-only source that imports the project's shared style. Compile it with the same engine, fonts, and compatibility level as the manuscript before inserting it.
- Inspect the final figure inside the manuscript at target column width. Check crop box, embedded fonts, math glyphs, line joins, clipping, legends, and grayscale/CVD readability; a standalone PDF preview can hide layout interactions.
- Preserve the generated PDF/SVG only when the project packaging requires it. The .tex source, data inputs, package versions, and build command remain the reproducible artifact.

Official references: [PGFPlots manual](https://tikz.dev/pgfplots/), [PGFPlots externalization library](https://tikz.dev/pgfplots/libs-external), [Overleaf PGFPlots guide](https://www.overleaf.com/learn/latex/Pgfplots_package), and [CTAN PGFPlots package](https://ctan.org/pkg/pgfplots).

Finish when the TeX source compiles with the recorded package versions, the exported vector figure matches the manuscript's dimensions and fonts, and its data semantics agree with the analysis source.
