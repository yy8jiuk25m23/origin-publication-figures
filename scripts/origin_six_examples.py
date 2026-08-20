"""Render a six-panel scientific plot gallery natively in OriginPro.

Python is intentionally restricted to data preparation and numerical summaries.
All visible chart elements are created as Origin worksheet plots, then saved in
editable OPJU projects alongside preview PNG/PDF exports.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
from PIL import Image, ImageDraw, ImageFont, ImageOps
from scipy.stats import gaussian_kde, linregress, sem, t

import originpro as op


PALETTE = ("#3B6EA8", "#C44E52", "#4C9A6A", "#D6A23A", "#6A5A8C")
SKILL_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = SKILL_DIR / "assets" / "data"
OUT_DIR = Path.cwd() / "outputs" / "origin_gallery"


def _quote(value: str) -> str:
    return json.dumps(str(value), ensure_ascii=False)


def _new_sheet(frame: pd.DataFrame, name: str):
    sheet = op.new_sheet("w", lname=name)
    sheet.from_df(frame)
    for index, column in enumerate(frame.columns):
        try:
            sheet.set_label(index, str(column), "L")
        except Exception:
            pass
    return sheet


def _style_plot(plot: Any, color: str, line_width: float = 1.7, symbol_size: float = 5.0) -> None:
    plot.color = color
    try:
        # Origin stores line width in units of 1/500 point.
        plot.set_cmd(f"-w {int(round(line_width * 500))}")
    except Exception:
        pass
    try:
        plot.symbol_size = symbol_size
        plot.symbol_interior = 0
    except Exception:
        pass


def _style_layer(layer: Any, title: str, x_label: str, y_label: str, add_title: bool = True) -> None:
    layer.rescale()
    # Origin templates often scale text with the layer frame, which makes the
    # exported font smaller than its nominal point size. Fix the factor first.
    try:
        layer.lt_exec("laysetfont option:=page;")
    except Exception:
        pass
    for command in (
        f"label -xb {_quote(x_label)};",
        f"label -yl {_quote(y_label)};",
    ):
        try:
            layer.lt_exec(command)
        except Exception:
            pass
    # Origin templates use presentation-sized defaults. Reset the graph to a
    # compact paper scale after importing data and recreating the legend.
    try:
        layer.lt_exec(
            "xb.fsize=30;yl.fsize=30;xb.font=font(Arial);yl.font=font(Arial);"
            "layer.x.label.pt=24;layer.y.label.pt=24;"
            "layer.x.label.font=font(Arial);layer.y.label.font=font(Arial);"
            "layer.x.label.bold=0;layer.y.label.bold=0;"
            "layer.x.label.color=color(51,51,51);layer.y.label.color=color(51,51,51);"
            "layer.x.thickness=2.2;layer.y.thickness=2.2;"
            "layer.x.tickthickness=2;layer.y.tickthickness=2;"
            "legend.fsize=24;legend.font=font(Arial);legend.showframe=0;legend.background=0;"
            "legendupdate mode:=lname;"
        )
    except Exception:
        pass
    for name in ("XB", "YL"):
        try:
            axis_title = layer.label(name)
            if axis_title:
                axis_title.set_int("fsize", 30)
                axis_title.set_int("fontbold", 1)
        except Exception:
            pass
    if add_title:
        try:
            layer.remove_label("TITLE")
            layer.remove_label("FIGTITLE")
            layer.lt_exec(f"label -p 0 -14 -n FIGTITLE {title};")
            title_label = layer.label("FIGTITLE")
            if title_label:
                title_label.text = f"\\f:Arial(\\b({title}))"
                title_label.set_int("fsize", 30)
                title_label.set_int("fontbold", 1)
                title_label.set_int("showframe", 0)
            layer.lt_exec("FIGTITLE.font=font(Arial);FIGTITLE.color=color(34,34,34);")
        except Exception:
            pass


def _add_band(layer: Any, sheet: Any, x: str, lower: str, upper: str, color_index: int) -> None:
    """Add an editable Origin fill-between pair behind a subsequent mean/fit line."""
    top = layer.add_plot(sheet, upper, x, type="l")
    bottom = layer.add_plot(sheet, lower, x, type="l")
    for boundary in (top, bottom):
        _style_plot(boundary, "#D9D9D9", line_width=0.0, symbol_size=0)
    top.set_fill_area(above=color_index, type=9, below=color_index)
    try:
        top.transparency = 85
    except Exception:
        pass


def _set_legend(
    layer: Any,
    entries: list[tuple[int, str]],
    *,
    left: int | None = None,
    top: int | None = None,
) -> None:
    try:
        legend = layer.label("legend")
        if legend:
            legend.text = "\n".join(f"\\l({index}) {label}" for index, label in entries)
            legend.set_int("fsize", 24)
            legend.set_int("showframe", 0)
            if left is not None:
                legend.set_int("left", left)
            if top is not None:
                legend.set_int("top", top)
    except Exception:
        pass


def _set_long_name(sheet: Any, frame: pd.DataFrame, column: str, name: str) -> None:
    try:
        sheet.set_label(list(frame.columns).index(column), name, "L")
    except Exception:
        pass


def _export(graph: Any, out_dir: Path, basename: str) -> dict[str, str]:
    out_dir.mkdir(parents=True, exist_ok=True)
    outputs = {
        "png": out_dir / f"{basename}.png",
        "pdf": out_dir / f"{basename}.pdf",
        "opju": out_dir / f"{basename}.opju",
    }
    graph.save_fig(str(outputs["png"]), width=1800)
    graph.save_fig(str(outputs["pdf"]))
    op.save(str(outputs["opju"]))
    return {name: str(path.resolve()) for name, path in outputs.items()}


def _make_overview(out_dir: Path) -> Path:
    panels = (
        ("A", "Time course + 95% CI", "fig01_line_ci_fmri.png"),
        ("B", "Grouped scatter + fit", "fig02_grouped_scatter_iris.png"),
        ("C", "Grouped mean + SEM", "fig03_bar_sem_tips.png"),
        ("D", "Box plot + raw data", "fig04_box_raw_penguins.png"),
        ("E", "Matrix heatmap", "fig05_heatmap_flights.png"),
        ("F", "Species distributions", "fig06_hist_kde_penguins.png"),
    )
    tile_w, tile_h, header = 900, 690, 54
    canvas = Image.new("RGB", (tile_w * 2, (tile_h + header) * 3), "white")
    draw = ImageDraw.Draw(canvas)
    try:
        bold = ImageFont.truetype("arialbd.ttf", 28)
        regular = ImageFont.truetype("arial.ttf", 25)
    except OSError:
        bold = regular = ImageFont.load_default()
    for index, (letter, title, filename) in enumerate(panels):
        x0 = (index % 2) * tile_w
        y0 = (index // 2) * (tile_h + header)
        image = Image.open(out_dir / filename).convert("RGB")
        image = ImageOps.contain(image, (tile_w, tile_h), Image.Resampling.LANCZOS)
        canvas.paste(image, (x0 + (tile_w - image.width) // 2, y0 + header))
        draw.text((x0 + 18, y0 + 12), letter, fill="#222222", font=bold)
        draw.text((x0 + 62, y0 + 12), title, fill="#333333", font=bold)
    output = out_dir / "origin_gallery_overview.png"
    canvas.save(output, quality=95)
    return output


def _start_project(show_origin: bool) -> None:
    if hasattr(op, "set_show"):
        op.set_show(show_origin)
    op.new()


def line_ci(data_dir: Path, out_dir: Path, show_origin: bool) -> dict[str, Any]:
    raw = pd.read_csv(data_dir / "fmri.csv")
    selected = raw[raw["event"].isin(["stim", "cue"])]
    summary = (
        selected.groupby(["timepoint", "event"], as_index=False)["signal"]
        .agg(mean="mean", n="count", std="std")
    )
    summary["ci95"] = t.ppf(0.975, summary["n"] - 1) * summary["std"] / np.sqrt(summary["n"])
    wide = pd.DataFrame({"timepoint": sorted(summary["timepoint"].unique())})
    for event in ("stim", "cue"):
        subset = summary[summary["event"] == event].sort_values("timepoint")
        wide[f"{event}_mean"] = subset["mean"].to_numpy()
        wide[f"{event}_ci95"] = subset["ci95"].to_numpy()
        wide[f"{event}_lower"] = wide[f"{event}_mean"] - wide[f"{event}_ci95"]
        wide[f"{event}_upper"] = wide[f"{event}_mean"] + wide[f"{event}_ci95"]

    _start_project(show_origin)
    sheet = _new_sheet(wide, "fMRI summary")
    graph = op.new_graph(template="line", lname="Time-course with 95% CI")
    layer = graph[0]
    for number, event in enumerate(("stim", "cue")):
        _add_band(layer, sheet, "timepoint", f"{event}_lower", f"{event}_upper", (4, 2)[number])
        plot = layer.add_plot(sheet, f"{event}_mean", "timepoint", type="l")
        _set_long_name(sheet, wide, f"{event}_mean", ("Stimulus", "Cue")[number])
        _style_plot(plot, PALETTE[number], line_width=3.8, symbol_size=0)
    _style_layer(layer, "Time-course with 95% CI", "Time point", "BOLD signal")
    layer.set_xlim(-0.5, 18.5, 2.5)
    layer.set_ylim(-0.12, 0.29, 0.05)
    _set_legend(layer, [(3, "Stimulus"), (6, "Cue")])
    return {
        "name": "fig01_line_ci_fmri",
        "description": "Mean time course with 95% confidence intervals (n is retained in the worksheet).",
        "source_data": str((data_dir / "fmri.csv").resolve()),
        "outputs": _export(graph, out_dir, "fig01_line_ci_fmri"),
    }


def grouped_scatter(data_dir: Path, out_dir: Path, show_origin: bool) -> dict[str, Any]:
    raw = pd.read_csv(data_dir / "iris.csv")
    pieces = []
    for species in ("setosa", "versicolor", "virginica"):
        subset = raw[raw["species"] == species][["sepal_length", "petal_length"]].reset_index(drop=True)
        subset.columns = [f"{species}_x", f"{species}_y"]
        pieces.append(subset)
    fit = linregress(raw["sepal_length"], raw["petal_length"])
    fit_x = np.linspace(raw["sepal_length"].min(), raw["sepal_length"].max(), 100)
    combined = pd.concat(pieces, axis=1).reindex(range(len(fit_x)))
    x = raw["sepal_length"].to_numpy()
    y = raw["petal_length"].to_numpy()
    fitted = fit.intercept + fit.slope * fit_x
    residual = y - (fit.intercept + fit.slope * x)
    s_err = np.sqrt(np.sum(residual**2) / (len(x) - 2))
    mean_x = np.mean(x)
    ss_x = np.sum((x - mean_x) ** 2)
    ci = t.ppf(0.975, len(x) - 2) * s_err * np.sqrt(1 / len(x) + (fit_x - mean_x) ** 2 / ss_x)
    combined["fit_x"] = pd.Series(fit_x)
    combined["fit_y"] = pd.Series(fitted)
    combined["fit_lower"] = pd.Series(fitted - ci)
    combined["fit_upper"] = pd.Series(fitted + ci)

    _start_project(show_origin)
    sheet = _new_sheet(combined, "Iris morphology")
    graph = op.new_graph(template="scatter", lname="Grouped scatter with fit")
    layer = graph[0]
    for number, species in enumerate(("setosa", "versicolor", "virginica")):
        plot = layer.add_plot(sheet, f"{species}_y", f"{species}_x", type="s")
        _set_long_name(sheet, combined, f"{species}_y", species.capitalize())
        plot.symbol_kind = 2
        _style_plot(plot, PALETTE[number], line_width=0.0, symbol_size=10.5)
    _add_band(layer, sheet, "fit_x", "fit_lower", "fit_upper", 8)
    fit_plot = layer.add_plot(sheet, "fit_y", "fit_x", type="l")
    _set_long_name(sheet, combined, "fit_y", "Pooled linear fit")
    _style_plot(fit_plot, "#3F3F3F", line_width=3.2, symbol_size=0)
    layer.rescale()
    annotation = layer.add_label(f"r = {fit.rvalue:.2f}", raw["sepal_length"].min() + 0.1, raw["petal_length"].max() - 0.25)
    if annotation:
        annotation.color = "#333333"
        annotation.set_int("fsize", 22)
        annotation.set_int("fontbold", 1)
    _style_layer(layer, "Grouped scatter with fit", "Sepal length (cm)", "Petal length (cm)")
    layer.set_xlim(4.2, 8.05, 0.5)
    layer.set_ylim(0.6, 8.1, 1.0)
    _set_legend(
        layer,
        [(1, "Setosa"), (2, "Versicolor"), (3, "Virginica"), (6, "Linear fit")],
        left=3700,
        top=3000,
    )
    return {
        "name": "fig02_grouped_scatter_iris",
        "description": "Species-resolved scatter plot with a pooled linear-fit overlay and Pearson r.",
        "source_data": str((data_dir / "iris.csv").resolve()),
        "outputs": _export(graph, out_dir, "fig02_grouped_scatter_iris"),
    }


def bar_sem(data_dir: Path, out_dir: Path, show_origin: bool) -> dict[str, Any]:
    raw = pd.read_csv(data_dir / "tips.csv")
    order = ["Thur", "Fri", "Sat", "Sun"]
    groups = ("Male", "Female")
    summary = raw.groupby(["day", "sex"], observed=True)["tip"].agg(["mean", sem, "count"]).reset_index()
    frame = pd.DataFrame({"day_index": np.arange(1, len(order) + 1), "day": order})
    for group in groups:
        subset = summary[summary["sex"] == group].set_index("day").reindex(order)
        offset = -0.22 if group == "Male" else 0.22
        frame[f"{group}_x"] = frame["day_index"] + offset
        frame[f"{group}_mean"] = subset["mean"].to_numpy()
        frame[f"{group}_sem"] = subset["sem"].to_numpy()
        frame[f"{group}_n"] = subset["count"].to_numpy()

    _start_project(show_origin)
    sheet = _new_sheet(frame, "Tip summary")
    graph = op.new_graph(template="column", lname="Mean +/- SEM")
    layer = graph[0]
    for number, group in enumerate(groups):
        plot = layer.add_plot(sheet, f"{group}_mean", f"{group}_x", type="c", colyerr=f"{group}_sem")
        _set_long_name(sheet, frame, f"{group}_mean", group)
        _style_plot(plot, (PALETTE[0], PALETTE[3])[number], line_width=1.8)
        try:
            plot.set_cmd("-vg 58")
        except Exception:
            pass
    _style_layer(layer, "Tips by day and sex", "Day", "Tip amount")
    layer.set_xlim(0.45, 4.55, 1)
    layer.set_ylim(0, 3.8, 0.5)
    try:
        for index, error_plot in enumerate(layer.plot_list()):
            if index in (1, 3):
                _style_plot(error_plot, "#333333", line_width=2.0, symbol_size=0)
    except Exception:
        pass
    _set_legend(layer, [(1, "Male"), (3, "Female")])
    try:
        layer.lt_exec('layer.x.label.type=10;layer.x.label.string$="Thu Fri Sat Sun";')
    except Exception:
        pass
    return {
        "name": "fig03_bar_sem_tips",
        "description": "Grouped mean bars with SEM; group sizes are kept as worksheet columns.",
        "source_data": str((data_dir / "tips.csv").resolve()),
        "outputs": _export(graph, out_dir, "fig03_bar_sem_tips"),
    }


def box_raw(data_dir: Path, out_dir: Path, show_origin: bool) -> dict[str, Any]:
    raw = pd.read_csv(data_dir / "penguins.csv").dropna(subset=["species", "body_mass_g"])
    species = ("Adelie", "Chinstrap", "Gentoo")
    frame = pd.DataFrame()
    for name in species:
        values = raw.loc[raw["species"] == name, "body_mass_g"].reset_index(drop=True)
        frame[name] = values

    _start_project(show_origin)
    sheet = _new_sheet(frame, "Penguin body mass")
    graph = op.new_graph(template="BOX+DATA+OVERLAP", lname="Distribution with raw data")
    layer = graph[0]
    # The Box Overlap template makes Origin calculate quartiles from the raw columns.
    for number, name in enumerate(species):
        plot = layer.add_plot(sheet, name, "#", type="?")
        _style_plot(plot, PALETTE[number], line_width=2.0, symbol_size=5.2)
        try:
            plot.set_cmd("-vg 38")
            plot.set_cmd(
                f'-cse color("{PALETTE[number]}")',
                f'-csf color("{PALETTE[number]}")',
                "-kf 0",
            )
        except Exception:
            pass
    _style_layer(layer, "Distribution with raw data", "", "Body mass (g)")
    try:
        layer.lt_exec(
            'layer.x.label.type=10;layer.x.label.string$="Adelie Chinstrap Gentoo";'
            "layer.x.label.pt=28;layer.y.label.pt=28;"
            "layer.x.label.font=font(Arial);layer.y.label.font=font(Arial);"
        )
        y_title = layer.label("YL")
        if y_title:
            y_title.text = "\\f:Arial(\\b(Body mass (g)))"
    except Exception:
        pass
    try:
        layer.remove_label("legend")
    except Exception:
        pass
    return {
        "name": "fig04_box_raw_penguins",
        "description": "Origin Box Overlap template driven directly by raw body-mass observations.",
        "source_data": str((data_dir / "penguins.csv").resolve()),
        "outputs": _export(graph, out_dir, "fig04_box_raw_penguins"),
    }


def heatmap(data_dir: Path, out_dir: Path, show_origin: bool) -> dict[str, Any]:
    raw = pd.read_csv(data_dir / "flights.csv")
    month_order = [
        "January", "February", "March", "April", "May", "June",
        "July", "August", "September", "October", "November", "December",
    ]
    raw["month"] = pd.Categorical(raw["month"], categories=month_order, ordered=True)
    matrix_values = raw.pivot_table(index="month", columns="year", values="passengers", aggfunc="mean", observed=False).to_numpy()

    _start_project(show_origin)
    sheet = op.new_sheet("m", lname="Flight matrix")
    sheet.from_np(matrix_values)
    sheet.set_label(0, "Passengers")
    sheet.xymap = 1, 12, 1, 12
    graph = op.new_graph(template="heatmap", lname="Matrix heatmap")
    layer = graph[0]
    plot = layer.add_plot(sheet, colz=0)
    plot.colormap = "Viridis.pal"
    try:
        zlevels = plot.zlevels
        zlevels["levels"] = [100, 200, 300, 400, 500, 600, 700]
        zlevels["minors"] = 1
        plot.zlevels = zlevels
    except Exception:
        pass
    try:
        # Origin's heatmap template maps this palette in the opposite direction.
        layer.obj.SetNumProp(plot._format_property("cmap.flippal"), 1)
        layer.obj.DoMethod(plot._format_property("cmap.updateScale"), "")
    except Exception:
        pass
    layer.rescale("z")
    layer.set_xlim(0.5, 12.5, 1)
    layer.set_ylim(0.5, 12.5, 1)
    _style_layer(layer, "Passenger growth across seasons", "Year", "Month")
    try:
        color_scale = layer.label("ColorScale")
        if color_scale:
            color_scale.set_int("fsize", 26)
        layer.lt_exec("colorscale.font=font(Arial);colorscale.fsize=26;")
        layer.lt_exec(
            'layer.x.label.type=10;layer.x.label.string$="1949 1950 1951 1952 1953 1954 1955 1956 1957 1958 1959 1960";'
            'layer.y.label.type=10;layer.y.label.string$="Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec";'
        )
    except Exception:
        pass
    return {
        "name": "fig05_heatmap_flights",
        "description": "Native Origin matrix heatmap; each tile is one source-data cell.",
        "source_data": str((data_dir / "flights.csv").resolve()),
        "outputs": _export(graph, out_dir, "fig05_heatmap_flights"),
    }


def histogram_kde(data_dir: Path, out_dir: Path, show_origin: bool) -> dict[str, Any]:
    raw = pd.read_csv(data_dir / "penguins.csv").dropna(subset=["flipper_length_mm", "species"])
    species = ("Adelie", "Chinstrap", "Gentoo")
    values = raw["flipper_length_mm"].to_numpy()
    bins = np.linspace(np.floor(values.min() / 5) * 5, np.ceil(values.max() / 5) * 5, 17)
    grid = np.linspace(bins.min(), bins.max(), 220)
    columns: dict[str, pd.Series] = {}
    for name in species:
        group = raw.loc[raw["species"] == name, "flipper_length_mm"].to_numpy()
        density, edges = np.histogram(group, bins=bins, density=True)
        columns[f"{name}_hist_x"] = pd.Series(np.repeat(edges, 2)[1:-1])
        columns[f"{name}_hist_y"] = pd.Series(np.repeat(density, 2))
        columns[f"{name}_kde_x"] = pd.Series(grid)
        columns[f"{name}_kde_y"] = pd.Series(gaussian_kde(group)(grid))
    frame = pd.DataFrame(columns)

    _start_project(show_origin)
    sheet = _new_sheet(frame, "Penguin flipper distributions")
    graph = op.new_graph(template="line", lname="Species distributions")
    layer = graph[0]
    for number, name in enumerate(species):
        hist = layer.add_plot(sheet, f"{name}_hist_y", f"{name}_hist_x", type="l")
        _style_plot(hist, PALETTE[number], line_width=1.8, symbol_size=0)
        kde = layer.add_plot(sheet, f"{name}_kde_y", f"{name}_kde_x", type="l")
        _set_long_name(sheet, frame, f"{name}_kde_y", name)
        _style_plot(kde, PALETTE[number], line_width=4.2, symbol_size=0)
    _style_layer(layer, "Species-resolved distributions", "Flipper length (mm)", "Density")
    layer.set_xlim(170, 233, 10)
    layer.set_ylim(0, 0.085, 0.01)
    _set_legend(layer, [(2, "Adelie"), (4, "Chinstrap"), (6, "Gentoo")])
    return {
        "name": "fig06_hist_kde_penguins",
        "description": "Origin distribution-template histogram with explicit, editable KDE curve columns.",
        "source_data": str((data_dir / "penguins.csv").resolve()),
        "outputs": _export(graph, out_dir, "fig06_hist_kde_penguins"),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Create six editable OriginPro scientific figures.")
    parser.add_argument("--data-dir", type=Path, default=DATA_DIR)
    parser.add_argument("--out-dir", type=Path, default=OUT_DIR)
    parser.add_argument("--show", action="store_true", help="Keep Origin visible while rendering.")
    args = parser.parse_args()
    data_dir = args.data_dir.resolve()
    out_dir = args.out_dir.resolve()
    required = [data_dir / f"{name}.csv" for name in ("fmri", "iris", "tips", "penguins", "flights")]
    missing = [str(path) for path in required if not path.exists()]
    if missing:
        raise SystemExit(f"Missing public source data: {missing}. Run science_gallery.py first.")

    builders = (line_ci, grouped_scatter, bar_sem, box_raw, heatmap, histogram_kde)
    manifest: dict[str, Any] = {
        "renderer": "OriginPro via originpro",
        "data_dir": str(data_dir),
        "figures": [],
        "qa": {
            "visible_elements": "Origin-native worksheet plots and graph objects",
            "derived_values": "Python only prepares summaries, intervals, fit/KDE numeric columns; it does not render images",
            "exports": ["PNG preview", "PDF", "editable OPJU project"],
        },
    }
    try:
        for build in builders:
            manifest["figures"].append(build(data_dir, out_dir, args.show))
    finally:
        if getattr(op, "oext", False):
            op.exit()
    manifest["overview"] = str(_make_overview(out_dir).resolve())
    manifest_path = out_dir / "manifest.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(manifest, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
