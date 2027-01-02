#!/usr/bin/env python3
"""Read the drawing records of a 3D Home Architect 1.1 PLn or PBn file."""

import argparse
import json
import math
import re
from pathlib import Path
from struct import unpack_from


class PlanFormatError(ValueError):
    """The input is outside the supported format or is damaged."""


def word(data, offset):
    return unpack_from("<H", data, offset)[0]


def doubles(data, offset, count):
    values = unpack_from(f"<{count}d", data, offset)
    if not all(math.isfinite(value) for value in values):
        raise PlanFormatError(f"non-finite coordinate or measurement at 0x{offset:x}")
    return values


def parse_plan(data):
    """Return geometry in inches, with the location of each underlying record."""
    if len(data) < 10:
        raise PlanFormatError("plan header is truncated")

    body_offset, marker, stored_size, wall_count, wall_slots = unpack_from("<5H", data)
    if (body_offset, marker) != (696, 30):
        raise PlanFormatError("expected the 696/30 header of a 1.1 plan")
    if len(data) != stored_size:
        raise PlanFormatError(f"header gives {stored_size} bytes, file has {len(data)}")

    result = {
        "format": "3D Home Architect 1.1",
        "units": "inch",
        "size": stored_size,
        "wall_count_in_header": wall_count,
        "wall_slots_in_header": wall_slots,
        # Options > Show Items, saved with the plan.
        "show_room_labels": len(data) > 0xF3 and bool(data[0xF2] & 0x04),
        "show_room_area": len(data) > 0xF3 and bool(data[0xF3] & 0x10),
        "show_room_size": len(data) > 0xF3 and bool(data[0xF3] & 0x20),
        "records": [],
    }
    offset = body_offset
    current_wall = None
    while offset + 2 <= len(data):
        size = word(data, offset)
        if size == 0:
            if offset == body_offset:
                raise PlanFormatError("missing first settings record")
            result["footer"] = {"offset": offset, "size": len(data) - offset}
            return result
        if size < 6 or offset + size > len(data):
            raise PlanFormatError(f"bad record length {size} at 0x{offset:x}")

        kind, flags = unpack_from("<2H", data, offset + 2)
        record = {"offset": offset, "size": size, "type": kind, "flags": flags}
        if offset == body_offset and (kind, size) != (9, 30):
            raise PlanFormatError("expected the initial type 9 settings record")
        if kind == 4 and size == 28:
            record.update(kind="node", point=doubles(data, offset + 6, 2))
        elif kind == 6 and size >= 110 and size % 2 == 0:
            x, y = doubles(data, offset + 6, 2)
            dx, dy, length = doubles(data, offset + 24, 3)
            record.update(
                kind="wall",
                start=(x, y),
                end=(x + length * dx, y + length * dy),
                length=length,
                thickness=word(data, offset + 50) / 16,
                end_node_refs=unpack_from("<2H", data, offset + 104),
                intermediate_node_refs=[
                    word(data, position)
                    for position in range(offset + 108, offset + size - 2, 2)
                ],
            )
            current_wall = record
        elif (kind, size) in ((9, 60), (10, 54)):
            distance, width = doubles(data, offset + 6, 2)
            top, bottom = unpack_from("<2H", data, offset + 30)
            record.update(
                kind="door_opening" if kind == 9 else "window_opening",
                offset_along_wall=distance,
                width=width,
                top=top,
                bottom=bottom,
                wall_record_offset=current_wall["offset"] if current_wall else None,
            )
        elif kind == 23 and size == 105:
            record.update(
                kind="room",
                signed_area=doubles(data, offset + 17, 1)[0],
                stored_point=doubles(data, offset + 27, 2),
            )
        elif kind == 25 and size >= 47:
            length = word(data, offset + 26)
            end = offset + 46 + length
            if end != offset + size - 1 or data[end] != 0:
                raise PlanFormatError(f"invalid text extent at 0x{offset:x}")
            record.update(
                kind="text",
                position=doubles(data, offset + 6, 2),
                text=data[offset + 46:end].decode("cp1252", errors="replace"),
            )
        elif kind == 29 and size == 24:
            thickness, height, mode, footing, diameter, depth, separation = unpack_from(
                "<7H", data, offset + 6
            )
            record.update(
                kind="foundation_settings",
                wall_thickness=thickness,
                wall_height=height,
                mode_word=mode,
                footing_width=footing,
                pier_diameter=diameter,
                pier_depth=depth,
                pier_max_separation=separation,
            )

        result["records"].append(record)
        offset += size

    raise PlanFormatError("missing drawing-record terminator")


def read_plan(path):
    """Read one file. A floor number can be obtained from a PLn or PBn suffix."""
    path = Path(path)
    result = parse_plan(path.read_bytes())
    suffix = re.fullmatch(r"\.P([LB])([0-4])", path.suffix.upper())
    result["floor_from_extension"] = int(suffix[2]) if suffix else None
    result["backup_from_extension"] = bool(suffix and suffix[1] == "B")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, help="one PLn plan floor or PBn backup")
    args = parser.parse_args()
    try:
        plan = read_plan(args.file)
    except (OSError, PlanFormatError) as error:
        parser.exit(1, f"{args.file.name}: {error}\n")
    print(json.dumps(plan, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
