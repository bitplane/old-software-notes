#!/usr/bin/env python3
"""Read editable LandScape 1.0 garden data and print a JSON description."""

import argparse
import json
import math
from pathlib import Path
import struct


SIGNATURE = bytes.fromhex("57 ba fd 01")
AREA_KINDS = {1: "boundary", 2: "lawn", 3: "footpath", 4: "earth"}
PLANT_KINDS = {
    3: "dwarf deciduous",
    4: "small deciduous",
    5: "medium deciduous",
    6: "dwarf fir",
    7: "small fir",
    8: "medium fir",
    9: "small plant",
    10: "medium plant",
    11: "large plant",
    12: "small hedge",
    13: "medium hedge",
    14: "small flower",
    15: "medium flower",
    16: "rose",
}
FLOWER_COLOURS = {0: "red", 1: "orange", 2: "yellow", 3: "blue", 4: "multi"}


def decode_ffp(word: int) -> float:
    """Convert a Motorola Fast Floating Point word to a Python float."""
    mantissa = word >> 8
    signed_mantissa = -mantissa if word & 0x80 else mantissa
    exponent = (word & 0x7F) - 64
    return math.ldexp(signed_mantissa, exponent - 24)


def read_plan(data: bytes) -> dict:
    """Read one complete buffer. Coordinates are signed pixels, with y down."""
    if data[:4] != SIGNATURE:
        raise ValueError("expected LandScape 1.0 data signature 57 BA FD 01")
    offset = 4

    def take(layout):
        nonlocal offset
        size = struct.calcsize(layout)
        if offset + size > len(data):
            raise ValueError(f"truncated record at byte {offset}")
        values = struct.unpack_from(layout, data, offset)
        offset += size
        return values

    origin_x, origin_y, origin_z, scale_word = take(">hhhI")
    scale = decode_ffp(scale_word)
    warnings = []
    plan = {
        "signature": SIGNATURE.hex(),
        "origin_px": (origin_x, origin_y, origin_z),
        "cm_per_pixel": scale,
        "scale_ffp_word": scale_word,
        "areas": [],
        "plants": [],
        "null_records": 0,
        "warnings": warnings,
    }
    for list_type, list_kind in AREA_KINDS.items():
        count, = take(">I")
        for _ in range(count):
            record_offset = offset
            type_code, point_count, reserved = take(">IBB")
            points = [take(">hhh") for _ in range(point_count)]
            if type_code == 0 and point_count == 0:
                # A save with no garden writes one null record into the lawn list.
                plan["null_records"] += 1
                continue
            if type_code != list_type:
                warnings.append(f"area type {type_code} in {list_kind} list at byte {record_offset}")
            plan["areas"].append({
                "offset": record_offset,
                "list_kind": list_kind,
                "type_code": type_code,
                "kind": AREA_KINDS.get(type_code),
                "reserved": reserved,
                "points_px": points,
                "points_cm": [tuple(value * scale for value in point) for point in points],
            })

    other_count_offset = offset
    other_count, = take(">I")
    plan["fifth_list_count"] = other_count
    if other_count:
        warnings.append(f"unknown nonempty fifth list at byte {other_count_offset}")
        plan["unparsed_tail_hex"] = data[offset:].hex()
        return plan

    plant_count, = take(">I")
    for _ in range(plant_count):
        record_offset = offset
        x, y, z, type_code, colour_code, unknown_word = take(">hhhIII")
        kind = PLANT_KINDS.get(type_code)
        flower_colour = FLOWER_COLOURS.get(colour_code) if 14 <= type_code <= 16 else None
        if kind is None:
            warnings.append(f"unknown plant type {type_code} at byte {record_offset}")
        elif 14 <= type_code <= 16 and flower_colour is None:
            warnings.append(f"unknown flower colour {colour_code} at byte {record_offset}")
        plan["plants"].append({
            "offset": record_offset,
            "position_px": (x, y, z),
            "position_cm": (x * scale, y * scale, z * scale),
            "type_code": type_code,
            "kind": kind,
            # For trees and non-flowering plants this is whatever colour the
            # chooser last held; only flower_colour means anything.
            "colour_code": colour_code,
            "flower_colour": flower_colour,
            # A memory address left over from the running program. It changes
            # with the machine's memory layout; ignore it when reading.
            "unknown_word": unknown_word,
        })
    if offset != len(data):
        warnings.append(f"unexpected bytes after the plant list at byte {offset}")
        plan["unparsed_tail_hex"] = data[offset:].hex()
    return plan


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("drawing", type=Path, help="a native Project → Save → Data file")
    path = parser.parse_args().drawing
    try:
        plan = read_plan(path.read_bytes())
    except (OSError, ValueError) as error:
        parser.exit(1, f"{path}: {error}\n")
    print(json.dumps(plan, indent=2))


if __name__ == "__main__":
    main()
