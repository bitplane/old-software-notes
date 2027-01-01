"""Read UltraDesign 1.0 UVW, ULB and UHAT as JSON. Requires Python 3.10 or later."""

import argparse
import json
import math
import struct
from pathlib import Path


def chunks(data, start, end):
    while start < end:
        if end - start < 8:
            raise ValueError(f"Incomplete chunk header at {start:#x}")
        tag, size = struct.unpack_from(">4sI", data, start)
        body = start + 8
        following = body + size + (size & 1)
        if following > end:
            raise ValueError(f"Chunk {tag!r} exceeds its container at {start:#x}")
        yield tag, body, body + size
        start = following


def number(data, at):
    exponent, mantissa = struct.unpack_from(">hi", data, at)
    try:
        value = math.ldexp(mantissa, exponent - 31)
    except OverflowError as error:
        raise ValueError(f"Float outside Python range at {at:#x}") from error
    return value


def string(data):
    return data.split(b"\0", 1)[0].decode("latin-1")


LINEAR_UNITS = {1: "feet-inches", 2: "feet-fraction-inches", 3: "decimal feet",
                4: "decimal inches", 5: "mm", 6: "cm", 7: "m", 8: "miles", 9: "km"}
ANGULAR_UNITS = {1: "degrees", 2: "degrees-minutes", 3: "degrees-minutes-seconds",
                 4: "radians", 5: "gradians"}


def flags(value):
    return dict(flags=value, locked=bool(value & 1), ghosted=bool(value & 2),
                hidden=bool(value & 4), no_plot=bool(value & 8))


def limits(data):
    """Drawing bounds (always stored in mm) and the display units from LIMS."""
    if len(data) < 178:
        raise ValueError("Incomplete LIMS")
    linear, angular = (struct.unpack_from(">H", data, at)[0] for at in (166, 176))
    return dict(bounds_min=[number(data, 90), number(data, 96)],
                bounds_max=[number(data, 102), number(data, 108)],
                linear_units=LINEAR_UNITS.get(linear, linear),
                angular_units=ANGULAR_UNITS.get(angular, angular))


def attribute(tag, data):
    minimum, name_start, name_end = {
        b"GRPI": (50, 4, 36), b"LYER": (24, 4, 24), b"PENS": (38, 4, 24),
        b"TXST": (68, 4, 28), b"PATT": (84, 44, 84),
    }[tag]
    if len(data) < minimum:
        raise ValueError(f"Incomplete {tag!r} attribute")
    result = dict(kind=tag.decode(), id=struct.unpack_from(">H", data, 2)[0],
                  name=string(data[name_start:name_end]))
    if tag == b"GRPI":
        parent, next_sibling, previous_sibling, first_child = struct.unpack_from(">4H", data, 42)
        result.update(parent=parent, next_sibling=next_sibling,
                      previous_sibling=previous_sibling, first_child=first_child)
        result.update(flags(struct.unpack_from(">H", data, 38)[0]))
    elif tag == b"LYER" and len(data) >= 40:
        result.update(flags(struct.unpack_from(">H", data, 38)[0]))
    elif tag == b"PENS":
        result["palette_index"] = struct.unpack_from(">H", data, 36)[0]
        if len(data) >= 68:
            result.update(zip(("plot_order", "carousel", "autopen"),
                              struct.unpack_from(">3H", data, 62)))
    elif tag == b"TXST":
        result["font"] = string(data[36:68])
        if len(data) >= 92:
            result.update(height=number(data, 74), slant_radians=number(data, 80),
                          aspect=number(data, 86))
    elif tag == b"PATT":
        result["library"] = string(data[4:44])
    return result


def object_records(tag, data):
    if tag in (b"VECT", b"CIRC"):
        size = 32 if tag == b"VECT" else 50
        if len(data) < 4:
            raise ValueError(f"Incomplete {tag!r} count")
        count = struct.unpack_from(">I", data)[0]
        if len(data) != 4 + count * size:
            raise ValueError(f"Invalid {tag!r} record count")
        for at in range(4, len(data), size):
            flags, group, layer, pen = struct.unpack_from(">4H", data, at)
            values = [number(data, field) for field in range(at + 8, at + size, 6)]
            record = dict(flags=flags, group=group, layer=layer, pen=pen)
            if tag == b"VECT":
                record.update(kind="line", start=values[:2], end=values[2:])
            else:
                record.update(kind="ellipse", center=values[:2], radii=values[2:4],
                              angles=values[4:])
            yield record
    elif tag == b"TEXT":
        if len(data) < 34:
            raise ValueError("Incomplete TEXT record")
        style, group, layer, pen, length = struct.unpack_from(">5H", data, 22)
        if len(data) != 34 + length:
            raise ValueError("Invalid TEXT length")
        yield dict(kind="text", position=[number(data, 4), number(data, 10)],
                   angle=number(data, 16), style=style, group=group, layer=layer,
                   pen=pen, text=string(data[32:32 + length]))
    elif tag == b"HATC":
        if len(data) < 30:
            raise ValueError("Incomplete HATC record")
        group, layer, pen, pattern = struct.unpack_from(">4H", data, 6)
        yield dict(kind="hatch", mode=data[2], group=group, layer=layer,
                   pen=pen, pattern=pattern, rotation_radians=number(data, 18),
                   scale=number(data, 24), parameters=data[14:].hex())


def read_hatch_library(data):
    patterns = []
    at = 4
    while len(data) - at >= 166:
        ident = struct.unpack_from(">I", data, at)[0]
        size = struct.unpack_from(">I", data, at + 154)[0]
        start = at + 166
        if ident == 0:
            if start != len(data):
                raise ValueError("Unexpected bytes after UHAT terminator")
            return {"patterns": patterns}
        end = start + size
        if size % 4 or end > len(data):
            raise ValueError(f"Invalid UHAT pattern size at {at:#x}")
        xs = [number(data, at + i) for i in range(94, 118, 6)]
        ys = [number(data, at + i) for i in range(118, 142, 6)]
        patterns.append(dict(id=ident, name=string(data[at + 8:at + 48]),
                             library=string(data[at + 48:at + 88]),
                             tile_height=number(data, at + 88),
                             boundary=list(zip(xs, ys)),
                             origin=[number(data, at + 142), number(data, at + 148)],
                             packed_points=[f"{point:08x}" for (point,) in
                                            struct.iter_unpack(">I", data[start:end])]))
        at = end
    raise ValueError("Missing UHAT terminator")


def read(data):
    if data[:4] == b"\x69\x2f\x00\x0a":
        return read_hatch_library(data)
    if len(data) < 12 or data[:4] != b"FORM" or data[8:12] != b"2DOF":
        raise ValueError("Expected FORM 2DOF or a version 10 UHAT file")
    if struct.unpack_from(">I", data, 4)[0] + 8 != len(data):
        raise ValueError("FORM size does not match the file")
    result = {"attributes": [], "objects": [], "chunks": []}
    table_tags = {b"GRPI", b"LYER", b"PENS", b"TXST", b"PATT"}

    def walk(start, end, form):
        for tag, body, limit in chunks(data, start, end):
            if tag == b"FORM":
                if limit - body < 4:
                    raise ValueError(f"Missing form type at {body:#x}")
                subtype = data[body:body + 4]
                if subtype in (b"ATTR", b"OBJE"):
                    walk(body + 4, limit, subtype)
                    continue
            result["chunks"].append(dict(form=form.decode("ascii"), tag=tag.decode("latin-1"),
                                         offset=body - 8, size=limit - body))
            content = data[body:limit]
            if form == b"2DOF" and tag == b"LIMS":
                result["settings"] = limits(content)
            elif form == b"ATTR" and tag in table_tags:
                result["attributes"].append(attribute(tag, content))
            elif form == b"OBJE":
                result["objects"].extend(object_records(tag, content))

    walk(12, len(data), b"2DOF")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("drawing", type=Path)
    args = parser.parse_args()
    try:
        drawing = read(args.drawing.read_bytes())
    except (OSError, ValueError, struct.error) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(drawing, indent=2))


if __name__ == "__main__":
    main()
