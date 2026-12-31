#!/usr/bin/env python3
"""Inspect the section directory of an AutoSketch 5.01 SKF or SKT drawing."""

import argparse
from dataclasses import dataclass
import json
import re
from pathlib import Path
from struct import Struct, error as struct_error

HEADER = bytes.fromhex("0a000000000b03343031")
UINT32 = Struct("<I")
RECORD = Struct("<II")
BOUNDS = Struct("<6d")
POINT = Struct("<3d")
ARC = Struct("<6d")
CIRCLE = Struct("<4d")


@dataclass(frozen=True)
class Section:
    offset: int
    data_offset: int
    size: int
    identifier: int | str

    def payload(self, data: bytes) -> bytes:
        return data[self.data_offset:self.data_offset + self.size]


@dataclass(frozen=True)
class Drawing:
    sections: tuple[Section, ...]

    def section(self, identifier: int | str) -> Section | None:
        return next((s for s in self.sections if s.identifier == identifier), None)


def pascal_string(data: bytes, offset: int) -> tuple[str, int]:
    if offset >= len(data):
        raise ValueError("missing string length")
    end = offset + 1 + data[offset]
    if end > len(data):
        raise ValueError("truncated length-prefixed string")
    return data[offset + 1:end].decode("cp1252", errors="replace"), end


def read(data: bytes) -> Drawing:
    """Return section names, offsets and payload sizes after checking framing."""
    if not data.startswith(HEADER):
        raise ValueError("unrecognized AutoSketch 5.01 header")

    def advance(offset: int, size: int) -> int:
        end = offset + size
        if end > len(data):
            raise ValueError(f"truncated data at 0x{offset:x} (needs {size} bytes)")
        return end

    def word(offset: int) -> int:
        advance(offset, UINT32.size)
        return UINT32.unpack_from(data, offset)[0]

    sections = []
    offset = len(HEADER)
    while identifier := word(offset):
        data_offset = advance(offset, RECORD.size)
        _, size = RECORD.unpack_from(data, offset)
        sections.append(Section(offset, data_offset, size, identifier))
        offset = advance(data_offset, size)
    offset += UINT32.size

    while size := word(offset):
        length_offset = advance(offset, UINT32.size)
        name_offset = advance(length_offset, 1)
        data_offset = advance(name_offset, data[length_offset])
        name = data[name_offset:data_offset].decode("cp1252", errors="replace")
        sections.append(Section(offset, data_offset, size, name))
        offset = advance(data_offset, size)
    offset += UINT32.size

    if offset != len(data):
        raise ValueError(f"unexpected data after section terminator at 0x{offset:x}")
    return Drawing(tuple(sections))


def mfc_string(data: bytes, offset: int) -> tuple[str, int]:
    """Length byte, or ff and a 16-bit length, then Windows-1252 bytes."""
    if data[offset:offset + 1] == b"\xff":
        size, = Struct("<H").unpack_from(data, offset + 1)
        start = offset + 3
        if start + size > len(data):
            raise ValueError("truncated long string")
        return data[start:start + size].decode("cp1252", errors="replace"), start + size
    return pascal_string(data, offset)


def entity_geometry(kind: str, body: bytes) -> dict:
    """Decode the common property header and the verified geometry forms."""
    try:
        layer, pos = pascal_string(body, 8)
        color_index, = Struct("<i").unpack_from(body, pos)
        pos += 4
        color, rgb = "", None
        if color_index != -1:  # -1 is By Layer: no name and no RGB follow
            color, pos = pascal_string(body, pos)
            rgb = list(body[pos:pos + 3])
            pos += 4
        width, = UINT32.unpack_from(body, pos)
        style, pos = pascal_string(body, pos + 4)
        scale, style_index = Struct("<dI").unpack_from(body, pos)
        result = dict(layer=layer, color_index=color_index, color=color, rgb=rgb,
                      width=width, style=style, style_scale=scale)
        mode, = UINT32.unpack_from(body, pos + 20)  # 0 none, 1 solid, 2 hatch
        if mode == 1:
            name, end = pascal_string(body, pos + 24)
            result["solid"] = {"color": name, "rgb": list(body[end:end + 3])}
            pos = end + 4 - 24
        elif mode == 2:
            name, end = pascal_string(body, pos + 24)
            scale, angle = Struct("<2d").unpack_from(body, end)
            number, = UINT32.unpack_from(body, end + 40)
            result["hatch"] = {"name": name, "scale": scale, "angle_radians": angle, "number": number}
            pos = end + 44 - 24
        fields_count, = UINT32.unpack_from(body, pos + 24)
        geom = pos + 41
        if fields_count:
            at, fields = pos + 37, {}
            for _ in range(fields_count):  # verified with one string field only
                name, at = pascal_string(body, at)
                value, at = mfc_string(body, at + 15)
                fields[name] = value
            result["fields"] = fields
            geom = at + 4
        if kind == "SxDbLine":
            values = BOUNDS.unpack_from(body, geom)
            result.update(start=values[:3], end=values[3:])
        elif kind == "SxDbCircle":
            values = CIRCLE.unpack_from(body, geom)
            result.update(center=values[:3], radius=values[3])
        elif kind == "SxDbArc":
            values = ARC.unpack_from(body, geom)
            result.update(center=values[:3], radius=values[3], angles_radians=values[4:])
        elif kind == "SxDbMarker":
            result["position"] = POINT.unpack_from(body, geom)
        elif kind == "SxDbInsert":
            values = Struct("<10d").unpack_from(body, geom)
            name, _ = pascal_string(body, geom + 80)
            result.update(name=name, position=values[:3], scale=values[3:6],
                          rotation_radians=values[6], normal=values[7:])
        elif kind == "SxDbPoly":
            count, = UINT32.unpack_from(body, geom + 44)
            start = len(body) - 24 * count  # the vertex records end the body
            if count and start > geom:
                result["vertices"] = [POINT.unpack_from(body, start + 24 * i) for i in range(count)]
        elif kind in {"SxDbDimLin", "SxDbDimAng"}:
            # Only the definition points: they follow the font name by 71 bytes.
            _, at = pascal_string(body, geom + 40)
            count = 3 if kind == "SxDbDimLin" else 5
            result["points"] = [POINT.unpack_from(body, at + 71 + 24 * i) for i in range(count)]
        elif kind == "SxDbText":
            position = POINT.unpack_from(body, geom)
            char_width, height, angle, angle2 = Struct("<4d").unpack_from(body, geom + 24)
            font, at = pascal_string(body, geom + 64)
            text, at = mfc_string(body, at)
            justification, = UINT32.unpack_from(body, at)
            result.update(position=position, height=height, char_width=char_width,
                          angle_radians=angle, font=font, text=text,
                          justification=justification)
    except (ValueError, struct_error):
        return {"undecoded": True}
    return result


def layers(payload: bytes) -> list[dict]:
    """Layer names and states (0 current, 1 editable, 2 background, 3 masked)."""
    found, offset = [], 2
    while offset < len(payload) and payload[offset]:
        if offset + 1 + payload[offset] + 2 > len(payload):
            break  # a form not seen in the plain layer tables
        name, end = pascal_string(payload, offset)
        found.append({"name": name, "state": payload[end + 1]})
        offset = end + 17
    return found


def definition_entities(payload: bytes) -> list[dict]:
    """Entities inside Symbol Definitions, found by their type names (no full walk)."""
    found = []
    for match in re.finditer(rb"SxDb[A-Za-z]+", payload):
        start = match.start()
        if not start or payload[start - 1] != len(match.group()):
            continue
        size, = UINT32.unpack_from(payload, match.end())
        kind = match.group().decode()
        body = payload[match.end() + 4:match.end() + 4 + size]
        found.append({"type": kind, "size": size, **entity_geometry(kind, body)})
    return found


def main_entities(payload: bytes, file_offset: int = 0) -> list[dict]:
    """Read the Main entity stream and geometry verified with Release 5.01 fixtures."""
    name, offset = pascal_string(payload, 2)
    if name != "Main" or offset + RECORD.size > len(payload):
        raise ValueError("missing Main entity group")
    _, count = RECORD.unpack_from(payload, offset)
    offset += RECORD.size
    entities = []
    for _ in range(count):
        kind, size_offset = pascal_string(payload, offset)
        if size_offset + UINT32.size > len(payload):
            raise ValueError(f"missing length for {kind}")
        size, = UINT32.unpack_from(payload, size_offset)
        start = size_offset + UINT32.size
        end = start + size
        if end > len(payload):
            raise ValueError(f"truncated {kind} entity")
        entity = {"type": kind, "offset": file_offset + start, "size": size}
        entity.update(entity_geometry(kind, payload[start:end]))
        entities.append(entity)
        offset = end
    return entities


def describe(data: bytes, drawing: Drawing) -> dict:
    report = {
        "size": len(data),
        "sections": [vars(section) for section in drawing.sections],
    }
    extents = drawing.section(1)
    if extents and extents.size == 56:
        bounds = BOUNDS.unpack_from(data, extents.data_offset)
        report["extents"] = {"min": bounds[:3], "max": bounds[3:]}
    preview = drawing.section(2)
    if preview and preview.payload(data).startswith(b"BM") and preview.size >= 26:
        report["preview_size_px"] = Struct("<ii").unpack_from(data, preview.data_offset + 18)
    entities = drawing.section("Entity List")
    if entities:
        report["main_entities"] = main_entities(entities.payload(data), entities.data_offset)
    table = drawing.section("Layer")
    if table:
        report["layers"] = layers(table.payload(data))
    definitions = drawing.section("Symbol Definitions")
    if definitions:
        report["definition_entities"] = definition_entities(definitions.payload(data))
    scene = drawing.section("Scene")
    if scene:
        payload = scene.payload(data)
        name, end = pascal_string(payload, 2)
        report["first_view"] = {"name": name, "window": Struct("<4d").unpack_from(payload, end + 4)}
    return report


def preview_bitmap(data: bytes, drawing: Drawing) -> bytes:
    section = drawing.section(2)
    bitmap = section.payload(data) if section else b""
    if len(bitmap) < 14 or not bitmap.startswith(b"BM"):
        raise ValueError("drawing has no BMP preview")
    declared_size = UINT32.unpack_from(bitmap, 2)[0]
    if declared_size + 14 == len(bitmap):
        # AutoSketch writes the DIB size here. A standalone BMP needs its total size.
        bitmap = bitmap[:2] + UINT32.pack(len(bitmap)) + bitmap[6:]
    return bitmap


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("drawing", type=Path)
    parser.add_argument("--preview", type=Path, help="write the embedded preview BMP")
    args = parser.parse_args()

    try:
        data = args.drawing.read_bytes()
        drawing = read(data)
        report = describe(data, drawing)
        if args.preview:
            bitmap = preview_bitmap(data, drawing)
            with args.preview.open("xb") as output:
                output.write(bitmap)
    except (OSError, ValueError) as exc:
        parser.exit(1, f"{args.drawing}: {exc}\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
