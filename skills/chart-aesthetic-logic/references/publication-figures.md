# Publication Figures

Use these rules for figures constrained by a paper, thesis, preprint, or technical-report format. Treat the final physical size as the design canvas.

## Preflight

- Read the current venue specification and record the target column width, allowed formats, color mode, minimum resolution, and font requirements before choosing a style.
- Set the physical figure dimensions at the start. Build typography, line widths, markers, and spacing for that size instead of shrinking an oversized composition at export.
- Use an embeddable font family accepted by the venue. Verify font embedding and math glyphs in the exported file rather than relying on the plotting environment's preview.
- Prefer vector output for text, axes, and line art. Rasterize only dense layers that make vector output impractical, and render raster content at the venue's required final-size resolution.

## Multipanel Composition

- Give the figure one comparison task and order panels by the scientific argument, experimental sequence, or model baseline.
- Keep panel dimensions and semantic encodings consistent. Share scales only when variables and units support direct comparison; expose any necessary scale differences.
- Follow the venue's panel-label convention and place labels consistently without consuming the data region.
- Put extended interpretation, definitions, and shared legend context in the manuscript caption. Keep in-panel text limited to what readers need to decode the marks.

## Export Preflight

- Open the exported artifact and inspect its crop box, font embedding, transparency, thin lines, rasterized layers, and panel alignment.
- Inspect at final column width in color and grayscale. Confirm that text, markers, and line styles remain distinguishable without zooming.

Finish when every recorded venue requirement is satisfied and the exported artifact, rather than only the notebook preview, passes the preflight.
