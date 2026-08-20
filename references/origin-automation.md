# Origin automation architecture

## Preferred technical route

Use this separation of responsibilities:

1. Python reads immutable source data and performs declared numerical
   preparation with pandas/NumPy/SciPy.
2. Python writes raw and derived columns into Origin worksheets or matrices.
3. Origin creates every visible plot, axis, legend, annotation, fill, and color
   scale as native objects.
4. Origin saves an editable OPJU and exports PDF/PNG/TIFF.
5. Python verifies artifacts, builds comparison sheets, and records a manifest.

This satisfies the practical request “the journal requires Origin” while keeping
complex, reproducible calculations explicit. It does not satisfy that request if
Python renders a bitmap and the bitmap is inserted into an Origin page.

## API preference

Prefer `originpro` high-level objects:

```python
import originpro as op

op.new()
wks = op.new_sheet("w", lname="Raw and derived data")
wks.from_df(frame)
graph = op.new_graph(template="line", lname="Editable figure")
layer = graph[0]
plot = layer.add_plot(wks, "mean", "x", type="l")
graph.save_fig("figure.png", width=1800)
graph.save_fig("figure.pdf")
op.save("figure.opju")
```

Use LabTalk or the underlying graph object only for properties without a stable
high-level wrapper. Keep those commands localized and documented. Examples from
this project include fixed text scaling, template-specific gap controls, rich
text labels, and heatmap palette reversal.

## Startup and ownership

- Require Windows and a local compatible Origin/OriginPro installation.
- Start a dedicated Origin instance when possible. Do not attach blindly to a
  user's unrelated open project.
- Perform a real smoke test before a batch.
- Keep Origin visible when a user requests interactive inspection.
- Close only the automation-owned instance; preserve the user's session.

Do not modify Origin installation, registry, DCOM, firewall, or system Python as
a casual troubleshooting step.

## Worksheet contract

Every plotted column should have a descriptive long name and unit. Preserve:

- source observations or an immutable copy;
- group order and category mapping;
- sample size `n`;
- error definition and values;
- fitted or smoothed values with method metadata;
- confidence limits;
- matrix row/column labels and z mapping.

Prefer wide paired x/y columns when a template or plot type makes them easiest
to edit. Prefer long/tidy source copies for provenance. It is acceptable to keep
both in the same OPJU.

## Template discipline

Templates accelerate construction but carry hidden state. After adding data:

1. fix the page text scale;
2. set page/layer dimensions;
3. rescale and then set deliberate manual ranges;
4. reset fonts, sizes, weights, colors, axes, and ticks;
5. rebuild or update the legend from worksheet long names;
6. verify plot order, including confidence fills behind lines;
7. verify color scale direction and levels;
8. export and inspect.

Template names and supported properties vary by Origin version. A capability
check is more reliable than assuming a template exists.

## Origin units and coordinate systems

Origin does not use one unit system everywhere:

- line width may be stored in 1/500-point units in plot commands;
- `label -d` uses display/screen coordinates;
- `label -p` uses percentages relative to a layer frame;
- label `left` and `top` properties may use internal page units;
- graph export width is in pixels when passed to `save_fig`.

Never transfer raw position values between APIs. Name important objects, use a
single coordinate system for each, and verify after export.

## Required failures versus optional fallbacks

Compatibility code often needs `try/except`, but empty broad catches can produce
a plausible PNG with wrong scientific or visual properties. Classify settings:

- **required:** data mapping, axes, error meaning, scale type, palette direction,
  OPJU save, and requested exports. Failure stops delivery.
- **important:** typography, line widths, legend, category order, and annotation
  placement. Failure triggers an explicit warning and visual rework.
- **optional:** a cosmetic title or minor template feature. Failure may retain a
  documented default.

Record failed operations in the manifest or run log.

## OPJU and export

The current `originpro.project.save` API documents and supports saving OPJU with
`op.save(path)`. Older direct-COM recipes that report OPJU saving as impossible
describe a narrower implementation/version problem, not a universal limitation.

Export vector PDF for scalable line art and editable OPJU for Origin revision.
Export PNG for rapid visual QA. Add TIFF only at the requested physical size,
DPI, color mode, and compression. Verify existence and nonzero file size after
every export; a truthy automation return is not enough.

## Six-example implementation

The portable reference renderer is
[`scripts/origin_six_examples.py`](../scripts/origin_six_examples.py). It is a
worked implementation, not a universal engine. Adapt its architecture and
auditable worksheet design; recalculate parameters for each dataset and target
page.

