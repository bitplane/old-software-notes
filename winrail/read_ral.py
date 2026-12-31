#!/usr/bin/env python3
"""Inspect uncompressed WinRail 5.0 Demo SWVer323 layout files."""

import argparse
import json
import math
import struct
from pathlib import Path

SIGNATURE = b"SWVer323\x1a\x00\xcd\xab"
LAYER_TABLE = 0x193
OBJECT_NAMES = {
    0x2716: "structure",
    0x2717: "stock track",
    0x271F: "text field",
    0x272F: "dimension",
    0x272A: "flex arc",
    0x272C: "graphic",
    0x272E: "flex straight",
    0x2730: "ramp",
    0x2725: "line or wiring",
    0x2729: "flex track",
}


class Layout:
    def __init__(self, data):
        self.data = data

    def record(self, offset, limit):
        kind, end = struct.unpack_from("<HI", self.data, offset)
        if not offset + 6 <= end <= limit:
            raise ValueError(f"invalid record end at {offset:#x}")
        return kind, end

    def string(self, offset):
        length, = struct.unpack_from("<I", self.data, offset)
        end = offset + 4 + length
        if end > len(self.data):
            raise ValueError(f"truncated string at {offset:#x}")
        return self.data[offset + 4:end].decode("cp1252", errors="replace"), end

    def extended(self, offset):
        mantissa, exponent_sign = struct.unpack_from("<QH", self.data, offset)
        exponent = exponent_sign & 0x7FFF
        if exponent == 0x7FFF:
            raise ValueError(f"nonfinite extended value at {offset:#x}")
        value = math.ldexp(mantissa, max(1, exponent) - 16383 - 63)
        return -value if exponent_sign & 0x8000 else value

    def style(self, cursor, end):
        """Common fields after the primitives: price, two labels, angle, colour."""
        out = {"price": self.extended(cursor)}
        cursor += 10
        labels = []
        for _ in range(2):
            kind, after = self.record(cursor, end)
            if kind != 0x271E:
                return out, cursor
            labels.append(self.label(cursor, after))
            cursor = after
        out["angle_rad"] = self.extended(cursor)
        out["colorref"] = f"0x{struct.unpack_from('<I', self.data, cursor + 14)[0]:08x}"
        out["labels"] = labels
        # third label (height): the height precedes it, the movable flag 9 bytes before that
        at = cursor + 18
        while True:
            at = self.data.find(b"\x1e\x27", at, end)
            if at < 0:
                break
            after, = struct.unpack_from("<I", self.data, at + 2)
            if at + 6 < after <= end:
                out["height_mm"] = self.extended(at - 10)
                out["fixed"] = self.data[at - 19] == 0
                break
            at += 2
        return out, cursor + 18

    def label(self, offset, end):
        """Text of a label record (colour name, article number), or None."""
        length, = struct.unpack_from("<I", self.data, offset + 8)
        if 0 < length <= end - offset - 12:
            text = self.data[offset + 12:offset + 12 + length]
            if all(b >= 32 for b in text):
                return text.decode("cp1252", errors="replace")
        return None

    def text(self, start, end):
        """A text field ends with a Windows LOGFONTA, a COLORREF and the string."""
        for at in range(end - 4, start + 64, -1):
            length, = struct.unpack_from("<I", self.data, at)
            if at + 4 + length == end:
                font = at - 64
                height, _, escapement, _, weight = struct.unpack_from("<5i", self.data, font)
                if not (50 <= -height <= 5000 and 0 <= weight <= 900):
                    continue
                face = self.data[font + 28:font + 60].split(b"\0")[0].decode("cp1252", "replace")
                return {
                    "text": self.data[at + 4:end].decode("cp1252", errors="replace"),
                    "font": face, "font_height_0.1mm": -height, "angle_deg_cw": escapement / 10,
                    "weight": weight, "italic": bool(self.data[font + 20]),
                    "text_colorref": f"0x{struct.unpack_from('<I', self.data, at - 4)[0]:08x}",
                }
        return {}

    def connectors(self, start, end):
        # The tested version-8 connector run is immediately before a 35-byte
        # track suffix. Walk backward and accept only matching record bounds.
        connectors = []
        cursor = end - 35
        while cursor - 82 >= start:
            offset = cursor - 82
            kind, next_offset, version = struct.unpack_from("<HIH", self.data, offset)
            if (kind, next_offset, version) != (0x2711, cursor, 8):
                break
            mate_end, mate_object = struct.unpack_from("<ii", self.data, offset + 38)
            connectors.append({
                "offset": offset,
                "xy_local_mm": [self.extended(offset + field) for field in (8, 18)],
                "heading_rad": self.extended(offset + 28),
                "linked_object_index": None if mate_object < 0 else mate_object,
                "linked_endpoint_index": None if mate_end < 0 else mate_end,
                "z_mm": self.extended(offset + 58),
                "insulation_code": self.data[offset + 69],
            })
            cursor = offset
        return list(reversed(connectors))

    def object(self, offset, limit):
        kind, end = self.record(offset, limit)
        values = {"kind": f"0x{kind:04x}", "offset": offset, "end": end}
        if kind not in OBJECT_NAMES or end < offset + 52:
            return values, end
        version, object_id = struct.unpack_from("<HI", self.data, offset + 6)
        values.update(name=OBJECT_NAMES[kind], record_version=f"0x{version:04x}", object_id=object_id)
        if version != 0x0A14:
            return values, end
        values["origin_xy_mm"] = [self.extended(offset + field) for field in (20, 30)]
        values["line_width_mm"], values["layer"] = struct.unpack_from("<II", self.data, offset + 12)

        primitive_count, = struct.unpack_from("<I", self.data, offset + 48)
        cursor = offset + 52
        primitives = []
        for _ in range(primitive_count):
            primitive_kind, next_offset = self.record(cursor, end)
            primitive = {"kind": f"0x{primitive_kind:04x}", "offset": cursor, "end": next_offset}
            if primitive_kind == 0x2713 and next_offset == cursor + 49:
                version, = struct.unpack_from("<H", self.data, cursor + 6)
                if version == 1:
                    primitive["segment_local_mm"] = [
                        [self.extended(cursor + x), self.extended(cursor + y)]
                        for x, y in ((8, 18), (28, 38))
                    ]
            primitives.append(primitive)
            cursor = next_offset
        values["primitives"] = primitives
        fields, cursor = self.style(cursor, end)
        values.update(fields)
        if kind == 0x2725:
            values["pad_stored"], = struct.unpack_from("<I", self.data, end - 4)
        if kind == 0x271F:
            values.update(self.text(cursor, end))
        if kind == 0x272F:
            values["text_flipped"] = bool(self.data[end - 1])
        if kind == 0x2717:
            values["endpoints"] = self.connectors(cursor, end)
        return values, end

    def terrain(self, offset, limit):
        if self.data[offset:offset + 4] != b"vers":
            return None
        cursor = offset + 4
        axes = []
        for _ in range(2):
            count, = struct.unpack_from("<I", self.data, cursor)
            cursor += 4
            if count < 2 or cursor + count * 4 > limit:
                raise ValueError("invalid terrain axis length")
            axes.append(list(struct.unpack_from(f"<{count}i", self.data, cursor)))
            cursor += count * 4
        xs, ys = axes
        end = cursor + len(xs) * len(ys) * 12
        if end > limit:
            raise ValueError("invalid terrain grid size")
        rows = []
        for row_index in range(len(ys)):
            row = []
            for column_index in range(len(xs)):
                cell_offset = cursor + (column_index * len(ys) + row_index) * 12
                z, color, flag = struct.unpack_from("<iII", self.data, cell_offset)
                row.append({"z_mm": z, "colorref": f"0x{color:08x}", "flag": flag})
            rows.append(row)
        return {"offset": offset, "x_mm": xs, "y_down_mm": ys, "rows": rows, "end": end}

    def read(self):
        if not self.data.startswith(SIGNATURE):
            raise ValueError("expected a WinRail SWVer323 layout")
        offset = LAYER_TABLE
        layers = []
        for _ in range(256):
            label, offset = self.string(offset)
            layers.append(label)
        root, end = self.record(offset, len(self.data))
        if root != 0x2AF8:
            raise ValueError(f"unsupported layout root {root:#x}")
        markers = struct.unpack_from("<2I", self.data, offset + 6)
        count, = struct.unpack_from("<I", self.data, offset + 14)
        cursor = offset + 18
        objects = []
        for _ in range(count):
            obj, cursor = self.object(cursor, end)
            objects.append(obj)
        terrain = self.terrain(cursor + 20, end)
        return {
            "format": "SWVer323",
            "bytes": len(self.data),
            "workspace_mm": list(struct.unpack_from("<2I", self.data, 0x1E)),
            "layers": layers,
            "root": {"offset": offset, "end": end, "markers": markers},
            "objects": objects,
            "terrain": terrain,
        }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("layout", nargs="+", type=Path)
    options = parser.parse_args()
    for path in options.layout:
        try:
            result = Layout(path.read_bytes()).read()
        except (OSError, ValueError, OverflowError, struct.error) as error:
            parser.exit(1, f"{path.name}: {error}\n")
        print(json.dumps({"file": path.name, **result}, ensure_ascii=True))


if __name__ == "__main__":
    main()
