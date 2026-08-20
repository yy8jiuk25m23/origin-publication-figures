---
name: origin-publication-figures
description: Create, revise, audit, and deliver publication-grade scientific figures natively in Origin/OriginPro through Python originpro or Windows automation, with editable OPJU, vector/raster exports, final-size typography, axis-range reasoning, reference-image comparison, and visual QA. Use for Origin科研绘图、论文作图、Origin自动化、OPJU交付、Python图转Origin、期刊要求Origin重画、字体线宽图例坐标轴优化、热图配色修正，以及审查Origin图是否达到投稿质量。
---

# Origin Publication Figures

Use this skill to make the **final scientific figure in Origin**, not to make a
Python picture and merely imitate it. Python may inspect data, calculate
explicit derived columns, drive Origin, and assemble QA comparisons. Every
visible data mark in the delivered scientific panel must remain an editable
Origin plot or graph object, and the editable OPJU is a required deliverable.

## Non-negotiable contract

1. Preserve scientific meaning. Never invent data, silently remove outliers,
   infer error definitions, fit a model, smooth a curve, reverse an axis, or
   change a colormap direction without an explicit scientific or visual reason.
2. Inspect every column before plotting. Classify it as drawn evidence, visible
   support, calculation/validation only, retained but not drawn, or uncertain.
3. Keep the source immutable. Store copied raw data and every derived series
   used by the figure in the Origin workbook with clear long names and units.
4. Render the final panel natively in Origin. A Python rendering is a visual
   reference or QA target only, never proof that the Origin figure is complete.
5. Deliver at least `OPJU + PDF + PNG`. Add TIFF at the journal's requested
   physical size and resolution. Do not report success from a PNG alone.
6. Verify at final publication size and through a same-size pairwise comparison.
   A six-panel contact sheet is useful for overview, but cannot establish font,
   stroke, spacing, or legend equivalence.

## Route every request

### 1. Establish the figure contract

Before rendering, identify:

- the scientific claim or descriptive purpose;
- source file, sample/replicate meaning, units, missing values, and group order;
- visible marks and explicit calculations, including error bars or confidence
  intervals;
- required Origin version, operating system, final width/height, output formats,
  target journal, and whether a reference image is only a style brief;
- uncertainties that could change scientific meaning.

Ask only for genuinely blocking ambiguities. Exact user choices override visual
suggestions, but never override data integrity.

### 2. Inspect the environment without changing it

Origin automation requires a local Windows desktop session and a compatible
Origin/OriginPro installation. Prefer the high-level `originpro` package. Use
direct COM/LabTalk only where the high-level API lacks a verified property.

Run a minimal smoke test before a long batch: start a dedicated Origin instance,
create one workbook and graph, export a small PNG, save a temporary OPJU, verify
both files, then close only the instance owned by the task. Environment discovery
alone is not a successful live connection.

Read [references/origin-automation.md](references/origin-automation.md) when
implementing or debugging the Origin bridge.

### 3. Plan at the final physical size

Determine the publication width before choosing fonts or strokes. Work in one
of two modes:

- **Journal-final mode:** set the Origin page near the requested physical size
  and use the journal's final-size typography directly.
- **Large-master mode:** use a larger editable page and calculate the expected
  reduction factor. Nominal master sizes must be divided by that factor at final
  placement.

Always run `laysetfont option:=page;` before final typography. This fixes the
Origin layer text scale factor at 1 and prevents template or layer resizing from
silently shrinking nominal point sizes.

For the validated 1800×1377 example master in this skill, the working values are:

| Element | Validated master value |
|---|---:|
| Axis titles | 30 pt, bold |
| Tick/category labels | 24 pt, regular; 28 pt for dense template exceptions |
| Legend | 24 pt, regular, frameless |
| Statistics annotation | 22 pt, bold |
| Axis spine | 2.2 pt |
| Tick stroke | 2.0 pt |
| Main data line | 3.2–4.2 pt |
| Secondary/error/histogram line | 1.8–2.0 pt |
| Marker size | 5.2–10.5 pt by density |

These are **master values, not universal submission values**. After reduction,
target the exact journal rules. For example, current flagship Nature guidance
uses approximately 89/90 mm and 183/180 mm widths and asks for 5–7 pt text at
final size. Read [references/design-and-sizing.md](references/design-and-sizing.md)
for formulas, hierarchy, proportions, palettes, and axis-range decisions.

### 4. Build editable data and plots

Use structured dataframe/matrix APIs to populate Origin. Keep calculations
auditable:

- confidence bands: mean, `n`, SD/SE, interval width, lower, and upper columns;
- fits: source x/y, fit x/y, interval columns, method and statistic;
- grouped summaries: mean, error value, and `n` per group;
- KDE: grid and density columns, with kernel/bandwidth provenance;
- heatmaps: source matrix, row/column order, z levels, and palette direction.

Create plots with Origin templates only after checking their behavior in the
installed version. Reset inherited fonts, scaling, axes, plot order, legend, and
color mapping after adding data. Broad compatibility fallbacks may be used for
optional properties, but required styling failures must be logged and must fail
QA rather than disappear inside an empty `except`.

### 5. Apply the visual hierarchy

Use one standard sans-serif family, normally Arial or Helvetica. Bold axis
titles and panel letters; keep tick labels and legends regular. Use bold for a
short statistical annotation only when it is part of the reading hierarchy.
Avoid plot titles inside manuscript panels unless the journal or user requires
them; panel letters and the figure legend usually carry that role more cleanly.

Use a restrained, color-accessible palette with semantic consistency across
panels. Do not rely on red versus green alone. Use fill transparency to keep
confidence regions subordinate. Remove decorative frames, grids, and legend
boxes unless they encode information.

Treat marker, line, bar, box, whitespace, and legend proportions as a system.
Increasing only the font creates collisions; increasing only line width makes
the plot heavy. Rebalance the complete panel after every major size change.

### 6. Set meaningful axis ranges

Choose ranges from the scientific encoding, not from cosmetic preference:

- bars whose length encodes magnitude normally start at zero;
- scatter/line axes usually use about 3–7% padding beyond the complete visible
  evidence, including confidence intervals and error bars;
- symmetric effects/residuals use a symmetric range around zero when that makes
  comparison honest;
- distributions should trim empty tails but never clip bins, KDE tails, or
  observations;
- heatmaps use meaningful z bounds and a verified low-to-high palette direction;
- logarithmic scales require positive data and explicit interpretation.

Choose readable major steps with roughly 4–8 labeled ticks per continuous axis.
After setting manual ranges, fix or lock rescaling so later plot additions do not
silently reset them.

### 7. Export, compare, and iterate

Export a PNG preview at a stable pixel width, a vector PDF, the editable OPJU,
and journal-specific TIFF if required. Keep page ratio at 100% when exact page
size is the contract. Verify files exist and are non-empty.

For a reference image, create a pairwise canvas with identical panel boxes and
`contain` scaling. Do not stretch either image. Inspect at both screen scale and
final print size in this order:

1. scientific content and clipping;
2. page/layer proportions and whitespace;
3. text size, weight, family, and hierarchy;
4. axes, ticks, data lines, error bars, and symbols;
5. bar/box widths and group gaps;
6. legend size, sample length, spacing, order, and occlusion;
7. palette direction, accessibility, and grayscale distinction.

Change one parameter family per iteration and re-export. Read
[references/pitfalls-and-fixes.md](references/pitfalls-and-fixes.md) before
debugging visual mismatches.

### 8. Complete the delivery record

Provide:

- source-data path and hash or immutable-copy record;
- data-role and calculation notes;
- Origin version, template, renderer, and key style settings;
- output paths for OPJU, PDF, PNG, and optional TIFF;
- an object/readback or manifest record;
- pairwise comparison and a short visual QA result;
- unresolved limitations, without overstating equivalence.

Use [references/qa-and-delivery.md](references/qa-and-delivery.md) as the final
gate. The task is complete only when required artifacts and visual inspection
both pass.

## Worked examples

This skill contains six Origin-native examples based on public datasets:

1. Time course with 95% confidence intervals.
2. Species-grouped scatter with pooled fit and confidence band.
3. Grouped mean bars with SEM.
4. Box plot with raw observations.
5. Native matrix heatmap with a verified palette direction.
6. Species histograms with explicit KDE columns.

Read [references/six-worked-examples.md](references/six-worked-examples.md) for
the final images, categorized parameters, range logic, implementation notes,
and example-specific traps. Reuse the principles and inspect the scripts; do
not blindly paste every constant into a different page size or dataset.

## Reference map

- [Design and sizing](references/design-and-sizing.md): final-size formulas,
  typography, strokes, bars, markers, legends, axes, color, and layout.
- [Origin automation](references/origin-automation.md): architecture,
  `originpro`, LabTalk, templates, OPJU, and editable derived columns.
- [Pitfalls and fixes](references/pitfalls-and-fixes.md): failures observed in
  this project, causes, diagnosis, and remedies.
- [Six worked examples](references/six-worked-examples.md): individual example
  cards and final effects.
- [QA and delivery](references/qa-and-delivery.md): preflight, visual review,
  artifact contract, and acceptance checklist.
- [Agent compatibility](references/agent-compatibility.md): Codex, Trae-CN,
  and generic `SKILL.md` installation and invocation.
- [Sources](references/sources.md): project provenance and external references.

