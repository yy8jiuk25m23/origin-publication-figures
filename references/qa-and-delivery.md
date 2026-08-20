# QA and delivery

## Pre-render scientific gate

- The question/claim and intended reader are stated.
- Every source column has a role.
- Units, categories, order, missing values, and replicate level are known.
- Error bars/intervals are defined; `n` is retained.
- Fits, smoothing, normalization, aggregation, and exclusions are explicit.
- The source is immutable and provenance is recorded.
- Any reference image is treated as a visual brief, not a data source.

## Origin object gate

- The workbook contains source and visible derived values.
- Long names and units are meaningful.
- Every visible scientific mark is an Origin plot/graph object.
- Plot order is correct; bands/fills do not obscure primary data.
- Axis scale type, direction, From/To, increment, and rescale mode are correct.
- Category order and heatmap matrix orientation are correct.
- Color scale direction and levels agree with matrix values.
- OPJU reopens with editable plots and valid data links.

## Visual gate at final size

Inspect the actual final physical width, not only a zoomed screenshot:

- text is legible and uses one intentional hierarchy;
- axis titles/panel letters are bold where intended; ticks/legend are not
  accidentally bold;
- no clipped glyphs, units, error bars, symbols, annotations, or legends;
- main lines remain stronger than axes and interval boundaries;
- markers remain separable without hiding distributions or fits;
- bars/boxes have balanced width and group gaps;
- tick count supports scanning without crowding;
- axis range wastes little space but does not clip evidence;
- legend is ordered, frameless unless needed, and does not cover data;
- colors are semantically correct and remain distinguishable in grayscale or a
  color-vision simulation;
- multi-panel alignment, panel letters, and whitespace are consistent.

## Pairwise reference gate

When matching a Python/reference panel:

1. render both into identical target boxes;
2. preserve aspect ratio with contain scaling;
3. do not crop away labels or stretch the plot;
4. compare content, page geometry, typography, strokes, marks, legend, and color
   as separate parameter families;
5. record remaining differences and whether they are intentional Origin
   semantics, template constraints, or unresolved defects.

Run [`scripts/make_pairwise_comparison.py`](../scripts/make_pairwise_comparison.py)
when its input layout matches the task, or adapt it while preserving equal boxes.

## Artifact gate

Required default bundle:

| Artifact | Purpose | Minimum check |
|---|---|---|
| OPJU | Editable Origin source | Non-empty, reopens, data links valid |
| PDF | Vector publication/assembly | Opens, text/lines visible, page size correct |
| PNG | Review preview | Expected dimensions, current timestamp |
| Manifest | Provenance and settings | Source, renderer, calculations, outputs |
| Pairwise QA | Reference comparison | Equal boxes, no distortion |

Add TIFF according to the target journal's DPI and physical dimensions. RGB is
often appropriate for online color figures, but the exact journal instruction
wins.

Run [`scripts/validate_bundle.py`](../scripts/validate_bundle.py) on a delivery
folder. It checks structure and image metadata; it cannot certify scientific
meaning or visual quality.

## Completion report

Report the figure name, scientific encoding, source path, declared calculations,
Origin version/route, key final-size settings, and paths to all artifacts. State
which visual checks were performed and any limitation. Do not say “identical”
when the comparison only establishes that the figures are close.

