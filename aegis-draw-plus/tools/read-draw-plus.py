#!/usr/bin/env python3
"""Decode Aegis DRAW Plus 2.01 native drawings and part files to JSON."""

import argparse
import json
import math
from pathlib import Path
import re

# A string is quoted; DRAW Plus writes " as \" and \ as \\ inside it.
TOKEN = re.compile(r'"(?:\\.|[^"\\\r\n])*"|[^\s"]+')
ENTITY_NAMES = {
    1: "path",
    2: "circle",
    3: "text",
    4: "dimension",
    5: "part_reference",
    6: "arc",
    7: "ellipse",
}


class Reader:
    def __init__(self, data):
        self.tokens = iter(TOKEN.finditer(data))
        self.data = data
        self.offset = 0

    def take(self):
        match = next(self.tokens, None)
        if match is None or self.data[self.offset:match.start()].strip():
            raise ValueError(f"expected a token at byte {self.offset}")
        self.offset = match.end()
        return match.group()

    def integer(self):
        return int(self.take(), 10)

    def numbers(self, count):
        values = [float(self.take()) for _ in range(count)]
        if not all(math.isfinite(value) for value in values):
            raise ValueError(f"non-finite number near byte {self.offset}")
        return values

    def string(self):
        token = self.take()
        if not token.startswith('"'):
            raise ValueError(f"expected a quoted string near byte {self.offset}")
        return re.sub(r"\\(.)", r"\1", token[1:-1])

    def entities(self):
        records = []
        while (kind := self.integer()) != -1:
            records.append(self.entity(kind))
        return records

    def entity(self, kind):
        if kind not in ENTITY_NAMES:
            raise ValueError(f"unknown entity type {kind} near byte {self.offset}")
        entity = {
            "type": ENTITY_NAMES[kind],
            "size_field": self.integer(),
            "bounds": self.numbers(4),
            "color": self.integer(),
            "layer": self.integer(),
            "pattern_field": self.integer(),
            "weight": self.integer(),
            "flags_field": self.integer(),
        }
        flags = entity["flags_field"]
        entity["filled"] = bool(flags & 1)
        entity["smoothed"] = bool(flags & 2)
        entity["freehand"] = bool(flags & 8)
        # The third attribute is the fill swatch (0 solid) when filled, else the line pattern (0 solid).
        entity["fill_pattern" if flags & 1 else "line_pattern"] = entity["pattern_field"]
        entity["layer_name"] = f'{chr(65 + entity["layer"] % 25)}{entity["layer"] // 25}'
        if kind == 1:
            points = []
            while (opcode := self.integer()) != 0:
                if opcode != 1:
                    raise ValueError(f"unknown path opcode {opcode} near byte {self.offset}")
                points.append(self.numbers(2))
            entity["points"] = points
        elif kind == 2:
            entity["center"] = self.numbers(2)
            entity["radius"] = self.numbers(1)[0]
        elif kind == 3:
            entity["anchor"] = self.numbers(2)
            entity["text_parameters"] = self.numbers(3)
            entity["font_width"], entity["font_height"], entity["text_angle"] = entity["text_parameters"]
            entity["text"] = self.string()
        elif kind == 4:
            entity["start"] = self.numbers(2)
            entity["end"] = self.numbers(2)
            entity["dimension_parameters"] = self.numbers(2)
            entity["font_width"], entity["font_height"] = entity["dimension_parameters"]
        elif kind == 5:
            entity["part"] = self.string()
            entity["insertion"] = self.numbers(2)
            entity["scale"] = self.numbers(2)
            entity["angle"] = self.numbers(1)[0]
            entity["reference_field"] = self.integer()
        elif kind == 6:
            entity["center"] = self.numbers(2)
            entity["radius"] = self.numbers(1)[0]
            entity["angles"] = self.numbers(2)
        elif kind == 7:
            entity["center"] = self.numbers(2)
            entity["radii"] = self.numbers(2)
            entity["angle"] = self.numbers(1)[0]
        return entity

    def part(self):
        return {
            "part_field": self.integer(),
            "name": self.string(),
            "bounds": self.numbers(4),
            "entities": self.entities(),
        }

    def read(self):
        signature = self.integer()
        if signature == 81086:
            result = {
                "type": "drawing",
                "signature": signature,
                "drawing_bounds": self.numbers(4),
                "header_field": self.integer(),
                "scale_field": self.numbers(1)[0],
                "name": self.string(),
                "parts": [],
            }
            while (key := self.integer()) != -1:
                result["parts"].append({"part_key": key, **self.part()})
            result["entities"] = self.entities()
        elif signature == 81186:
            result = {"type": "part", "signature": signature, **self.part()}
        else:
            raise ValueError(f"unknown signature {signature}")
        if self.data[self.offset:].strip():
            raise ValueError(f"trailing data after byte {self.offset}")
        return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        drawing = Reader(args.input.read_bytes().decode("latin-1")).read()
    except (OSError, ValueError) as error:
        parser.exit(1, f"{args.input.name}: {error}\n")
    print(json.dumps(drawing, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
