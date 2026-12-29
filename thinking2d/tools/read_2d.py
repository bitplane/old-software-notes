#!/usr/bin/env python3
"""Read Thinking2D schema-3 drawing records into JSON."""
import argparse
import json
import struct
from pathlib import Path


class DrawingReader:
    """Track the MFC load map while reading the drawing's object list."""

    def __init__(self, data):
        self.data = data
        self.offset = 0
        self.objects = [None]

    def take(self, size):
        end = self.offset + size
        if end > len(self.data):
            raise ValueError(f"truncated data at byte {self.offset}")
        value = self.data[self.offset:end]
        self.offset = end
        return value

    def unpack(self, fmt):
        return struct.unpack("<" + fmt, self.take(struct.calcsize("<" + fmt)))

    def word(self):
        return self.unpack("H")[0]

    def dword(self):
        return self.unpack("I")[0]

    def string(self):
        size = self.take(1)[0]
        if size == 0xff:
            size = self.word()
            if size == 0xfffe:
                raise ValueError("wide MFC strings are outside the tested format")
            if size == 0xffff:
                size = self.dword()
        return self.take(size).decode("cp1252", errors="replace")

    def item(self):
        start = self.offset
        tag = self.word()
        if tag == 0xffff:
            schema, name_length = self.unpack("HH")
            name = self.take(name_length).decode("ascii")
            self.objects.append((schema, name))
        else:
            if tag == 0x7fff:
                tag = self.dword()
                class_bit = 0x80000000
            else:
                class_bit = 0x8000
            index = tag & ~class_bit
            if not tag:
                return None
            if index >= len(self.objects):
                raise ValueError(f"unknown archive index {index} at byte {start}")
            entry = self.objects[index]
            if not tag & class_bit and isinstance(entry, dict):
                return {"reference": index}
            if not tag & class_bit or not isinstance(entry, tuple):
                raise ValueError(f"invalid archive tag {tag:#x} at byte {start}")
            schema, name = entry

        supported = {
            "CLine", "CRectangle", "CRectRound", "CCircle", "CCircleFill",
            "CArc", "CChord", "CPie", "CPieFill",
            "CRectFill", "CRectRoundFill", "CBezier", "CTrigon", "CText", "CMeasure",
            "CFloodFill", "CPolygon",
        }
        if schema != 3 or name not in supported:
            raise ValueError(f"unsupported {name} schema {schema} at byte {start}")

        x1, y1, x2, y2, color = self.unpack("iiiiI")
        item = {
            "type": name,
            "offset": start,
            "points": [[x1, y1], [x2, y2]],
            "rgb": [(color >> shift) & 255 for shift in (0, 8, 16)],
        }
        if name == "CLine":
            item["width"], item["pen_style"] = self.unpack("II")
        elif name in {"CRectangle", "CRectRound", "CCircle"}:
            item["center_flag"], item["width"], item["pen_style"] = self.unpack("III")
        elif name in {"CCircleFill", "CRectFill", "CRectRoundFill"}:
            item["fill_style"], item["center_flag"] = self.unpack("II")
        elif name == "CFloodFill":
            item["fill_style"], brush_color = self.unpack("II")
            item["brush_rgb"] = [(brush_color >> shift) & 255 for shift in (0, 8, 16)]
        elif name in {"CArc", "CChord", "CPie", "CPieFill", "CBezier"}:
            x3, y3, x4, y4 = self.unpack("iiii")
            item["points"].extend([[x3, y3], [x4, y4]])
            if name == "CPieFill":
                item["fill_style"], item["center_flag"] = self.unpack("II")
            else:
                item["center_flag"], item["width"], item["pen_style"] = self.unpack("III")
        elif name == "CPolygon":
            item["points"].append(list(self.unpack("ii")))
            item["width"], item["pen_style"], item["kind"] = self.unpack("III")
        elif name == "CTrigon":
            item["parameters"] = list(self.unpack("ii"))
        else:
            item["text"] = self.string()
            if name == "CMeasure":
                item["flags"] = self.dword()

        self.objects.append(item)
        return item

    def drawing(self):
        count = self.word()
        if count == 0xffff:
            count = self.dword()
        if count > (len(self.data) - self.offset) // 2:
            raise ValueError("object count exceeds file size")
        items = [self.item() for _ in range(count)]
        return {"objects": items, "trailing_bytes": self.data[self.offset:].hex()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("drawing", type=Path)
    args = parser.parse_args()
    try:
        result = DrawingReader(args.drawing.read_bytes()).drawing()
    except (OSError, ValueError) as exc:
        parser.exit(1, f"{exc}\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
