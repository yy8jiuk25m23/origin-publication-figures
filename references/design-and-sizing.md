# Design and sizing

## Start from the printed panel, not the monitor

A figure can look excellent at 1800 pixels and become unreadable after insertion
into a manuscript. Decide the target width first. Common examples are a single
column near 89–90 mm and a double column near 180–183 mm, but the exact journal
instructions always win.

Let:

- `Wm` be the master page width;
- `Wf` be the final placed width;
- `s = Wf / Wm` be the linear reduction factor.

Then a master font or stroke becomes:

`final value = master value × s`

Conversely:

`required master value = desired final value / s`

Example: a 180 mm master reduced to 90 mm has `s = 0.5`. A 14 pt master label
becomes 7 pt. A 30 pt label becomes 15 pt and is too large for a Nature-style
single-column figure even though it was appropriate for the large on-screen
comparison used during this project. Always distinguish **comparison master**
from **journal-final export**.

## Origin's scale factor must be fixed first

Origin templates may scale text and line elements with the layer frame. A label
showing “24 pt” in code can export much smaller after layer resizing or graph
merging. Run this before final font and line settings:

```labtalk
laysetfont option:=page;
```

Then set page dimensions, fit layers to page with a modest margin, reapply font
sizes, and export at 100% page size. If page geometry changes later, repeat the
final-size audit.

## Typographic hierarchy

Use a small number of roles and apply them consistently:

| Role | Weight | Relative size | Notes |
|---|---|---:|---|
| Panel letter | Bold | 1.10–1.25× body | Aligned to the panel, not floating |
| Axis title | Bold | 1.10–1.25× tick | Include units; sentence case |
| Tick/category label | Regular | 1.00× | Must survive final reduction |
| Legend | Regular | 0.95–1.05× tick | Do not let it become a second title |
| Short statistic | Bold or regular | 0.90–1.00× tick | Use one hierarchy consistently |
| In-panel title | Usually omitted | At most axis-title size | Prefer captions/panel letters |

Use Arial or Helvetica throughout unless discipline notation requires a symbol
or monospaced font. Avoid colored text. Use italic for variables only when the
discipline requires it. Do not bold every label: selective bolding creates the
reading order; universal bolding merely increases visual noise.

For the 1800×1377 comparison master validated here, axis titles 30 pt and tick
labels/legends 24 pt produced legibility comparable to the Python references.
Some Origin templates needed 28 pt category labels because inherited template
scaling remained visually smaller. Treat this as a diagnosed exception, not a
default.

## Stroke hierarchy

At a given master size, use a visible but ordered progression:

- axes: enough to define the frame, lighter than the primary curve;
- tick marks: similar to or slightly lighter than axes;
- primary curve/KDE/fit: strongest stroke;
- secondary boundaries, bars, boxes, error bars: medium stroke;
- confidence-band boundaries: hidden or extremely light when fill carries the
  interval.

Validated comparison-master values were 2.2 pt axes, 2.0 pt ticks, 3.2–4.2 pt
main lines, and 1.8–2.0 pt secondary/error lines. For journal-final artwork,
scale these to the final page and respect the journal's minimum line rule. A line
that becomes thinner than roughly 0.5 pt after reduction is at risk in print;
very thick axes compete with data and make a compact panel feel cramped.

## Markers and density

Marker size depends on sample count and overlap:

- sparse scatter: larger symbols, typically 7–11 pt in this master;
- dense raw-data overlays: 4–6 pt, with controlled jitter and optional
  transparency;
- use fill plus a thin contrasting edge only when overlap or print reproduction
  needs it;
- never let markers obscure confidence bands, medians, or fitted lines.

Judge the symbol in the exported panel, not from the numeric size alone. Origin
templates may interpret symbol dimensions differently across plot types.

## Bars, boxes, and group gaps

Bars should carry area without becoming blocks. A useful visual target is:

- total occupied bar width per category around 55–75% of the category interval;
- a small internal gap between grouped bars;
- a larger gap between category groups;
- error caps clearly wider than the error stroke but narrower than the bar.

If bars look skinny, first inspect category spacing, group offsets, layer width,
and Origin's gap control; do not enlarge the entire graph blindly. In this
project, grouped bars used explicit ±0.22 category offsets and `-vg 58`, while
the box/raw-data example used `-vg 38`. These values are template-specific.

For box plots, preserve enough width to see quartiles while leaving raw points
visible around the box. The median line should be clear. The point jitter must
not imply a continuous x variable.

## Legends

A strong legend is quiet and easy to scan:

- use long names from the worksheet rather than hard-coded ambiguous codes;
- order entries in the same order as plot layers or the scientific narrative;
- remove frame and opaque background unless the legend overlaps data;
- keep line samples long enough to show dash/marker style;
- maintain even row spacing and align text;
- place in genuine whitespace, or outside the axes only if the page has room;
- after any font increase, re-check clipping and overlap.

Origin label positions can use different coordinate systems. Do not copy a
number from one API to another. Use one positioning method per object and verify
the exported result.

## Axis-range decisions

### Continuous scatter and line plots

1. Compute the minimum and maximum of every visible element, not only raw points.
2. Add about 3–7% of the visible span as padding.
3. Round outward to a readable major step.
4. Keep roughly 4–8 major labels.
5. Preserve meaningful reference values such as zero when scientifically useful.

Confidence bands and error bars are part of the visible range. A “tight” range
that clips them is wrong.

### Bars

Use a zero baseline when bar length encodes magnitude. The upper bound should
clear the tallest error bar plus room for annotations, usually 5–12% of the data
span. Broken axes require exceptional justification and explicit marking.

### Distributions

Base x bounds on observations, histogram edges, and KDE support. Trim large empty
regions, but retain complete tails. Set density/count y bounds according to the
actual normalization and leave a small headroom above the maximum.

### Symmetric effect plots

When positive and negative effects are compared against zero, choose symmetric
bounds around zero if it improves honest comparison. Do not force symmetry for
strictly positive measurements.

### Heatmaps

Choose sequential colors for ordered magnitude, diverging colors only around a
meaningful midpoint, and categorical colors only for classes. Verify both the
matrix cells and color scale show low and high values in the intended direction.
Avoid rainbow scales. Use fixed z bounds when panels must be comparable; use
data-driven bounds only when each panel is meant to stand alone.

## Layout and whitespace

Set a stable page aspect ratio. The data rectangle should usually occupy about
65–80% of the panel after labels and legend. Too much white space weakens the
data; too little clips labels and compresses ticks. Keep similar panels aligned,
but give heatmaps or long category labels the room they genuinely need.

For multi-panel figures, inspect each panel at its allocated final size. A panel
that looks balanced alone may become too dense after assembly. Align axes and
panel letters, use alphabetical panel order, and minimize unused gaps.

## Color system

The validated muted palette in this project is:

```text
blue    #3B6EA8
red     #C44E52
green   #4C9A6A
gold    #D6A23A
purple  #6A5A8C
```

Use it semantically, not mechanically. For two groups, blue/gold provides strong
separation. When red and green appear together, add marker or line-style cues
and run a color-vision/grayscale check. Confidence bands should be pale and
subordinate. Heatmaps should use a perceptually ordered sequential palette such
as Viridis with verified direction.

