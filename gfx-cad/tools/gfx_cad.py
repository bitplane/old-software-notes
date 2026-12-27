#!/usr/bin/env python3
"""Inspect the GFX-CAD archive's ACDR revision 3 and ACSY symbol files."""
import argparse
import json
import math
import struct
import sys
from pathlib import Path


ENTITY_NAMES = (
    "drawing", "viewport", "attribute", "string", "arc", "ellipse",
    "construction point", "polygon", "line", "spline", "crosshatch",
    "text", "text node", "dimension", "symbol", "terminal", "netline",
)
UNITS = ("mm", "cm", "m", "km", "in", "ft", "mi")


class Reader:
    def __init__(self, data, offset=0):
        self.data = data
        self.offset = offset

    def take(self, size):
        end = self.offset + size
        if size < 0 or end > len(self.data):
            raise ValueError(f"truncated data at 0x{self.offset:x}, need {size} bytes")
        payload = self.data[self.offset:end]
        self.offset = end
        return payload

    def unpack(self, fmt):
        layout = struct.Struct(">" + fmt)
        return layout.unpack(self.take(layout.size))

    def finish(self):
        if self.offset != len(self.data):
            raise ValueError(f"unexpected data at 0x{self.offset:x}")


def string(field):
    return field.split(b"\0", 1)[0].decode("latin-1")


def warn(warnings, offset, message):
    warnings.append(f"0x{offset:x}: {message}")


def decode_data(kind, subkind, payload):
    key = (kind, subkind)
    if key == (1, 0) and len(payload) == 98:
        fields = struct.unpack(">22s2dH3d9h2d", payload)
        name, width, height, units, xorg, yorg, scale = fields[:7]
        xoff, yoff, xmax, ymax, xmin_clip, ymin_clip, xmax_clip, ymax_clip, visible = fields[7:16]
        return dict(
            name=string(name), size=[width, height], units=units,
            unit_name=UNITS[units] if units < len(UNITS) else None,
            origin=[xorg, yorg], display_scale=scale, display_offset=[xoff, yoff],
            display_size=[xmax, ymax], clip=[xmin_clip, ymin_clip, xmax_clip, ymax_clip],
            visible=visible, sheet_offset=fields[16:18],
        )
    if key == (2, 1) and len(payload) == 18:
        name, layer = struct.unpack(">16sH", payload)
        return dict(name=string(name), layer=layer)
    if key == (2, 2) and len(payload) == 48:
        name, *mask = struct.unpack(">16s16H", payload)
        return dict(name=string(name), visibility_words=mask)
    if key in ((2, 3), (2, 6)) and len(payload) == 18:
        return dict(rgb12=struct.unpack(">9H", payload))
    if key == (2, 4) and len(payload) == 256:
        return dict(entries=list(payload))
    if kind == 3 and subkind in (0, 2, 3, 4) and len(payload) % 16 == 0:
        return dict(points=list(struct.iter_unpack(">2d", payload)))
    if key in ((4, 1), (4, 11)) and len(payload) == 2:
        return dict(thickness=payload[0], style=payload[1])
    if key == (4, 3) and len(payload) == 104:
        font_type, units, name, flags, colour, pattern, style, width, count, *spacing = (
            struct.unpack(">BB16sBB12sHfH16f", payload)
        )
        return dict(
            font_type=font_type, units=units, name=string(name), flags=flags,
            colour=colour, pattern=string(pattern), style=style, width=width,
            spacing_count=count, spacing=spacing,
        )
    if key == (5, 0) and len(payload) == 24:
        radius, start, end = struct.unpack(">3d", payload)
        return dict(radius=radius, start_radians=start, end_radians=end)
    if key == (6, 0) and len(payload) == 40:
        major, minor, inclination, start, end = struct.unpack(">5d", payload)
        return dict(major=major, minor=minor, inclination_radians=inclination,
                    start_radians=start, end_radians=end)
    if key == (18, 0) and len(payload) == 8:
        scale, = struct.unpack(">d", payload)
        return dict(scale_denominator=scale)
    return None


def read_data(reader, warnings, base=0):
    offset = base + reader.offset
    more, kind, subkind, size = reader.unpack("IBBI")
    if size % 2:
        raise ValueError(f"odd EDBLOCK size at 0x{offset:x}")
    payload = reader.take(size)
    fields = decode_data(kind, subkind, payload)
    if fields is None:
        warn(warnings, offset, f"unknown data payload {kind}/{subkind}, {size} bytes")
        fields = dict(raw_hex=payload.hex())
    return more, dict(offset=offset, block=kind, subblock=subkind, byte_count=size, **fields)


def stroke_list(payload):
    reader = Reader(payload)
    style, first_extent = reader.unpack("2H")
    bounds = None if first_extent == 0xffff else (first_extent, *reader.unpack("3H"))
    count, = reader.unpack("H")
    strokes = []
    for _ in range(count):
        extent, segments = reader.unpack("2H")
        points = [reader.unpack("2H") for _ in range(segments + 1)]
        strokes.append(dict(extent=extent, points=points))
    reader.finish()
    return dict(thickness=style >> 8, style=style & 255, bounds=bounds, strokes=strokes)


def read_graphics(reader, warnings, more):
    blocks = []
    while more:
        more, layer, depth, first = reader.unpack("IBBI")
        while first:
            offset = reader.offset
            first, kind, flags, size = reader.unpack("IBBI")
            if size % 2:
                raise ValueError(f"odd GBBLOCK size at 0x{offset:x}")
            payload = reader.take(size)
            if kind == 1:
                try:
                    fields = stroke_list(payload)
                except ValueError as error:
                    raise ValueError(f"stroke list at 0x{offset:x}: {error}") from error
            else:
                warn(warnings, offset, f"unsupported graphics block {kind}")
                fields = dict(raw_hex=payload.hex())
            blocks.append(dict(offset=offset, kind=kind, flags=flags, size=size,
                               layer_offset=layer, depth_offset=depth, **fields))
    return blocks


def entity_fields(index, flags1, flags2, offset, warnings):
    kind = flags1 & 31
    if kind >= len(ENTITY_NAMES):
        warn(warnings, offset, f"unknown entity type {kind}")
    return dict(
        offset=offset, index=index, type=kind,
        name=ENTITY_NAMES[kind] if kind < len(ENTITY_NAMES) else "unknown",
        layer=flags1 >> 8, visible=bool(flags1 & 64), flags=[flags1, flags2],
        viewport=flags2 & 31, depth=(flags2 >> 5) & 15,
    )


def read_drawing(data):
    reader = Reader(data)
    _, revision, count, size, flags = reader.unpack("4sHIIH")
    if revision != 3:
        raise ValueError(f"unsupported ACDR revision {revision}")
    if flags & ~1:
        raise ValueError(f"unsupported ACDR flags 0x{flags:x}")
    if size != len(data) - reader.offset:
        raise ValueError(f"header declares {size} bytes after the header, file has {len(data) - reader.offset}")
    warnings = []
    entities = []
    for _ in range(count):
        offset = reader.offset
        index, _, flags1, flags2, graphics = reader.unpack("HIHHI")
        next_data, entity_flags, *application_words = reader.unpack("I4H")
        blocks = []
        while next_data:
            next_data, block = read_data(reader, warnings)
            blocks.append(block)
        display = read_graphics(reader, warnings, graphics) if not flags & 1 else []
        entities.append(dict(entity_fields(index, flags1, flags2, offset, warnings),
                             entity_flags=entity_flags, application_words=application_words,
                             data=blocks, graphics=display))
    reader.finish()
    return dict(format="ACDR", revision=revision, flags=flags, bytes=len(data),
                entities=entities, warnings=warnings)


def read_symbol(data):
    reader = Reader(data)
    _, revision_word, size, count, units = reader.unpack("4sHIIH")
    if revision_word != 0:
        raise ValueError(f"unknown ACSY header word at 0x04: {revision_word}")
    header = reader.take(112)
    if size != len(data) - reader.offset:
        raise ValueError(f"symbol header declares {size} record bytes, file has {len(data) - reader.offset}")
    warnings = []
    warn(warnings, 16, "undecoded 112-byte symbol header payload")
    entities = []
    for _ in range(count):
        offset = reader.offset
        kind, length = reader.unpack("HI")
        if kind != 1:
            raise ValueError(f"unknown symbol record kind {kind} at 0x{offset:x}")
        record = Reader(reader.take(length))
        index, flags1, flags2, nblocks = record.unpack("4H")
        blocks = [read_data(record, warnings, offset + 6)[1] for _ in range(nblocks)]
        record.finish()
        entities.append(dict(entity_fields(index, flags1, flags2, offset, warnings),
                             data=blocks))
    reader.finish()
    return dict(format="ACSY", units=units, unit_name=UNITS[units] if units < len(UNITS) else None,
                bytes=len(data), header_hex=header.hex(), entities=entities, warnings=warnings)


def read_file(data):
    if data.startswith(b"ACDR"):
        return read_drawing(data)
    if data.startswith(b"ACSY"):
        return read_symbol(data)
    raise ValueError("expected ACDR or ACSY magic")


def svg_preview(drawing):
    if drawing["format"] != "ACDR":
        raise ValueError("SVG preview requires an ACDR drawing")
    viewports = {
        entity["index"]: block for entity in drawing["entities"] for block in entity["data"]
        if entity["type"] == 1 and "display_size" in block
    }
    if 2 not in viewports:
        raise ValueError("drawing has no recognized SHEET viewport")
    width, height = viewports[2]["display_size"]
    if width <= 0 or height <= 0:
        raise ValueError("drawing has an invalid SHEET display size")
    fit = 960 / max(width, height)
    svg_width = width * fit
    svg_height = height * fit
    output = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{svg_width:.3f}" '
        f'height="{svg_height:.3f}" viewBox="0 0 {svg_width:.3f} {svg_height:.3f}">',
        f'<rect width="{svg_width:.3f}" height="{svg_height:.3f}" fill="white"/>',
        '<g fill="none" stroke="black">',
    ]
    for entity in drawing["entities"]:
        if not entity["visible"] or not entity["graphics"]:
            continue
        view = viewports.get(entity["viewport"] + 2)
        if view is None:
            raise ValueError(f"missing viewport for entity {entity['index']}")
        xoff, yoff = view["display_offset"]
        for block in entity["graphics"]:
            if block["kind"] != 1:
                continue
            for stroke in block["strokes"]:
                points = " ".join(
                    f"{(x - 16384 + xoff) * fit:.3f},{(y - 16384 + yoff) * fit:.3f}"
                    for x, y in stroke["points"]
                )
                thickness = 30 * max(1, block["thickness"]) * fit
                output.append(f'<polyline points="{points}" stroke-width="{thickness:.3f}"/>')
    output.extend(("</g>", "</svg>"))
    return "\n".join(output) + "\n"


def check_numbers(value):
    if isinstance(value, float) and not math.isfinite(value):
        raise ValueError("non-finite floating point field")
    if isinstance(value, dict):
        values = value.values()
    elif isinstance(value, (list, tuple)):
        values = value
    else:
        return
    for item in values:
        check_numbers(item)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, nargs="+")
    output = parser.add_mutually_exclusive_group()
    output.add_argument("--json", action="store_true", help="dump one file, including record offsets")
    output.add_argument("--svg", type=Path, help="write a monochrome cached-stroke preview of one drawing")
    args = parser.parse_args()
    if len(args.file) != 1 and (args.json or args.svg):
        parser.error("--json and --svg require one input file")
    status = 0
    for path in args.file:
        try:
            drawing = read_file(path.read_bytes())
            check_numbers(drawing)
            for warning in drawing["warnings"]:
                print(f"{path.name}: {warning}", file=sys.stderr)
            if args.json:
                print(json.dumps(drawing, indent=2, allow_nan=False))
            elif args.svg:
                if args.svg.resolve() == path.resolve():
                    raise ValueError("SVG destination is the input file")
                if not any("strokes" in block for entity in drawing["entities"] for block in entity.get("graphics", [])):
                    raise ValueError("drawing has no decoded cached strokes for preview")
                args.svg.write_text(svg_preview(drawing), encoding="utf-8")
            else:
                print(f"{path.name}: {drawing['format']}, {drawing['bytes']} bytes, "
                      f"{len(drawing['entities'])} entities, {len(drawing['warnings'])} warning(s)")
        except (OSError, ValueError) as error:
            print(f"{path.name}: {error}", file=sys.stderr)
            status = 1
    return status


if __name__ == "__main__":
    sys.exit(main())
