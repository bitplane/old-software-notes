#!/usr/bin/env python3
"""Read the preserved XTrkCad layout, selection and bitmap fixtures."""
import argparse
import json
import math
from pathlib import Path
import re
import struct
import sys
from xml.sax.saxutils import escape

# Field order is common within each tested format, including fields of unknown purpose.
TRACK = "i:id i:layer i:width i:reserved1 i:reserved2 s:scale i:visible"
DRAW = "i:id i:layer i:reserved1 i:reserved2 i:reserved3 f:x f:y"
V4 = {
    "STRAIGHT": TRACK,
    "CURVE": TRACK + " f:x f:y f:radius",
    "TURNTABLE": TRACK + " f:x f:y f:radius",
    "JOINT": TRACK + " f:l0 f:l1 f:R f:L i:flip i:negate i:s_curve f:x f:y f:angle",
    "TURNOUT": TRACK + " f:x f:y f:angle q:label",
    "STRUCTURE": "i:id i:layer i:reserved1 i:reserved2 i:reserved3 i:visible f:x f:y f:angle q:label",
    "DRAW": DRAW + " f:angle",
    "TEXT": DRAW + " q:text i:size",
    "NOTE": "i:id i:layer i:reserved1 i:reserved2 f:x f:y i:text_length",
}
SEGMENTS = {
    "E": "f:x f:y f:angle",
    "T": "i:neighbor f:x f:y f:angle",
    "L": "i:color i:width f:x f:y f:x2 f:y2",
    "S": "i:color i:width f:x f:y f:x2 f:y2",
    "A": "i:color i:width f:radius f:x f:y f:start f:sweep",
    "C": "i:color i:width f:radius f:x f:y f:start f:sweep",
    "L3": "i:color f:width f:x f:y f:z f:x2 f:y2 f:z2",
}
CHILDREN = {
    "STRAIGHT": {"E", "T"},
    "CURVE": {"E", "T"},
    "JOINT": {"E", "T"},
    "TURNTABLE": {"E", "T"},
    "TURNOUT": {"E", "T", "P", "L", "A", "S", "C"},
    "STRUCTURE": {"L", "A"},
    "DRAW": {"L", "A"},
}
TOKEN = re.compile(r'"(?:[^"]|"")*"|[^\s"]+')
INTEGER = re.compile(r"[+-]?\d+")
DECIMAL = re.compile(r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[Ee][+-]?\d+)?")
V4_HEADER = re.compile(r"#XTrkCad Version: ([^,]+), Date: (.+)")
V12_HEADER = re.compile(r"#XTrackCAD Version: ([^,]+), Date: (.+)")


def fields(spec, data):
    tokens = []
    last = 0
    for match in TOKEN.finditer(data):
        gap = data[last:match.start()]
        if (gap and not gap.isspace()) or (tokens and not gap):
            raise ValueError("malformed field separator")
        tokens.append(match[0])
        last = match.end()
    if data[last:].strip():
        raise ValueError("malformed field tail")
    keys = spec.split()
    if len(keys) != len(tokens):
        raise ValueError(f"expected {len(keys)} fields, got {len(tokens)}")
    result = {}
    for key, token in zip(keys, tokens):
        kind, name = key.split(":")
        if kind == "i" and INTEGER.fullmatch(token):
            value = int(token)
        elif kind == "f" and DECIMAL.fullmatch(token) and math.isfinite(float(token)):
            value = float(token)
        elif kind == "q" and token.startswith('"') and token.endswith('"'):
            value = token[1:-1].replace('""', '"')
        elif kind == "s" and '"' not in token:
            value = token
        else:
            raise ValueError(f"invalid {name}: {token!r}")
        result[name] = value
    return result


def parse_segment(tag, data):
    if tag == "P":
        label = re.match(r'("(?:[^"]|"")*")\s+(.*)$', data)
        if not label or not re.fullmatch(r"[+-]?\d+(?:\s+[+-]?\d+)*", label[2]):
            raise ValueError("bad turnout path")
        return {"tag": tag, **fields("q:name", label[1]), "indices": list(map(int, label[2].split()))}
    return {"tag": tag, **fields(SEGMENTS[tag], data)}


def read_layout(path):
    """Check every line and keep all the parsed fields, including the header date."""
    raw = path.read_bytes()
    modern = raw.startswith(b"#XTrackCAD ")
    eol = b"\n" if modern else b"\r\n"
    if not raw.endswith(eol):
        raise ValueError("missing final newline")
    lines = raw[:-len(eol)].split(eol)
    if any(b"\r" in line or b"\n" in line or b"\x00" in line for line in lines):
        raise ValueError("unexpected line ending or NUL")
    lines = [line.decode("utf-8" if modern else "cp1252") for line in lines]
    header = (V12_HEADER if modern else V4_HEADER).fullmatch(lines[0])
    if not header or len(lines) < 4 or lines[1]:
        raise ValueError("unrecognized file header")
    layout = {"application": header[1], "date": header[2], "objects": [], "layers": []}
    if modern:
        version = re.fullmatch(r"VERSION 12 (\S+)", lines[2])
        if not version:
            raise ValueError("expected VERSION 12 plus version string")
        layout["version"] = 12
        layout["version_string"] = version[1]
    else:
        if lines[2] != "VERSION 4":
            raise ValueError("expected VERSION 4")
        layout["version"] = 4

    selection = path.suffix.lower() == ".xti"
    expected = [] if selection else ["TITLE1", "TITLE2"]
    if modern:
        expected.append("MAPSCALE")
    if not selection:
        expected.extend(["ROOMSIZE", "SCALE"])
        if not modern:
            expected.append("LAYERS")
    layout["selection"] = selection
    current = None
    end = "END$TRACKS" if modern else "END"
    segment_end = "END$SEGS" if modern else "END"
    note_lines = []
    note_remaining = 0
    for number, line in enumerate(lines[3:], 4):
        try:
            if current is not None and current["tag"] == "NOTE":
                if note_remaining:
                    note_lines.append(line)
                    note_remaining -= len(line) + 1
                    if note_remaining < 0:
                        raise ValueError("note body exceeds its text length")
                else:
                    if line != "    END":
                        raise ValueError("missing note terminator")
                    current["text"] = "\n".join(note_lines)
                    current = None
                continue
            if line.startswith("\t"):
                if current is None:
                    raise ValueError("unexpected indented line")
                if line == "\t" + segment_end:
                    current = None
                    continue
                tag, _, data = line[1:].partition(" ")
                allowed = {"L3"} if modern else CHILDREN[current["tag"]]
                if tag not in allowed:
                    raise ValueError(f"unknown {current['tag']} child {tag!r}")
                current["segments"].append(parse_segment(tag, data))
                continue
            if current is not None:
                raise ValueError(f"missing {segment_end}")
            tag, _, data = line.partition(" ")
            if expected:
                if tag != expected.pop(0):
                    raise ValueError(f"unexpected header record {tag!r}")
                if tag in {"TITLE1", "TITLE2"}:
                    layout[tag.lower()] = data
                elif tag == "ROOMSIZE":
                    size = fields("f:width s:separator f:height", data)
                    if size.pop("separator") != "x":
                        raise ValueError("expected x between room sizes")
                    layout["room"] = size
                elif tag == "LAYERS":
                    layout.update(fields("i:visibility_mask i:current_layer", data))
                elif tag == "MAPSCALE":
                    layout.update(fields("i:map_scale", data))
                else:
                    layout.update(fields("s:scale", data))
            elif tag == "LAYERS" and modern and not layout["objects"]:
                if data.startswith("CURRENT "):
                    layout.update(fields("i:current_layer", data[8:]))
                else:
                    layout["layers"].append(fields(
                        "i:id i:visible i:frozen i:on_map i:color i:module i:dont_color "
                        "i:color_flags i:button_off q:name i:inherit i:scale_id f:min_radius "
                        "f:max_grade f:tie_length f:tie_width f:tie_spacing", data))
            elif tag == end and not data:
                if number != len(lines):
                    raise ValueError("data after end of drawing")
                if modern and ("current_layer" not in layout or not layout["layers"]):
                    raise ValueError("missing modern layer header")
                break
            else:
                if modern and tag == "DRAW":
                    spec = DRAW + " f:z f:angle"
                elif not modern and tag in V4:
                    spec = V4[tag]
                else:
                    raise ValueError(f"unknown record {tag!r}")
                record = {"tag": tag, **fields(spec, data), "segments": []}
                layout["objects"].append(record)
                if tag != "TEXT":
                    current = record
                if tag == "NOTE":
                    note_remaining = record["text_length"]
                    if note_remaining < 0:
                        raise ValueError("negative note text length")
                    note_lines = []
        except ValueError as error:
            raise ValueError(f"line {number}: {error}") from error
    else:
        raise ValueError(f"missing final {end}")
    validate_links(layout["objects"])
    return layout


def validate_links(objects):
    by_id = {}
    for obj in objects:
        identity = obj["id"]
        if identity in by_id:
            raise ValueError(f"duplicate object number {identity}")
        by_id[identity] = obj
        ends = [seg for seg in obj["segments"] if seg["tag"] in {"E", "T"}]
        if obj["tag"] in {"STRAIGHT", "CURVE", "JOINT"} and len(ends) != 2:
            raise ValueError(f"expected two endpoints for object {identity}")
        track_segments = [seg for seg in obj["segments"] if seg["tag"] in {"S", "C"}]
        for seg in obj["segments"]:
            if seg["tag"] == "P" and any(abs(n) > len(track_segments) for n in seg["indices"]):
                raise ValueError(f"invalid path index in turnout {identity}")
    for obj in objects:
        for end in (seg for seg in obj["segments"] if seg["tag"] == "T"):
            other = by_id.get(end["neighbor"], {})
            if not any(seg["tag"] == "T" and seg["neighbor"] == obj["id"]
                       and math.hypot(seg["x"] - end["x"], seg["y"] - end["y"]) < 0.02
                       for seg in other.get("segments", [])):
                raise ValueError(f"unmatched link {obj['id']} -> {end['neighbor']}")


def read_parameters(path):
    """Read the actual custom turnout and structure library made by the designers."""
    raw = path.read_bytes()
    if not raw.endswith(b"\r\n"):
        raise ValueError("missing final newline in custom library")
    lines = raw[:-2].decode("cp1252").split("\r\n")
    parts, comments = [], []
    current = None
    for number, line in enumerate(lines, 1):
        try:
            if line.startswith("# ") and current is None:
                comments.append(line[2:])
            elif line == "\tEND" and current is not None:
                current = None
            elif line.startswith("\t") and current is not None:
                tag, _, data = line[1:].partition(" ")
                if tag not in CHILDREN[current["tag"]] or tag == "T":
                    raise ValueError(f"unknown library segment {tag!r}")
                current["segments"].append(parse_segment(tag, data))
            elif current is None:
                tag, _, data = line.partition(" ")
                if tag not in {"TURNOUT", "STRUCTURE"}:
                    raise ValueError(f"unknown library record {tag!r}")
                current = {"tag": tag, **fields("s:scale q:label", data), "segments": []}
                parts.append(current)
            else:
                raise ValueError("missing library part terminator")
        except ValueError as error:
            raise ValueError(f"line {number}: {error}") from error
    if current is not None:
        raise ValueError("unterminated library part")
    return {"format": "XTrkCad parameter library", "comments": comments, "parts": parts}


def read_bitmap(path):
    """Check the exact uncompressed indexed Windows BMP variant saved by 1.1.2."""
    raw = path.read_bytes()
    if len(raw) < 1078:
        raise ValueError("truncated bitmap")
    # 1.1.2 under Wine writes the file in text mode: a CR goes in before every LF byte.
    # The size in the header is the size without them.
    expanded = 0
    if struct.unpack_from("<I", raw, 2)[0] != len(raw):
        undone = raw.replace(b"\r\n", b"\n")
        if struct.unpack_from("<I", raw, 2)[0] == len(undone):
            expanded, raw = len(raw) - len(undone), undone
    magic, size, reserved1, reserved2, offset = struct.unpack_from("<2sIHHI", raw)
    info, width, height, planes, depth, compression, image_size, xppm, yppm, colors, important = (
        struct.unpack_from("<IiiHHIIiiII", raw, 14))
    if (magic, size, reserved1, reserved2, offset) != (b"BM", len(raw), 0, 0, 1078):
        raise ValueError("unknown bitmap file header")
    if (info, planes, depth, compression, colors) != (40, 1, 8, 0, 256):
        raise ValueError("unknown bitmap info header")
    row_size = (width + 3) & ~3
    if min(width, height) <= 0 or image_size != row_size * height or offset + image_size != size:
        raise ValueError("bitmap dimensions and data length disagree")
    palette = raw[54:offset]
    if any(palette[3::4]):
        raise ValueError("unexpected nonzero reserved palette byte")
    return {"format": "BMP", "width": width, "height": height, "depth": depth,
            "pixels_per_meter": [xppm, yppm], "important_colors": important,
            "palette_entries": len(palette) // 4, "pixel_bytes": image_size}


def rotate(x, y, angle):
    angle = math.radians(angle)
    return (x * math.cos(angle) + y * math.sin(angle),
            y * math.cos(angle) - x * math.sin(angle))


def point(record):
    return record["x"], record["y"]


def polar(origin, radius, angle):
    x, y = rotate(0, radius, angle)
    return origin[0] + x, origin[1] + y


def bearing(origin, end):
    return math.degrees(math.atan2(end[0] - origin[0], end[1] - origin[1])) % 360


def arc(origin, radius, start, sweep):
    steps = max(1, math.ceil(abs(sweep) / 3))
    return [polar(origin, radius, start + sweep * i / steps) for i in range(steps + 1)]


def joint(obj):
    start = -obj["l1"] if obj["s_curve"] else obj["l0"]
    stop = obj["l0"] if obj["s_curve"] else obj["l1"]
    points = []
    for i in range(33):
        along = start + (stop - start) * i / 32
        across = along ** 3 / (6 * obj["R"] * obj["L"])
        dx, dy = rotate(-across if obj["negate"] else across, along, obj["angle"])
        points.append((obj["x"] + dx, obj["y"] + dy))
    return points


def draw_paths(obj):
    tag = obj["tag"]
    segments = obj["segments"]
    if tag in {"STRAIGHT", "CURVE", "JOINT", "TURNTABLE"}:
        endpoints = [seg for seg in segments if seg["tag"] in {"E", "T"}]
        if tag == "STRAIGHT":
            return [(list(map(point, endpoints)), 0, 0)]
        if tag == "CURVE":
            first, last = map(point, endpoints)
            center = point(obj)
            start, end = bearing(center, first), bearing(center, last)
            return [(arc(center, obj["radius"], start, (end - start) % 360 or 360), 0, 0)]
        if tag == "JOINT":
            return [(joint(obj), 0, 0)]
        center, radius = point(obj), obj["radius"]
        return [(arc(center, radius, 0, 360), 0, 0),
                ([polar(center, radius, 270), polar(center, radius, 90)], 0, 0)]
    paths = []
    for seg in segments:
        if seg["tag"] in {"L", "L3", "S"}:
            vertices = [point(seg), (seg["x2"], seg["y2"])]
        elif seg["tag"] in {"A", "C"}:
            vertices = arc(point(seg), abs(seg["radius"]), seg["start"], seg["sweep"])
        else:
            continue
        transformed = []
        for x, y in vertices:
            dx, dy = rotate(x, y, obj["angle"])
            transformed.append((dx + obj["x"], dy + obj["y"]))
        paths.append((transformed, seg["color"], seg["width"]))
    return paths


def svg(layout):
    v4 = layout["version"] == 4
    mask = layout.get("visibility_mask", -1)
    paths, positions, labels = [], [], []
    for obj in layout["objects"]:
        if v4 and (not mask & (1 << obj["layer"]) or not obj.get("visible", -1)):
            continue
        if obj["tag"] == "TEXT":
            positions.append(point(obj))
            labels.append(obj)
        if obj["tag"] == "NOTE":
            x, y = point(obj)
            positions.append((x, y))
            paths.append(f'<rect x="{x:.6f}" y="{-y - 0.8:.6f}" width="0.6" height="0.8" '
                         'fill="none" stroke="black" stroke-width="0.09"/>')
        for vertices, color, width in draw_paths(obj):
            positions.extend(vertices)
            thickness = max(0.09, width / 96 if v4 else width)
            coords = " ".join(f"{x:.6f},{-y:.6f}" for x, y in vertices)
            paths.append(f'<polyline points="{coords}" fill="none" stroke="#{color:06x}" '
                         f'stroke-width="{thickness:.6f}"/>')
    room = layout.get("room")
    if room:
        min_x, max_x, min_y, max_y = 0, room["width"], 0, room["height"]
    elif positions:
        x, y = zip(*positions)
        min_x, max_x, min_y, max_y = min(x), max(x), min(y), max(y)
    else:
        min_x, max_x, min_y, max_y = 0, 1, 0, 1
    margin = 1.0
    box = (min_x - margin, -max_y - margin, max_x - min_x + 2 * margin, max_y - min_y + 2 * margin)
    text = [f'<text x="{item["x"]}" y="{-item["y"]}" font-size="{item["size"] / 8:.3f}" '
            f'font-family="sans-serif">{escape(item["text"])}</text>' for item in labels]
    dimensions = " ".join(f"{value:.6f}" for value in box)
    return "\n".join([f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{dimensions}" width="960">',
                      '<rect x="-100%" y="-100%" width="300%" height="300%" fill="white"/>',
                      *paths, *text, "</svg>", ""])


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("files", type=Path, nargs="+")
    mode = cli.add_mutually_exclusive_group()
    mode.add_argument("--json", action="store_true")
    mode.add_argument("--svg", action="store_true")
    args = cli.parse_args()
    if (args.json or args.svg) and len(args.files) != 1:
        cli.error("JSON and SVG output each take one input")
    failed = False
    for path in args.files:
        try:
            suffix = path.suffix.lower()
            bitmap = suffix == ".bmp"
            parameters = suffix in {".xtp", ".cus"}
            if bitmap:
                data = read_bitmap(path)
            elif parameters:
                data = read_parameters(path)
            else:
                data = read_layout(path)
            if args.svg:
                if bitmap or parameters:
                    raise ValueError("SVG export requires a layout or selection")
                print(svg(data), end="")
            elif args.json:
                print(json.dumps(data, indent=2))
            elif bitmap:
                print(f"{path.name}: BMP, {data['width']} x {data['height']} x {data['depth']}")
            elif parameters:
                print(f"{path.name}: custom library, {len(data['parts'])} definitions")
            else:
                print(f"{path.name}: VERSION {data['version']}, {len(data['objects'])} objects")
        except (UnicodeError, ValueError, OSError) as error:
            print(f"{path.name}: {error}", file=sys.stderr)
            failed = True
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
