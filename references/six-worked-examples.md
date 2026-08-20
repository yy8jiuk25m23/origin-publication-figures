# Six worked examples

These examples use public Seaborn sample datasets and were rendered as native
Origin graphs at 1800×1377 pixels. The displayed numbers are a validated visual
master for this project, not universal journal-final values. Recalculate them
for the target physical page.

Editable reference projects are stored under `assets/opju/`, and the public
source data are under `assets/data/`. Open the OPJU files to inspect worksheet
columns, layer order, legends, axes, and template behavior. Use
`scripts/origin_six_examples.py` to reproduce the gallery on a compatible local
Origin installation.

## Shared style system

| Parameter family | Shared value or rule |
|---|---|
| Typeface | Arial |
| Axis title | 30 pt, bold |
| Tick/category labels | 24 pt, regular; 28 pt for the box-template exception |
| Legend | 24 pt, regular, no frame/background |
| Axis/tick strokes | 2.2/2.0 pt |
| Palette | `#3B6EA8`, `#C44E52`, `#4C9A6A`, `#D6A23A`, `#6A5A8C` |
| Export | PNG 1800 px wide, vector PDF, editable OPJU |
| Scale correction | `laysetfont option:=page;` before final text styling |

## Example 1: time course with 95% CI

![Origin time course with confidence intervals](../assets/examples/fig01_line_ci_fmri.png)

**Purpose.** Show two mean temporal responses with uncertainty while keeping the
primary trend visually dominant.

| Parameter family | Setting |
|---|---|
| Source | `fmri.csv`; events `stim` and `cue` |
| Derived worksheet data | mean, `n`, SD, 95% CI width, lower, upper per time point |
| Visible Origin objects | two fill-between bands and two mean lines |
| Main line | 3.8 pt |
| CI fill | series color, 85% transparency; boundaries visually suppressed |
| Axis range | x −0.5–18.5, step 2.5; y −0.12–0.29, step 0.05 |
| Legend | Stimulus, Cue; frameless, in top whitespace |

**Range logic.** The x range covers every sampled time point with half-step edge
space. The y range covers complete confidence bands and preserves zero as a
meaningful reference without forcing symmetry.

**Key lesson.** A CI band must remain subordinate. Thick band edges create four
extra curves and obscure the two quantities the reader should follow.

## Example 2: grouped scatter, fit, and CI

![Origin grouped scatter with fit](../assets/examples/fig02_grouped_scatter_iris.png)

**Purpose.** Show species-level structure and a declared pooled linear
relationship without hiding individual observations.

| Parameter family | Setting |
|---|---|
| Source | `iris.csv` |
| Derived worksheet data | pooled fit x/y, 95% mean-fit interval, Pearson `r` |
| Visible Origin objects | three scatter plots, one CI band, one fit line, one annotation |
| Markers | 10.5 pt circles; blue/red/green |
| Fit | 3.2 pt dark gray; pale confidence band |
| Statistic | `r = 0.87`, 22 pt bold |
| Axis range | x 4.2–8.05, step 0.5; y 0.6–8.1, step 1.0 |
| Legend | lower-right whitespace; order follows groups then fit |

**Range logic.** Bounds include all observations and the fit interval with small
padding. Zero is not forced because it is outside the scientifically relevant
morphological range and would waste most of the panel.

**Key lesson.** Enlarging the legend after placing it caused overlap, then moving
it using the wrong coordinate system pushed it off-canvas. Finalize text and
entries before positioning, and inspect the exported panel.

**Scientific caution.** A pooled fit is a methodological choice. Do not infer or
substitute species-specific fits without confirmation.

## Example 3: grouped means with SEM

![Origin grouped bar chart with SEM](../assets/examples/fig03_bar_sem_tips.png)

**Purpose.** Compare group means across four ordered categories with explicit
uncertainty.

| Parameter family | Setting |
|---|---|
| Source | `tips.csv`; day × sex groups |
| Derived worksheet data | mean, SEM, `n`, explicit x offsets |
| Visible Origin objects | eight columns and eight error bars |
| Colors | blue and gold to avoid relying on red/green contrast |
| Bar structure | x offsets ±0.22; template gap `-vg 58` |
| Border/error strokes | 1.8/2.0 pt |
| Axis range | x 0.45–4.55; y 0–3.8, step 0.5 |
| Category labels | Thu, Fri, Sat, Sun |

**Range logic.** The magnitude-encoding bars start at zero. The upper limit clears
the tallest mean plus SEM and leaves modest headroom. Category bounds preserve
balanced left/right margins.

**Key lesson.** Attractive bars depend on the relationship among explicit group
offsets, bar width, category interval, and group gap. Changing only one often
produces skinny bars or merged groups.

**Scientific caution.** The figure must state that error bars are SEM and retain
the exact `n`; SEM must not be guessed from a column named only “error”.

## Example 4: box plot with raw data

![Origin box plot with raw observations](../assets/examples/fig04_box_raw_penguins.png)

**Purpose.** Show distribution summaries and the observations behind them.

| Parameter family | Setting |
|---|---|
| Source | non-missing `species` and `body_mass_g` from `penguins.csv` |
| Origin calculation | quartiles/whiskers calculated by the native Box Overlap template |
| Visible Origin objects | three boxes plus raw points |
| Box/point styling | 2.0 pt box strokes, 5.2 pt raw symbols, `-vg 38` |
| Category labels | 28 pt regular because this template exported them smaller |
| Axis range | y 2500–6500 g as provided by the verified template/result |
| Legend | omitted because x labels directly identify groups |

**Range logic.** The range contains observations and whiskers with useful
headroom. A zero baseline is unnecessary because position and quartiles, not box
length from zero, encode the data.

**Key lesson.** A general font pass did not fully override this template's label
objects. Category labels and the y-axis title required a second explicit pass;
the title used Origin rich text to enforce Arial bold.

**Scientific caution.** State the whisker/outlier convention if it differs from
the template default. Raw observations reduce ambiguity but do not replace that
definition.

## Example 5: native matrix heatmap

![Origin matrix heatmap](../assets/examples/fig05_heatmap_flights.png)

**Purpose.** Reveal seasonal and longitudinal passenger patterns with one cell
per source value.

| Parameter family | Setting |
|---|---|
| Source | `flights.csv`, pivoted month × year |
| Origin data object | native matrix with x/y map 1–12 |
| Visible Origin object | native heatmap plus color scale |
| Palette | Viridis, explicitly flipped to low purple → high yellow |
| Levels | major levels 100, 200, …, 700 with one minor subdivision |
| Axes | x/y 0.5–12.5; chronological year and month labels |
| Color-scale labels | 26 pt on the comparison master |

**Range logic.** Half-cell bounds center each of the 12 rows and 12 columns on
integer positions. The z scale covers the observed domain with readable levels.
Use common fixed z limits when comparing multiple heatmaps.

**Key lesson.** The initial palette direction was visually and semantically
reversed. Editing a few color slots caused black bins because the number of
actual bins exceeded the assigned colors, and editing the scale alone did not
reliably recolor the matrix. Flipping the linked plot palette and updating the
scale solved both matrix and legend consistently.

**Scientific caution.** Verify cell orientation and labels against known source
cells. A beautiful transposed or reversed heatmap is still incorrect.

## Example 6: histogram outlines with KDE

![Origin species distributions](../assets/examples/fig06_hist_kde_penguins.png)

**Purpose.** Compare three distributions while retaining both binned and smooth
representations.

| Parameter family | Setting |
|---|---|
| Source | non-missing `flipper_length_mm` by species from `penguins.csv` |
| Derived worksheet data | density-normalized step coordinates and Gaussian KDE grid/density |
| Visible Origin objects | three histogram outlines and three KDE curves |
| Histogram/KDE strokes | 1.8/4.2 pt |
| Axis range | x 170–233 mm, step 10; y 0–0.085, step 0.01 |
| Legend | KDE entries only, frameless |

**Range logic.** The earlier broad range near 160–250 left too much empty space.
The final bounds contain all bins and KDE tails while allowing the curves to use
the panel. The density axis starts at zero.

**Key lesson.** Axis range is part of visual weight. Excess whitespace made the
same lines and fonts look weaker; tightening the range improved the figure
without dishonest truncation.

**Scientific caution.** Bin edges and KDE bandwidth affect interpretation. Store
both, do not silently optimize them for a prettier shape, and avoid implying the
KDE is an additional measurement.

## Gallery overview

![Six Origin-native scientific figures](../assets/examples/origin_gallery_overview.png)

Use the overview to assess consistency across the set. Use individual panels and
same-size pairwise comparisons for typography, stroke, spacing, and legend QA.

## Python versus Origin overview

![Python and Origin six-figure comparison](../assets/examples/python_vs_origin_six_comparison.png)

This overview is assembled from the six latest equal-size comparisons. Figure 5
uses the corrected low-purple/high-yellow mapping, and Figure 6 uses the tightened
distribution range. Use the full-resolution file for detailed review.
