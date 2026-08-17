# Distribution Plots

Use these rules for histograms, KDEs, empirical distributions, and parametric fits.

- State whether the vertical axis represents count, probability, proportion, or probability density. Use `Density` only for a density-normalized quantity.
- Match overlaid layers mathematically. Overlay a KDE on a density-normalized histogram, or scale it explicitly to count units.
- Choose bins from domain conventions or a defensible rule such as Freedman-Diaconis or Scott. Inspect reasonable alternatives instead of tuning bins for appearance.
- Use common bin edges and support when comparing distributions; different automatic bins can manufacture apparent differences.
- Treat KDE bandwidth as a modeling choice. Inspect plausible bandwidths, boundary behavior, and sample size before interpreting bumps as modes. Omit KDE for discrete, bounded, sparse, or small-sample data when it obscures the observations.
- Add a parametric fit only when its assumptions are scientifically justified. Label assumed fits and empirical smoothers accurately.
- Preserve meaningful support and outliers when tightening the view. Indicate any intentional clipping.
- Add sample size, units, reference values, or compact summaries only when they help readers judge the claim.

Finish when every distribution layer uses compatible units and its smoothing or model assumptions are explicit.
