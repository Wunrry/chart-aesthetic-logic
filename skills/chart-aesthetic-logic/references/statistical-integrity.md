# Statistical Integrity, Uncertainty & Distributions

## Uncertainty & Error Bars

- **Explicit definition required**: Never plot bare error bars or shaded bands without stating what they represent:
  - $\pm 1\,\text{SD}$: data dispersion (how spread out individual observations/runs are).
  - $\pm 1\,\text{SEM}$: precision of the estimated mean ($\text{SD}/\sqrt{n}$); never use SEM to make noisy results look tighter without declaring $n$.
  - $95\%\,\text{CI}$ (parametric or bootstrap): interval estimate of the population parameter; state bootstrap resamples and seed count.
  - $\text{IQR}$ (25th–75th percentile) around the median: preferred for skewed or bounded metrics (e.g., latency, error distance, RL returns).
- **Small sample rule ($n \le 20$)**: Avoid bar charts with error bars ("dynamite plots"), which hide multimodality, skew, and outliers. Show individual points (strip/swarm plot) overlaid with median/mean + interval, or use a raincloud plot.
- **RL & iterative training curves**: Plot raw or lightly smoothed learning curves against a consistent X-axis (environment steps, wall-clock time, or gradient updates—never conflate them). When applying EMA/rolling smoothing, state the window/smoothing factor and show the raw curve faintly or report seed variance over raw evaluations.

## Baseline & Axis Honesty

- **Length/area encodings** (bar charts, stacked areas): Must start at `0`. Truncating the baseline inflates the Lie Factor ($\text{visual ratio} / \text{data ratio}$) and misleads readers.
- **Position encodings** (line plots, scatter plots, dot/lollipop plots, box plots): Zero baseline is optional when differences occur in a narrow high band (e.g., 95%–99% accuracy); ensure tick labels make the cropped range unmistakable.
- **Dual Y-axes forbidden**: Arbitrary scaling of two Y-axes fabricates visual intersections and spurious correlations. Use vertically stacked subplots sharing the X-axis instead.
- **Log scales**: Use for multiplicative ratios, power laws, or spans $> 2$ orders of magnitude. Never plot zero or negative values on a log axis without an explicit `symlog` transition and clear linear-region markers.

## Distribution Plots (Histograms, KDEs & Fits)

- **Exact vertical axis semantics**: Label the Y-axis explicitly as `Count`, `Proportion`, `Probability`, or `Probability Density`. Reserve `Density` strictly for unit-area normalized curves ($\int f(x)\,dx = 1$).
- **Unit-matched overlays**: Overlay a KDE only on a density-normalized histogram (`stat="density"` / `density=True`), or explicitly rescale the KDE to count units.
- **Defensible binning**: Select bins from domain conventions or Freedman-Diaconis / Scott rules—never tune bin width to manufacture or erase peaks. When comparing multiple distributions, enforce **identical bin edges and support**.
- **KDE caution**: Treat bandwidth as a modeling assumption. Omit KDEs for discrete, heavily bounded (e.g., $[0, 1]$ without boundary correction), or small-sample data where smoothing leaks mass outside valid support.
- **Parametric fits**: Add a fitted curve only when the model is scientifically justified; distinguish empirical smoothers from theoretical fits in the legend and report goodness-of-fit or parameter uncertainty when making quantitative claims.
