#!/usr/bin/env python3
"""Read Paul Kunkel's 1994 Dizzy family of DOS survey files as JSON."""

import argparse
import json
import math
from pathlib import Path
import re
import struct


def lines(path):
    for number, line in enumerate(path.read_text(encoding="cp437").splitlines(), 1):
        line = line.rstrip("\x1a")
        if line.strip():
            yield number, line


def point(number, north, east, elevation, description):
    return {
        "number": number, "north": north, "east": east,
        "elevation": None if elevation == -9999 else elevation,
        "description": description.rstrip(" \x00"),
    }


def read_ascii(path):
    points = {}
    for number, line in lines(path):
        fields = line.split(",", 4)
        if len(fields) < 4:
            raise ValueError(f"{path.name}:{number}: incomplete coordinate")
        key = int(fields[0])
        if key in points or not 0 < key < 1000000:
            raise ValueError(f"{path.name}:{number}: duplicate or invalid point {key}")
        description = fields[4] if len(fields) == 5 else ""
        points[key] = point(key, *map(float, fields[1:4]), description)
    return {"format": "ASC", "points": points}


def read_cr5(path):
    data = path.read_bytes()
    record = struct.Struct("<iddd17s")
    if len(data) < 38 or (len(data) - 38) % record.size:
        raise ValueError("expected a 38-byte CR5 header followed by 45-byte records")
    last, first = struct.unpack_from("<ii", data, 30)
    points = {}
    unused = []
    for index, (key, north, east, elevation, desc) in enumerate(record.iter_unpack(data[38:])):
        if key == -1:
            unused.append(first + index if first > 0 else index)
        else:
            points[key] = point(key, north, east, elevation, desc.decode("cp437"))
    return {
        "format": "CR5", "name": data[:10].decode("cp437").rstrip(" \x00"),
        "header_extra_hex": data[10:30].hex(), "first": first, "last": last,
        "unused_slots": unused, "points": points,
    }


def read_mt(path):
    data = path.read_bytes()
    if not data.startswith(b"2CORD") or data[138:140] != b"\r\n":
        raise ValueError("expected a Dizzy 2CORD working file")
    last, first = map(int, data[5:17].decode("ascii").split(","))
    points = {}
    unused = []
    for key in range(first, last + 1):
        offset = 140 + 70 * (key - first)
        raw = data[offset:offset + 70]
        if len(raw) != 70:
            raise ValueError(f"incomplete working file at slot {key}")
        if b"\x00" in raw and not raw.strip(b" \r\n\x00"):
            unused.append(key)
            continue
        north, east, elevation, description = raw[:68].decode("cp437").split(",", 3)
        values = tuple(map(float, (north, east, elevation)))
        if values == (0, 0, -9999) and not description.strip():
            unused.append(key)
        else:
            points[key] = point(key, *values, description)
    return {
        "format": "MT", "header": data[:138].decode("cp437"),
        "first": first, "last": last, "unused_slots": unused, "points": points,
        "trailer_hex": data[140 + 70 * (last - first + 1):].hex(),
    }


def read_sequence(path):
    baselines = []
    comments = []
    for line_number, line in lines(path):
        code, marker, comment = line.partition("@")
        if marker:
            comments.append({"line": line_number, "text": comment.strip()})
        code = code.strip()
        if not code:
            continue
        if code.startswith("."):
            baselines.append({"line": line_number, "last_line": line_number, "sequence": []})
            code = code[1:].strip()
        if not baselines:
            raise ValueError(f"{path.name}:{line_number}: first baseline needs a period")
        baseline = baselines[-1]
        baseline["last_line"] = line_number
        code = re.sub(r"\s*\*\s*", "*", code)
        for token in filter(None, re.split(r"[ ,\t]+", code)):
            if "*" in token:
                start, end = map(int, token.split("*"))
                if not 0 < start <= end < 1000000:
                    raise ValueError(f"{path.name}:{line_number}: invalid range {token}")
                baseline["sequence"].extend(range(start, end + 1))
            else:
                baseline["sequence"].append(int(token))
    return {"format": "SEQ", "baselines": baselines, "comments": comments}


def read_pvi(path):
    entries = []
    for _, line in lines(path):
        station, elevation, length = map(float, line.split(","))
        entries.append({"station": station, "elevation": elevation, "curve_length": length})
    return {"format": "PVI", "entries": entries}


def read_sup(path):
    entries = []
    for _, line in lines(path):
        station, slope, side = line.split(",")
        entries.append({"station": float(station), "slope": float(slope), "side": int(side)})
    return {"format": "SUP", "entries": entries}


def read_pl5(path):
    records = []
    for _, line in lines(path):
        transfer = line.startswith(("PT ", "CR "))
        if transfer:
            code, values = line.split(None, 1)
            fields = values.split(",")
        else:
            code, *fields = line.split(",")
        if code == "PT":
            row = {"kind": "point", "point": int(fields[0])}
        elif code == "CR":
            if transfer:
                ends, radius, direction, sweep, *tail = fields
                start, end = ends.split("-")
            else:
                start, end, radius, sweep, direction, *tail = fields
            grade_in, grade_out, extra = map(float, tail)
            row = {
                "kind": "curve", "start": int(start), "end": int(end),
                "radius": float(radius), "sweep_flag": sweep, "turn": direction,
                "grade_in_percent": grade_in, "grade_out_percent": grade_out,
                "extra": extra,
            }
        else:
            records.append({"kind": "unknown", "raw": line})
            continue
        records.append({**row, "transfer_syntax": transfer})
    return {"format": "PL5", "records": records}


def station(major, minor):
    # Separate hundred and remainder fields in RD5.
    return 100 * float(major) + float(minor)


def azimuth_degrees(field):
    if float(field) == -1:
        return None
    degrees, _, fraction = field.partition(".")
    fraction = fraction.ljust(4, "0")
    minutes = int(fraction[:2])
    seconds = float(fraction[2:4] + "." + fraction[4:])
    return int(degrees) + minutes / 60 + seconds / 3600


def read_rd5(path):
    sections = []
    for _, line in lines(path):
        if len(line) == 52 and line[2:] == "+" * 50:
            sections.append({"code": line[:2], "records": []})
            continue
        if not sections:
            raise ValueError("RD5 record before first section header")
        code, *fields = line.split(",")
        row = {"code": code, "fields": fields}
        if code in {"HL", "HC"}:
            row.update(azimuth_degrees=azimuth_degrees(fields[0]))
            if code == "HL":
                row.update(length=float(fields[1]))
            else:
                row.update(radius=float(fields[1]), length=float(fields[2]), turn=fields[3])
        elif code in {"VG", "VC"}:
            row.update(length=float(fields[0]), grade_in_percent=float(fields[1]))
            if code == "VC":
                row.update(grade_out_percent=float(fields[2]))
        elif code in {"RT", "LT"}:
            row.update(station=station(*fields[:2]), template=fields[2])
        elif code in {"RS", "LS"}:
            row.update(
                start_station=station(*fields[:2]), end_station=station(*fields[2:4]),
                start_slope_percent=float(fields[4]), end_slope_percent=float(fields[5]),
                extra=float(fields[6]),
            )
        sections[-1]["records"].append(row)
    return {"format": "RD5", "sections": sections}


def read_roadline(path):
    records = []
    vertices = []
    name = None
    for line_number, line in lines(path):
        label, sep, value = line.partition("=")
        if not sep:
            raise ValueError(f"{path.name}:{line_number}: expected label=value")
        records.append([label, value])
        if label == "15":
            name = value
        elif label == "80":
            vertices.append({"station": float(value)})
        elif label in {"37", "38", "64", "81"} and vertices:
            field = {"37": "north", "38": "east", "64": "radius", "81": "spiral_a"}[label]
            vertices[-1][field] = float(value)
    return {"format": "roadline", "name": name, "vertices": vertices, "records": records}


def xy(p):
    return [p["east"], p["north"]]


def straight(start, end):
    return {"kind": "line", "start": start, "end": end, "length": math.dist(start, end)}


def circular(start, end, center, sweep):
    radius = math.dist(start, center)
    return {
        "kind": "arc", "start": start, "end": end, "center": center, "radius": radius,
        "sweep_degrees_ccw": math.degrees(sweep), "length": radius * abs(sweep),
    }


def heading(start, end):
    return math.atan2(end[1] - start[1], end[0] - start[0])


def arc_from_chord(start, end, radius, left, long):
    chord = math.dist(start, end)
    if chord == 0 or chord > 2 * radius + 0.002:
        raise ValueError("arc endpoints inconsistent with its radius")
    offset = math.sqrt(max(0, radius**2 - (chord / 2)**2))
    if left == long:
        offset = -offset
    angle = heading(start, end)
    center = [
        (start[0] + end[0]) / 2 - math.sin(angle) * offset,
        (start[1] + end[1]) / 2 + math.cos(angle) * offset,
    ]
    sweep = 2 * math.asin(min(1, chord / (2 * radius)))
    if long:
        sweep = math.tau - sweep
    return circular(start, end, center, sweep if left else -sweep)


def sequence_plan(sequence, points, start_station):
    if len(sequence) < 2 or sequence[0] <= 0:
        raise ValueError("baseline needs a positive start and an endpoint")
    current = xy(points[sequence[0]])
    segments = []
    index = 1
    while index < len(sequence):
        key = sequence[index]
        if key > 0:
            end = xy(points[key])
            segment = straight(current, end)
            index += 1
        else:
            center = xy(points[-key])
            next_key = sequence[index + 1]
            end = xy(points[abs(next_key)])
            radius = math.dist(current, center)
            if radius == 0 or not math.isclose(radius, math.dist(end, center), abs_tol=0.001):
                raise ValueError(f"radii disagree at control point {-key}")
            sweep = (heading(center, end) - heading(center, current)) % math.tau
            if next_key < 0 and math.dist(current, end) < 1e-6:
                sweep = math.tau  # PT on top of PC, negative: a full circle, counterclockwise
            elif (sweep > math.pi + 1e-9) != (next_key < 0):
                sweep -= math.tau
            segment = circular(current, end, center, sweep)
            segment["radius_point"] = -key
            index += 2
        segment["start_station"] = start_station
        start_station += segment["length"]
        segment["end_station"] = start_station
        segments.append(segment)
        current = end
    return segments


def point_list_plan(records, points):
    plan = []
    current = None
    for row in records:
        if row["kind"] == "point":
            next_point = row["point"]
            if current is not None and current != next_point:
                plan.append(straight(xy(points[current]), xy(points[next_point])))
        elif row["kind"] == "curve":
            start, next_point = row["start"], row["end"]
            if current is not None and current != start:
                plan.append(straight(xy(points[current]), xy(points[start])))
            p, q = xy(points[start]), xy(points[next_point])
            if row["radius"] == -1:
                plan.append(straight(p, q))
            elif math.dist(p, q) < 1e-6 and row["sweep_flag"] == "L":
                # A full circle: the list gives the radius but not where the centre is.
                plan.append({"kind": "full_circle", "start": p, "end": q, "radius": row["radius"],
                             "turn": row["turn"], "length": math.tau * row["radius"]})
            else:
                plan.append(arc_from_chord(
                    p, q, row["radius"], row["turn"] == "L", row["sweep_flag"] == "L",
                ))
        else:
            # Keep unknown records but do not connect a line across one.
            current = None
            continue
        current = next_point
    return plan


def roadline_plan(vertices):
    plan = []
    for first, last in zip(vertices, vertices[1:]):
        radius = first.get("radius", 0)
        start, end = xy(first), xy(last)
        distance = last["station"] - first["station"]
        if "spiral_a" in first:
            segment = {"kind": "spiral", "start": start, "end": end, "length": distance}
        elif radius:
            long = distance > math.pi * abs(radius) + 0.001
            segment = arc_from_chord(start, end, abs(radius), radius < 0, long)
        else:
            segment = straight(start, end)
        if radius and "spiral_a" not in first and abs(segment["length"] - distance) > 0.01:
            segment["warning"] = "arc between these vertices does not match the station difference"
        plan.append({**segment, "start_station": first["station"], "end_station": last["station"]})
    return plan


def rd5_plan(records, start, start_station):
    plan = []
    direction = None
    for row in records:
        if row["code"] not in {"HL", "HC"}:
            break
        if row["azimuth_degrees"] is not None:
            direction = math.pi / 2 - math.radians(row["azimuth_degrees"])
        if direction is None:
            raise ValueError("no initial RD5 azimuth")
        length = row["length"]
        if row["code"] == "HL":
            end = [start[0] + length * math.cos(direction), start[1] + length * math.sin(direction)]
            segment = straight(start, end)
        else:
            sign = 1 if row["turn"] == "L" else -1
            radius = row["radius"]
            center = [
                start[0] - sign * radius * math.sin(direction),
                start[1] + sign * radius * math.cos(direction),
            ]
            sweep = sign * length / radius
            radial = direction - sign * math.pi / 2 + sweep
            end = [center[0] + radius * math.cos(radial), center[1] + radius * math.sin(radial)]
            segment = circular(start, end, center, sweep)
            direction += sweep
        plan.append({**segment, "start_station": start_station, "end_station": start_station + length})
        start = end
        start_station += length
    return plan


READERS = {
    "asc": read_ascii, "cr5": read_cr5, "mt": read_mt, "seq": read_sequence,
    "pvi": read_pvi, "sup": read_sup, "pl5": read_pl5, "rd5": read_rd5,
    "rl": read_roadline, "roadline": read_roadline,
}


def companion(path):
    for suffix in ("asc", "cr5"):
        target = path.with_suffix("." + suffix).name.lower()
        match = next((item for item in path.parent.iterdir() if item.name.lower() == target), None)
        if match is not None:
            return match
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--format", choices=READERS, help="override filename extension")
    parser.add_argument("--points", type=Path, help="ASC or CR5 companion")
    parser.add_argument("--start-point", type=int, help="RD5 point ID to use as the origin")
    parser.add_argument("--start-station", type=float, help="station at first SEQ or RD5 point")
    args = parser.parse_args()
    path = args.file
    kind = args.format or path.suffix[1:].lower()
    try:
        if kind not in READERS:
            raise ValueError("unknown extension; specify --format")
        result = READERS[kind](path)
        point_file = args.points
        if point_file is None and (kind in {"seq", "pl5"} or args.start_point is not None):
            point_file = companion(path)
        points = None
        if point_file is not None:
            read_points = read_cr5 if point_file.suffix.lower() == ".cr5" else read_ascii
            points = read_points(point_file)["points"]
        if kind == "seq" and points is not None:
            for baseline in result["baselines"]:
                baseline["plan"] = sequence_plan(baseline["sequence"], points, args.start_station or 0)
        if kind == "pl5" and points is not None:
            result["plan"] = point_list_plan(result["records"], points)
            ids = set()
            for row in result["records"]:
                if row["kind"] == "point":
                    ids.add(row["point"])
                if row["kind"] == "curve":
                    ids.update((row["start"], row["end"]))
            result["points"] = {key: points[key] for key in sorted(ids)}
        if kind in {"rl", "roadline"}:
            result["plan"] = roadline_plan(result["vertices"])
        if kind == "rd5":
            if args.start_point is not None and points is None:
                raise ValueError("--start-point needs an ASC or CR5 companion")
            sections = {section["code"]: section["records"] for section in result["sections"]}
            templates = sections.get("XR", []) + sections.get("XL", [])
            origin = xy(points[args.start_point]) if args.start_point is not None else [0, 0]
            start_station = args.start_station
            if start_station is None:
                start_station = next((row["station"] for row in templates if "station" in row), 0)
            result["plan_origin"] = "local" if args.start_point is None else args.start_point
            result["plan"] = rd5_plan(sections.get("HR", []), origin, start_station)
        print(json.dumps(result, indent=2, allow_nan=False))
    except (IndexError, KeyError, OSError, TypeError, ValueError, ZeroDivisionError) as error:
        parser.exit(1, f"{path}: {error}\n")


if __name__ == "__main__":
    main()
