#!/usr/bin/env python3
"""Check native/stream agreement, fixture dates, and the expected file set."""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
from math import isclose
import sys

sys.dont_write_bytecode = True
spec = spec_from_file_location("pc_cad", Path(__file__).with_name("pc-cad.py"))
reader = module_from_spec(spec)
spec.loader.exec_module(reader)

NAMES = set("""
ARC ARRAY BENT BLANK ELLIPSE HATCHES LAYERS LNBASE LNEXT LNLAYER LNWIDE LNX LNY NAMED
NEST PANEL POLY RECT REF STYLE TEXT TXTANG TXTSTR ZERO
ARRFLAT EDIT GLYPHS JAND JBASE JCUT JPNTXT JUNION JXOR PATHAREA PATHTEST R12 TESTINS TOCOPY VARY
""".split())

EDIT_HISTORY = {
    "EDIT": "path", "PATHTEST": "path", "TESTINS": "path",
    "JAND": "area", "JCUT": "area", "JUNION": "area", "JXOR": "area",
}

def require(condition, message):
    if not condition:
        raise ValueError(message)

def gds_cells(records, stem):
    cells = {}
    elements = None
    element = None
    for record in records:
        kind, values = record["type"], record["values"]
        if kind in {"library_dates", "cell_dates"}:
            require(values[:3] == values[6:9] == [98, 1, 2],
                    f"{stem}: unexpected stream date fields")
        elif kind == "library_name":
            require(values == stem + ".DB", f"{stem}: unexpected stream library name")
        elif kind == "cell_name":
            require(values not in cells, f"{stem}: duplicate stream cell")
            elements = cells[values] = []
        elif kind in {"boundary", "path", "text", "reference", "array"}:
            element = {"kind": kind}
            elements.append(element)
        elif kind == "end_element":
            element = None
        elif element is not None:
            require(kind not in element, f"{stem}: repeated {kind} on stream object")
            element[kind] = values
    return cells

def coordinate_pairs(values):
    return [list(pair) for pair in zip(values[::2], values[1::2])]

def change_units(pairs):
    return [[round(value * 1000) for value in point] for point in pairs]

def check_element(drawing_element, stream_element, label):
    kind = drawing_element["kind"]
    require(stream_element["kind"] == {
        "rectangle": "boundary", "area": "boundary",
    }.get(kind, kind), f"{label}: kind mismatch")
    points = coordinate_pairs(stream_element["points"])
    if kind in {"reference", "array", "text"}:
        require(points[:1] == change_units([drawing_element["origin"]]),
                f"{label}: origin mismatch")
        require(isclose(stream_element.get("scale", [1])[0], drawing_element["scale"])
                and isclose(stream_element.get("angle", [0])[0], drawing_element["angle"]),
                f"{label}: transform mismatch")
    if kind in {"rectangle", "area", "path"}:
        require(points == change_units(drawing_element["points"]), f"{label}: point mismatch")
    if "layer" in drawing_element:
        require(stream_element["layer"] == [drawing_element["layer"]], f"{label}: layer mismatch")
    if kind == "path":
        require(stream_element["width"] == [round(drawing_element["width"] * 1000)]
                and stream_element["path_type"] == [drawing_element["end_style"]],
                f"{label}: path width or cap mismatch")
    if kind == "text":
        require(stream_element["text_string"] == drawing_element["text"],
                f"{label}: text mismatch")
    if kind in {"reference", "array"}:
        require(stream_element["target"] == drawing_element["target"]
                and bool(stream_element.get("transform", [0])[0] & 0x8000)
                == drawing_element["reflection"],
                f"{label}: reference mismatch")
    if kind == "array":
        cols, rows = drawing_element["columns"], drawing_element["rows"]
        require(stream_element["counts"] == [cols, rows], f"{label}: array count mismatch")
        x, y = drawing_element["origin"]
        require(points[1:] == change_units([
            [x + cols * drawing_element["dx"], y],
            [x, y + rows * drawing_element["dy"]],
        ]), f"{label}: array pitch mismatch")

def verify(directory):
    require({path.stem for path in directory.glob("*.DXF")} == {"R12"},
            "expected the original R12 DXF import input")
    for suffix in ("CAD", "STR"):
        names = {path.stem for path in directory.glob("*." + suffix)}
        require(names == NAMES, f"unexpected {suffix} set: {sorted(names ^ NAMES)}")
    for stem in sorted(NAMES):
        native = reader.read_cad((directory / (stem + ".CAD")).read_bytes())
        stream = reader.read_stream((directory / (stem + ".STR")).read_bytes())
        output = gds_cells(stream["records"], stem)
        require(output.keys() == native["cells"].keys(), f"{stem}: exported cells differ")
        for cell, description in native["cells"].items():
            require(all(date[:3] == [98, 1, 2] for date in description["dates"]),
                    f"{stem}: unexpected native timestamp")
            elements = description["entities"]
            require(len(output[cell]) == len(elements), f"{stem}/{cell}: object count differs")
            for index, (entity, record) in enumerate(zip(elements, output[cell]), 1):
                check_element(entity, record, f"{stem}/{cell}/{index}")
            history = description.get("deleted_entities", [])
            expected_history = [EDIT_HISTORY[stem]] if cell == "TOP" and stem in EDIT_HISTORY else []
            require([record["kind"] for record in history] == expected_history,
                    f"{stem}/{cell}: unexpected deleted records")
        if stem == "LAYERS":
            lines = native["cells"]["TOP"]["entities"]
            require(len(lines) == 64, "LAYERS: expected one line on each of 64 layers")
            for index, line in enumerate(lines):
                row, column = divmod(index, 8)
                x, y = column * 7, row * 6
                require(line["layer"] == index and line["points"] == [[x, y], [x + 5, y + 2]],
                        f"LAYERS: wrong line on layer {index}")
            require([layer["line_style"] for layer in native["layers"][1:6]] == list(range(5)),
                    "LAYERS: expected solid, dash, dot and two chain types")
        if stem == "HATCHES":
            require([native["layers"][index]["fill_flags"] for index in (11, 12, 13)] == [3, 1, 0],
                    "HATCHES: expected left, right and off")
        if stem == "R12":
            imported = native["cells"]["ENTITIES"]["entities"]
            require([item["kind"] for item in imported] == ["path", "area", "path", "text"]
                    and len(imported[1]["points"]) == 33 and len(imported[2]["points"]) == 9
                    and imported[3]["text"] == "DXF",
                    "R12: unexpected DXF conversion result")
        if stem == "TOCOPY":
            require(native["cells"]["TOP"]["entities"] == native["cells"]["SIDE"]["entities"],
                    "TOCOPY: cells should contain identical copies")
        for layer in native["layers"]:
            expected = "MASK_MASK_MASK_MASK_" if stem == "NAMED" and layer["id"] == 2 else ""
            require(layer.get("name", "") == expected, f"{stem}: unexpected layer name")
    print(f"Verified {len(NAMES)} native drawings and {len(NAMES)} GDSII streams.")

if __name__ == "__main__":
    try:
        verify(Path(sys.argv[1]))
    except (OSError, ValueError, KeyError) as error:
        sys.exit(str(error))
