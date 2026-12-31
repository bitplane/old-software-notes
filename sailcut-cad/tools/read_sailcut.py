#!/usr/bin/env python3
"""Read Sailcut CAD 1.2.4 definitions, rigs and the files its export menus write."""

import argparse
import json
import math
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from html import escape
from pathlib import Path


SIDES = ("left", "top", "right", "bottom")
CUT_SIDES = tuple("cut" + side.capitalize() for side in SIDES)
PANEL = re.compile(r"===== CPanel : (\d+) ====")
SECTION = re.compile(r"== (CPanelLabel|CSide) : (\w+) ==")


def real(value):
    number = float(value)
    if not math.isfinite(number):
        raise ValueError(f"Non-finite coordinate or parameter: {value}")
    return number


def triple(values):
    x, y, z = values
    return real(x), real(y), real(z)


def named_children(element):
    values = {}
    for child in element:
        name = child.get("name")
        if name is None or name in values:
            raise ValueError(f"Missing or duplicate name in {element.tag}: {name!r}")
        values[name] = xml_value(child)
    return values


def xml_value(element):
    tag = element.tag
    if tag in {"real", "int", "string", "enumSailType", "enumSailCut", "enumRigSailType"}:
        value = element.attrib["value"]
        return {"real": real, "int": int}.get(tag, str)(value)
    if tag == "vector":
        items = named_children(element)
        size = int(element.attrib["size"])
        if size != len(items) or any(str(i) not in items for i in range(size)):
            raise ValueError(f"Invalid vector {element.get('name')!r}")
        return [items[str(i)] for i in range(size)]
    if tag in {"CPoint3d", "CVector3d"}:
        item = named_children(element)
        return item["x"], item["y"], item["z"]
    if tag == "CSide":
        return named_children(element)["point"]
    if tag in {"CSailDef", "CSailMould", "CProfile", "CSail",
               "CPanel", "CRigDef", "CRigSail", "CPrefs"}:
        return named_children(element)
    return {"tag": tag, "attributes": element.attrib,
            "text": element.text, "children": [xml_value(ch) for ch in element]}


def read_xml(data):
    root = ET.fromstring(data)
    if root.tag != "CSailDoc" or len(root) != 1:
        raise ValueError("Expected one object in CSailDoc")
    obj = root[0]
    kind = {"CSailDef": "sail definition", "CSail": "sampled sail",
            "CRigDef": "rig", "CPrefs": "preferences"}[obj.tag]
    return {"format": kind, **xml_value(obj)}


def read_text(lines):
    result = {"format": "panel text", "sailID": lines[0], "panel": []}
    index = 1
    while index < len(lines):
        if not lines[index].strip():
            index += 1
            continue
        match = PANEL.fullmatch(lines[index])
        if not match or int(match[1]) != len(result["panel"]):
            raise ValueError(f"Expected next CPanel at line {index + 1}")
        panel = {"label": {}}
        result["panel"].append(panel)
        index += 1
        while index < len(lines) and (section := SECTION.fullmatch(lines[index])):
            record, name = section.groups()
            index += 1
            if record == "CPanelLabel":
                value = lines[index]
                if name in {"height", "color"}:
                    value = int(value)
                elif name in {"origin", "direction"}:
                    value = triple(value.split())
                panel["label"][name] = value
                index += 1
            else:
                points = []
                while index < len(lines) and lines[index].startswith("#"):
                    number, *coordinates = lines[index].split()
                    if int(number[1:]) != len(points):
                        raise ValueError(f"Unexpected point index at line {index + 1}")
                    points.append(triple(coordinates))
                    index += 1
                panel[name] = points
        if any(side not in panel for side in SIDES):
            raise ValueError("Panel is missing a finished side")
        cut_count = sum(side in panel for side in CUT_SIDES)
        if cut_count not in (0, 4):
            raise ValueError("Panel has an incomplete cut outline")
        panel["hasHems"] = int(bool(cut_count))
    return result


def read_carlson(lines):
    result = {"format": "Carlson SP4", "header": lines[0], "panel": []}
    index = 1
    while index < len(lines) and lines[index] != "EOF":
        marker, name, color, x, y, angle, height = lines[index].split(", ")
        if marker != "panel":
            raise ValueError(f"Expected Carlson panel at line {index + 1}")
        panel = {"label": {"name": name, "color": int(color), "origin": triple((x, y, 0)),
                           "angle": real(angle), "height": int(height)}}
        result["panel"].append(panel)
        index += 1
        for contour in ("draw", "cut"):
            marker, count = lines[index].split()
            if marker != contour or int(count) < 0:
                raise ValueError(f"Expected Carlson {contour} at line {index + 1}")
            index += 1
            end = index + int(count)
            panel[contour] = [triple((*line.split(), 0)) for line in lines[index:end]]
            index = end
    if index != len(lines) - 1 or lines[index] != "EOF":
        raise ValueError("Missing or misplaced Carlson EOF")
    return result


def dxf_records(lines):
    if len(lines) % 2:
        raise ValueError("Unpaired DXF group code")
    kind, fields = None, None
    for code, value in zip(lines[::2], lines[1::2]):
        code = int(code)
        if code == 0:
            if kind is not None:
                yield kind, fields
            kind, fields = value.strip(), {}
        elif fields is not None:
            fields[code] = value.strip()
    if kind is not None:
        yield kind, fields


def dxf_point(fields, offset=0):
    return triple((fields[10 + offset], fields[20 + offset], fields.get(30 + offset, "0")))


def read_dxf(lines):
    result = {"format": "Sailcut DXF", "entities": []}
    kind = None
    section, polyline = None, None
    for kind, fields in dxf_records(lines):
        if kind == "SECTION":
            section = fields[2]
        elif kind == "ENDSEC":
            if polyline is not None:
                raise ValueError("Missing DXF SEQEND")
            section = None
        elif section == "ENTITIES":
            if kind == "POLYLINE" and polyline is None:
                polyline = {"type": kind, "layer": fields[8],
                            "color": int(fields[62]), "points": []}
            elif kind == "VERTEX" and polyline is not None:
                polyline["points"].append(dxf_point(fields))
            elif kind == "SEQEND" and polyline is not None:
                result["entities"].append(polyline)
                polyline = None
            elif kind == "3DFACE" and polyline is None:
                result["entities"].append({"type": kind, "layer": fields[8],
                                           "points": [dxf_point(fields, i) for i in range(4)]})
            else:
                raise ValueError(f"Unexpected Sailcut DXF entity {kind}")
    if kind != "EOF" or section is not None:
        raise ValueError("Incomplete DXF")
    return result


def read(path):
    data = Path(path).read_bytes()
    if data.lstrip().startswith((b"<", b"\xef\xbb\xbf<")):
        return read_xml(data)
    lines = data.decode("utf-8", errors="surrogateescape").splitlines()
    if not lines:
        raise ValueError("Empty file")
    if lines[0].startswith("Sailcut Carlson plotter development:"):
        return read_carlson(lines)
    if lines[0].strip() in {"999", "0"}:
        return read_dxf(lines)
    return read_text(lines)


def summary(drawing):
    result = {"format": drawing["format"]}
    if "sailID" in drawing:
        result["sailID"] = drawing["sailID"]
    if "sailCut" in drawing:
        for name in ("sailType", "sailCut", "clothW", "seamW", "leechHemW", "hemsW"):
            result[name] = drawing[name]
    if "panel" in drawing:
        result["panels"] = len(drawing["panel"])
        result["panels_with_cut_outline"] = sum(
            bool(panel.get("hasHems", "cut" in panel)) for panel in drawing["panel"])
        # wing sails carry unused records with every coordinate zero
        result["empty_panels"] = sum(
            not any(v for key, side in panel.items() if key in (*SIDES, "draw") for q in side for v in q)
            for panel in drawing["panel"])
    if "rigsail" in drawing:
        result["sails"] = [
            {"filename": sail["filename"], "origin": sail["origin"],
             "type": sail["type"], **summary({"format": "sampled sail", **sail["sail"]})}
            for sail in drawing["rigsail"]
        ]
    if "entities" in drawing:
        result["entities"] = Counter(entity["type"] for entity in drawing["entities"])
    return result


def preview_paths(drawing):
    if "entities" in drawing:
        return [(entity["points"], "cut" if entity.get("color") == 1 else "draw",
                 entity["type"] == "3DFACE") for entity in drawing["entities"]]
    if "panel" not in drawing:
        raise ValueError("Preview needs a sampled sail, panel text, SP4 or DXF")
    paths = []
    offset = 0
    for panel in drawing["panel"]:
        if "draw" in panel:
            outlines = [(panel["draw"], "draw"), (panel["cut"], "cut")]
        else:
            outlines = [(panel[side], "draw") for side in SIDES]
            outlines += [(panel[side], "cut") for side in CUT_SIDES if side in panel]
        coords = [point for points, _ in outlines for point in points]
        flat = all(z == 0 for _, _, z in coords)
        if flat:
            ys = [y for _, y, _ in coords]
            base = min(ys)
            outlines = [([(x, y - base + offset, z) for x, y, z in points], role)
                        for points, role in outlines]
            offset += max(ys) - base + 45
        paths.extend((points, role, False) for points, role in outlines)
    return paths


def svg(drawing, title):
    paths = [([(x + .55 * z, -y - .28 * z) for x, y, z in xyz], role, face)
             for xyz, role, face in preview_paths(drawing) if xyz]
    if not paths:
        raise ValueError("No geometry to preview")
    points = [point for path, _, _ in paths for point in path]
    xs, ys = zip(*points)
    scale = min(790 / max(max(xs) - min(xs), 1), 520 / max(max(ys) - min(ys), 1))
    origin_x = (min(xs) + max(xs)) / 2
    origin_y = (min(ys) + max(ys)) / 2
    result = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="900" height="670" viewBox="0 0 900 670">',
        '<rect width="900" height="670" fill="white"/>',
        f'<text x="30" y="37" font-size="21" font-family="DejaVu Sans">{escape(title)}</text>',
    ]
    for path, role, face in paths:
        coords = " ".join(f"{450 + (x - origin_x)*scale:.2f},{333 + (y - origin_y)*scale:.2f}"
                          for x, y in path)
        tag = "polygon" if face else "polyline"
        color = "#bb312e" if role == "cut" else "#21578b"
        fill = "#dbe9f4" if face else "none"
        result.append(f'<{tag} points="{coords}" fill="{fill}" stroke="{color}" stroke-width="1.1"/>')
    result += ['<text x="30" y="644" font-size="14" font-family="DejaVu Sans">'
               'Blue: finished edges or 3D faces. Red: cut edges.</text>', "</svg>"]
    return "\n".join(result) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--summary", action="store_true")
    mode.add_argument("--svg", action="store_true", help="write a geometry preview to stdout")
    args = parser.parse_args()
    try:
        drawing = read(args.file)
        if args.svg:
            sys.stdout.write(svg(drawing, args.file.name))
        else:
            print(json.dumps(summary(drawing) if args.summary else drawing, indent=2))
    except (OSError, ValueError, ET.ParseError, IndexError, KeyError) as error:
        parser.exit(1, f"{args.file.name}: {error}\n")


if __name__ == "__main__":
    main()
