# Sources and provenance

## Primary project evidence

The recommendations in this skill primarily come from the six-figure OriginPro
implementation and repeated Python-versus-Origin visual comparisons in this
project. The example renderer, images, OPJU/PDF/PNG outputs, public-data manifest,
and observed failures are the empirical basis for the numeric master settings
and troubleshooting advice.

The five source datasets are public examples from the Seaborn data repository:

- `fmri.csv`
- `iris.csv`
- `tips.csv`
- `penguins.csv`
- `flights.csv`

The figures are demonstrations, not new scientific analyses and not evidence for
claims beyond the sample datasets.

## Referenced open-source projects

- [codex-origin-plot](https://github.com/guoleizhen717/codex-origin-plot/tree/master)
  demonstrates a compact Codex skill using Windows COM automation, Origin graph
  creation, and export fallbacks. Its statement that OPJU cannot be saved is
  treated as an implementation/version-specific historical limitation; the
  current Origin `originpro` API and this project both successfully use
  `op.save(path)`.
- [EditaPlot](https://github.com/hang-jin/editaplot) contributes a stronger
  workflow model: inspect data, classify column roles, confirm scientific
  purpose, freeze a render plan, run a real Origin smoke test, render in an
  isolated instance, deliver OPJU/PNG/PDF/TIFF, and verify objects and artifacts.

No source code from these repositories is copied into this skill. Their workflow
ideas are summarized with attribution and combined with this project's route.

## Origin official documentation

- [`laysetfont`](https://docs.originlab.com/x-function/ref/laysetfont): fixes
  display scaling at factor 1 for a layer/page.
- [Exact export size and resolution](https://docs.originlab.com/quick-help/set-expgraph-size-resolution/):
  recommends fixing scale factors, setting page size, fitting layers, and
  exporting at 100% page size.
- [`originpro` Python overview](https://docs.originlab.com/python/): supports
  external Python for data transfer, processing, and graph creation in Origin.
- [`GPage.save_fig`](https://docs.originlab.com/originpro/classoriginpro_1_1graph_1_1GPage.html):
  documents graph export and pixel-width control.
- [`originpro.project.save`](https://docs.originlab.com/originpro/namespaceoriginpro_1_1project.html):
  documents `op.save('...opju')`.
- [`Layer.CMap`](https://docs.originlab.com/labtalk/ref/layer-cmap-obj/): documents
  `layer.cmap.flippal` and colormap operations.
- [Axis display range](https://docs.originlab.com/origin-help/axis-displayrange-control/):
  documents From/To, rescale margins, and fixed rescaling.
- [Graph export concepts](https://docs.originlab.com/origin-help/expgraph-to-image/):
  distinguishes raster and vector formats.

## Journal and figure-design references

- [Nature research figure guide](https://research-figure-guide.nature.com/figures/building-and-exporting-figure-panels/):
  current guidance on 89/183 mm widths, final-size 5–7 pt text, standard fonts,
  editable text, accessibility, and efficient panel layout.
- [Nature initial-submission guidance](https://www.nature.com/nature/for-authors/initial-submission):
  includes 90/180 mm preparation, 300 dpi or higher raster guidance, standard
  typefaces, accessible colors, editable vector files, and statistical reporting.
- [Nature formatting guide](https://www.nature.com/nature/for-authors/formatting-guide):
  covers sentence-case labels, units, standard figure dimensions, and scale bars.

Journal requirements change. Verify the exact target journal and submission
stage at the time of delivery; never treat the example master values as a
substitute for current author instructions.

## Trae-CN compatibility references

- [TRAE official community Rules FAQ](https://forum.trae.cn/t/topic/52) documents
  local rules, priority, naming, and size/truncation concerns.
- The common Trae-CN `SKILL.md` installation root `~/.trae-cn/skills/` is also
  documented by current cross-agent installers. Because Trae releases evolve,
  verify discovery behavior in the installed build and retain project-rule
  fallback instructions.

Last web verification for these links: 2026-08-20.

