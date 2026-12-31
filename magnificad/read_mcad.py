#!/usr/bin/env python3
"""Read MagnifiCAD 1.2 drawings and symbol files as JSON.

Retains native curve points and parameters. Symbol resolution is left to the
caller, since Amiga paths and library names are installation-specific.
"""

import argparse
import json
import math
from pathlib import Path


ENTITY_NAMES = {
    1: "polyline",
    2: "rectangle",
    3: "circle",
    4: "ellipse",
    5: "text",
    6: "arc",
    7: "polycurve",
    8: "symbol",
    9: "polyform",
    10: "line",
    11: "point",
    12: "group",
}

POINT_COUNTS = {
    2: (4,),
    3: (2,),
    4: (2,),
    6: (3,),
    10: (2,),
    11: (1, 2),
}


class FormatError(ValueError):
    pass


class Records:
    def __init__(self, data):
        # Split only on LF. Latin-1 preserves the original Amiga text bytes.
        self.lines = data.decode("latin-1").split("\n")
        if self.lines[-1] == "":
            self.lines.pop()
        self.lines = [line.removesuffix("\r") for line in self.lines]
        self.index = 0

    def fail(self, message):
        raise FormatError(f"line {self.index + 1}: {message}")

    def peek(self):
        if self.index == len(self.lines):
            self.fail("unexpected end of file")
        return self.lines[self.index]

    def pop(self):
        value = self.peek()
        self.index += 1
        return value

    def expect(self, token):
        value = self.peek()
        if value != token:
            self.fail(f"expected {token!r}, got {value!r}")
        self.index += 1

    def integer(self):
        value = self.peek()
        try:
            result = int(value, 10)
        except ValueError:
            self.fail(f"expected an integer, got {value!r}")
        self.index += 1
        return result

    def real(self):
        value = self.peek()
        if value.startswith("NaN"):
            # Written by the program itself after a bad Scale: "NaN0.000000".
            self.index += 1
            return None
        try:
            result = float(value)
        except ValueError:
            self.fail(f"expected a decimal, got {value!r}")
        if not math.isfinite(result):
            self.fail(f"non-finite decimal {value!r}")
        self.index += 1
        return result

    def pair(self):
        return [self.real(), self.real()]

    def consume_until(self, token):
        values = []
        while self.peek() != token:
            values.append(self.pop())
        self.expect(token)
        return values

    def finish(self):
        if self.index != len(self.lines):
            self.fail(f"unexpected data after EOF: {self.peek()!r}")


def read_entity(rows, depth=0):
    if depth > 100:
        rows.fail("group nesting exceeds reader limit")
    start = rows.index + 1
    try:
        type_id = int(rows.peek())
    except ValueError:
        rows.fail(f"expected an entity type, got {rows.peek()!r}")
    if type_id not in ENTITY_NAMES:
        rows.fail(f"unknown entity type {type_id}")
    rows.pop()

    entity = {
        "source_line": start,
        "type": ENTITY_NAMES[type_id],
        "type_id": type_id,
        "parameters": rows.pair(),
        "color": rows.integer(),
        "line_pattern": rows.integer(),
        "line_weight": rows.integer(),
        "fill": rows.integer(),
    }
    if type_id == 5:
        entity["text"] = rows.pop()
        entity["font"] = rows.pop()
        entity["font_size"] = rows.integer()
        # Amiga TextAttr: ta_Style (2 bold, 4 italic), ta_Flags.
        entity["font_style"] = rows.integer()
        entity["font_flags"] = rows.integer()
        entity["position"] = rows.pair()
    elif type_id == 8:
        entity["symbol_file"] = rows.pop()
        entity["position"] = rows.pair()
    elif type_id == 12:
        children = []
        while rows.peek() != "END_GROUP":
            children.append(read_entity(rows, depth + 1))
        rows.expect("END_GROUP")
        entity["children"] = children
    else:
        points = []
        while rows.peek() != "XYEND":
            points.append(rows.pair())
        rows.expect("XYEND")
        allowed = POINT_COUNTS.get(type_id)
        if allowed and len(points) not in allowed:
            rows.fail(f"{entity['type']} at line {start} has {len(points)} point pairs")
        entity["points"] = points
        if type_id == 1:
            entity["closed"] = entity["parameters"][0] != 0
    return entity


def read_project(rows):
    result = {
        "format": "MCAD12",
        "kind": "2D",
        "creation_seconds": rows.integer(),
        "preferences_reference": rows.pop(),
        "bounds": dict(zip(("xmin", "xmax", "ymin", "ymax"), (rows.real() for _ in range(4)))),
    }
    rows.expect("PREFS")
    prefs = rows.consume_until("ENDPREFS")
    result["preferences"] = prefs
    if len(prefs) > 4:
        result["grid_type"] = {"0": "dots", "1": "lines"}.get(prefs[1])
        result["grid_spacing"] = float(prefs[2])
        result["unit"] = {"0": "m", "1": "dm", "2": "cm", "3": "mm"}.get(prefs[4])

    rows.expect("VIEWS")
    views = []
    while rows.peek() != "ENDVIEWS":
        views.append({"name": rows.pop(), "offset": rows.pair(), "scale": rows.real()})
    rows.expect("ENDVIEWS")
    result["views"] = views

    layers = []
    while rows.peek() != "EOF":
        rows.expect("LAYER")
        layer = {"number": rows.integer(), "name": rows.pop(), "state": rows.integer()}
        layer["shown"] = layer["state"] != 0
        entities = []
        while rows.peek() not in ("LAYER", "EOF"):
            entities.append(read_entity(rows))
        layer["entities"] = entities
        layers.append(layer)
    result["layers"] = layers
    return result


def read(data):
    rows = Records(data)
    magic = rows.pop()
    kind = rows.pop()
    if (magic, kind) == ("MCAD12", "2D"):
        result = read_project(rows)
    elif (magic, kind) == ("MCAD1", "2D_SYMBOL"):
        entities = []
        while rows.peek() != "EOF":
            entities.append(read_entity(rows))
        result = {"format": magic, "kind": kind, "entities": entities}
    elif (magic, kind) == ("MCAD1.2", "PREFS"):
        result = {"format": magic, "kind": kind, "values": rows.consume_until("EOF")}
        if rows.index < len(rows.lines):
            rows.expect("EOF")
        rows.finish()
        return result
    else:
        raise FormatError(f"unsupported header {magic!r}, {kind!r}")
    rows.expect("EOF")
    rows.finish()
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        drawing = read(args.file.read_bytes())
    except (OSError, FormatError) as exc:
        parser.exit(1, f"{args.file}: {exc}\n")
    print(json.dumps(drawing, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
