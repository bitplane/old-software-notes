#!/usr/bin/env python3
"""Read QuikGrid QG and its raster, XYZ and geometry exports into JSON."""

import argparse
import json
import re
import struct
from math import isfinite
from pathlib import Path


def number(token):
    value = float(token)
    if not isfinite(value):
        raise ValueError(f"non-finite number: {token}")
    return value


def grid(x, y, rows, **metadata):
    if len(x) < 2 or len(y) < 2:
        raise ValueError("a grid needs at least two positions on each axis")
    return {"x": x, "y": y, "z_rows": rows, **metadata}


def read_qg(path):
    """Return explicit axes and a matrix in their order, indexed [y][x]."""
    with path.open(encoding="ascii") as source:
        header = source.readline().split()
        if len(header) not in (2, 3, 4) or (
            len(header) == 4 and header[3].lower() != "latlondata"
        ):
            raise ValueError("expected nx ny [offset [LatLonData]]")
        nx, ny = map(int, header[:2])
        offset = number(header[2]) if len(header) >= 3 else 0.0
        data = source.read().split()
    if nx < 2 or ny < 2 or len(data) != nx + ny + nx * ny:
        raise ValueError("axis/sample counts do not match the QG header")
    values = list(map(number, data))
    x, y, raw = values[:nx], values[nx:nx + ny], values[nx + ny:]
    decoded = [value - offset if value >= 0 else None for value in raw]
    return grid(x, y, [decoded[row::ny] for row in range(ny)],
                latlon=len(header) == 4, z_offset=offset)


def uniform(first, last, count):
    if count < 2:
        raise ValueError("expected at least two positions on each axis")
    return [first + (last - first) * i / (count - 1) for i in range(count)]


def read_grd(path, undefined=-99999.0):
    """Read QuikGrid's Surfer DSAA variant with the selected export null."""
    tokens = path.read_text(encoding="ascii").split()
    if len(tokens) < 9 or tokens[0] != "DSAA":
        raise ValueError("expected a Surfer DSAA grid header")
    nx, ny = map(int, tokens[1:3])
    west, east, south, north, minimum, maximum = map(number, tokens[3:9])
    if nx < 2 or ny < 2 or len(tokens) != 9 + nx * ny:
        raise ValueError("sample count does not match the DSAA header")
    decoded = [None if z == undefined else z for z in map(number, tokens[9:])]
    return grid(uniform(west, east, nx), uniform(south, north, ny),
                [decoded[i:i + nx] for i in range(0, len(decoded), nx)],
                z_extent=[minimum, maximum], null_value=undefined)


def read_ers(path):
    """Read the two single-band ER Mapper variants produced by QuikGrid."""
    fields = {}
    for line in path.read_text(encoding="ascii").splitlines():
        match = re.fullmatch(r'\s*(\w+)\s*=\s*(.*?)\s*', line)
        if match:
            key, value = match.groups()
            fields[key.lower()] = value.strip('"')
    if (fields["datasettype"] != "ERStorage" or
            fields["celltype"] != "IEEE4ByteReal" or
            fields["nrofbands"] != "1" or fields["rotation"] != "0:0:0.0"):
        raise ValueError("expected an unrotated single-band QuikGrid float raster")
    nx, ny = int(fields["nrofcellsperline"]), int(fields["nroflines"])
    byte_order = {"LSBFirst": "<", "MSBFirst": ">"}[fields["byteorder"]]
    dx, dy = number(fields["xdimension"]), number(fields["ydimension"])
    undefined = number(fields["nullcellvalue"])
    if fields["coordinatetype"] == "EN" and fields["projection"] == "LOCAL":
        west = number(fields["eastings"]) + dx / 2
        north = number(fields["northings"]) - dy / 2
        south = north - (ny - 1) * dy
    elif fields["coordinatetype"] == "RAW" and fields["projection"] == "RAW":
        west, south = number(fields["metersx"]), number(fields["metersy"])
    else:
        raise ValueError("unsupported ER Mapper registration convention")
    data = path.with_suffix("").read_bytes()
    if nx < 2 or ny < 2 or len(data) != 4 * nx * ny:
        raise ValueError("companion raster size does not match the ERS header")
    raw = struct.unpack(f"{byte_order}{nx * ny}f", data)
    decoded = [None if z == undefined else z for z in raw]
    rows = [decoded[i:i + nx] for i in range(0, len(decoded), nx)]
    return grid(uniform(west, west + (nx - 1) * dx, nx),
                uniform(south, south + (ny - 1) * dy, ny), rows[::-1],
                datum=fields["datum"], projection=fields["projection"],
                coordinate_type=fields["coordinatetype"], null_value=undefined)


def read_xyz(path):
    """Read metric XYZ output, keeping a comment on each measured point."""
    points = []
    for line in path.read_text(encoding="cp1252").splitlines():
        fields = line.split(maxsplit=3)
        if fields:
            comment = fields[3] if len(fields) == 4 else ""
            if fields[0][:1] in "NS" and fields[1][:1] in "EW":
                # Lat/Lon save: minutes are not zero padded (N456 = 45 deg 6 min), so
                # degrees and minutes cannot be split safely. Keep the tokens.
                points.append({"lat": fields[0], "lon": fields[1],
                               "z": number(fields[2]), "comment": comment})
                continue
            x, y, z = map(number, fields[:3])
            points.append({"xyz": [x, y, z], "comment": comment})
    return points


def read_dxf(path):
    """Read the entity-only DXF dialect emitted by QuikGrid."""
    lines = path.read_text(encoding="cp1252").splitlines()
    if len(lines) % 2:
        raise ValueError("missing DXF group value")
    entities = []
    in_entities = False
    kind = None
    fields = {}
    for code, value in zip(lines[::2], lines[1::2]):
        code = int(code)
        if code == 2 and value.strip() == "ENTITIES":
            in_entities = True
        elif in_entities and code == 0:
            if kind is not None:
                entities.append({"type": kind, "groups": fields})
            kind = value.strip()
            fields = {}
            if kind == "ENDSEC":
                return entities
        elif in_entities and kind is not None:
            fields.setdefault(code, []).append(value.strip() if code != 1 else value)
    raise ValueError("unterminated or missing DXF ENTITIES section")


def read_wrl(path):
    """Read QuikGrid's VRML 1.0 Coordinate3 and indexed geometry layout."""
    source = path.read_text(encoding="ascii")
    if not source.startswith("#VRML V1.0 ascii"):
        raise ValueError("expected QuikGrid's VRML 1.0 ASCII export")
    source = re.sub(r"#[^\n]*", "", source)
    coordinates = re.search(r"Coordinate3\s*\{\s*point\s*\[([^]]*)\]", source)
    if coordinates is None:
        raise ValueError("missing Coordinate3 points")
    values = list(map(number, coordinates[1].replace(",", " ").split()))
    if len(values) % 3:
        raise ValueError("incomplete VRML point")
    points = [values[i:i + 3] for i in range(0, len(values), 3)]
    elements = []
    color = [0.8, 0.8, 0.8]
    geometry = re.compile(r"diffuseColor\s+([\d.eE+\-\s]+)|"
                          r"Indexed(Face|Line)Set\s*\{\s*coordIndex\s*\[([^]]*)\]")
    for match in geometry.finditer(source, coordinates.end()):
        rgb, kind, raw = match.groups()
        if rgb:
            color = list(map(number, rgb.split()))
            continue
        runs = [[]]
        for index in map(int, raw.replace(",", " ").split()):
            if index == -1:
                runs.append([])
            elif 0 <= index < len(points):
                runs[-1].append(index)
            else:
                raise ValueError("VRML index outside the coordinate list")
        elements.extend({"type": kind.lower(), "indices": run, "rgb": color}
                        for run in runs if run)
    return {"points": points, "elements": elements}


READERS = {
    ".qg": read_qg, ".grd": read_grd, ".ers": read_ers, ".xyz": read_xyz,
    ".dxf": read_dxf, ".3df": read_dxf, ".wrl": read_wrl,
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--grd-null", type=float, default=-99999.0,
                        help="undefined value selected when exporting DSAA")
    args = parser.parse_args()
    try:
        suffix = args.file.suffix.lower()
        result = (read_grd(args.file, args.grd_null) if suffix == ".grd"
                  else READERS[suffix](args.file))
        print(json.dumps(result, indent=2, allow_nan=False))
    except (OSError, ValueError, KeyError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
