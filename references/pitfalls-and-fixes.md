# Pitfalls and fixes

## 1. Nominal fonts export much smaller

**Symptom:** Origin reports large point sizes, but the PNG/PDF text is visibly
smaller than a Python reference or unreadable in a paper.

**Cause:** the layer or template is scaling elements with the layer frame. Merged
or resized layers can turn the displayed size into a fraction of the nominal
setting.

**Fix:** activate the graph, run `laysetfont option:=page;`, set page/layer
geometry, then reapply fonts and inspect at final physical size. In this project,
30 pt bold axis titles and 24 pt regular ticks/legends were needed on the large
1800×1377 comparison master.

**Why it matters:** numeric configuration is not visual evidence. A journal sees
the exported and placed figure, not the property value in the script.

## 2. A contact sheet conceals mismatch

**Symptom:** a 2×3 overview looks close, but individual Origin panels still have
smaller text, thinner lines, or different plot proportions.

**Cause:** each source image is rescaled differently inside the overview. The
viewer compares content, not equal geometry.

**Fix:** generate one Python-versus-Origin image per figure using equal panel
boxes, `contain` scaling, and no stretching. Label the two sides outside the
scientific panel. Compare at 100% and at intended print width.

## 3. Font size was increased without rebalancing the panel

**Symptom:** text is finally readable, but legends cover data, axis titles feel
crowded, or labels clip.

**Cause:** typography, plot rectangle, legend coordinates, margins, and marker
sizes form one layout system.

**Fix:** after a font change, re-check page margin, layer rectangle, legend,
annotations, line samples, and category labels. Increase related elements as a
family, not one property at a time.

## 4. Bold hierarchy is inconsistent

**Symptom:** Origin looks weaker than the reference even when sizes are close, or
everything looks heavy after using bold globally.

**Cause:** some template objects ignore a simple `fontbold` property; other
objects inherit bold. Visual hierarchy was not assigned by role.

**Fix:** axis titles and panel letters bold; ticks and legends regular; short
statistics selectively bold. Use named text objects or Origin rich-text escapes
when a template ignores simple properties, then inspect the export.

## 5. A template retains the wrong font

**Symptom:** category labels or a color scale remain serif while the rest is
Arial.

**Cause:** box, heatmap, or custom-axis templates can own separate label objects
or recreate labels after the general style pass.

**Fix:** reset the specific axis labels/color scale after plotting and after
custom category strings. Query or inspect the actual object. For stubborn axis
titles, assign explicit rich text such as an Arial bold title.

## 6. Title objects are unreliable

**Symptom:** `TITLE` is missing, duplicated, clipped, or outside the page.

**Cause:** templates differ in whether they contain a title; LabTalk label
commands attach to different coordinate systems.

**Fix:** manuscript panels normally omit in-panel titles and use panel letters
plus captions. When a title is required, create a uniquely named page- or
layer-attached object, choose one coordinate system, and verify export bounds.

## 7. Legend coordinates move unpredictably

**Symptom:** a legend that looked acceptable becomes clipped or covers the fit
after font enlargement.

**Cause:** `label -d`, `label -p`, and label `left/top` do not share units.

**Fix:** do not mix coordinate systems. Position the named legend only after its
final font and entries are set. Inspect line-sample length, row spacing, page
boundary, and data occlusion.

## 8. Heatmap palette is reversed

**Symptom:** low values are yellow and high values purple when the intended
Viridis direction is low purple to high yellow, or matrix cells disagree with
the color scale.

**Cause:** a template's colormap direction can be opposite to the requested
semantic mapping.

**Failed attempts observed:**

- assigning only seven colors while minor levels created thirteen bins left
  unassigned bins black;
- passing raw hexadecimal integers instead of Origin OColor values produced
  black colors;
- changing only color-scale swatches did not reliably update the matrix fill.

**Fix:** keep the palette linked and flip the plot mapping itself:

```python
layer.obj.SetNumProp(plot._format_property("cmap.flippal"), 1)
layer.obj.DoMethod(plot._format_property("cmap.updateScale"), "")
```

Then inspect known low and high cells against the displayed scale. If custom
colors are truly needed, use Origin's color conversion such as `op.ocolor(...)`
and assign every level.

## 9. Histogram range contains excessive empty space

**Symptom:** distributions occupy a small center region and labels/lines look
weaker than they are.

**Cause:** an automatic or copied range is much wider than the observed bins and
KDE support.

**Fix:** compute bounds from observations, bin edges, and curve support; round to
readable ticks; retain complete tails. In the penguin example, tightening x from
about 160–250 to 170–233 and y to 0–0.085 materially improved the composition.

## 10. Bars or boxes look too thin

**Symptom:** too much white space between categories and weak visual mass.

**Cause:** plot width, group offsets, category interval, and template gap values
are mismatched.

**Fix:** inspect all four. Target about 55–75% occupied width per category; keep
within-group gaps smaller than between-group gaps. Re-check error-cap width and
raw-point visibility.

## 11. Python silently becomes the renderer

**Symptom:** the delivered OPJU contains data or an inserted image, but not
editable native curves, bars, bands, or heatmap cells.

**Cause:** Python's rendering path was easier, so Origin became a container.

**Fix:** Python may calculate columns and build QA images only. Construct visible
marks with Origin plot objects, and inspect the OPJU workbook/graph structure.

## 12. A derived curve exists but is not reproducible

**Symptom:** a fit, CI, SEM, or KDE is visible but its method, `n`, or values are
missing from the project.

**Cause:** calculations occurred transiently in Python.

**Fix:** write every visible derived series and supporting quantities into the
Origin worksheet. Record formula/method, confidence level, bandwidth/model, and
replicate definition in notes or the manifest.

## 13. Automatic rescaling undoes a deliberate range

**Symptom:** adding a plot or reopening the project changes From/To values.

**Cause:** the axis remains in an automatic rescale mode.

**Fix:** add all plot elements, rescale once, set the deliberate range, then fix
the rescale setting. Reopen the OPJU and verify readback.

## 14. Export success is inferred from an API return

**Symptom:** code reports success but PDF/PNG/OPJU is missing, empty, or stale.

**Cause:** Origin export operations can fail silently or preserve old settings.

**Fix:** verify path, modification time, size, image dimensions, and PDF
readability. For required artifacts, retry with a documented export route or
stop with the failing stage. Never deliver stale files from a previous run.

## 15. Version-tolerant code hides important failures

**Symptom:** no exception is shown, but a required palette, font, axis, or legend
setting never applied.

**Cause:** broad empty `try/except` blocks were used around all styling.

**Fix:** distinguish required, important, and optional properties. Log property
name, template, Origin version, and fallback. Required failures block completion.

## 16. Journal numbers are copied without understanding scale

**Symptom:** 5–7 pt is set on a large master and becomes tiny, or 30 pt is used in
final 90 mm artwork and becomes oversized.

**Cause:** final-size rules and working-master values were confused.

**Fix:** apply the reduction formula in `design-and-sizing.md`, export at the
actual physical width, and inspect at 100%. Journal rules are final-size rules.

