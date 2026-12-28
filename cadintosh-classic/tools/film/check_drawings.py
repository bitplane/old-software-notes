"""Check the delivered CADintosh native, stationery, and R12 DXF geometry."""
from collections import Counter
from pathlib import Path
import struct
import sys
from zipfile import ZipFile


def dxf_entities(data):
    pairs = zip(*[iter(data.decode("ascii").splitlines())] * 2, strict=True)
    entities = []
    for code, value in pairs:
        code = int(code)
        value = value.strip()
        if code == 0:
            entities.append((value, {}))
        elif entities:
            entities[-1][1][code] = value
    return entities


def check_dxf(data):
    entities = dxf_entities(data)
    block_circles, end_circles = [], []
    for kind, values in entities:
        if kind == "CIRCLE":
            assert float(values[40]) == 3.0
            center = float(values[10]), float(values[20])
            (block_circles if values[8] == "0" else end_circles).append(center)
    inserts = [values for kind, values in entities if kind == "INSERT"]
    assert len(inserts) == 8
    centers = end_circles.copy()
    for values in inserts:
        assert values[2].lower() == "pitch5"
        assert all(float(values.get(code, default)) == default
                   for code, default in ((41, 1), (42, 1), (50, 0)))
        x, y = float(values[10]), float(values[20])
        centers.extend((x + dx, y + dy) for dx, dy in block_circles)
    assert sorted(centers) == sorted((x, y) for y in (25, 65) for x in range(24, 277, 12))
    corners = {(float(v[10]), float(v[20]), float(v[40])) for k, v in entities if k == "ARC"}
    assert corners == {(x, y, 8) for x in (8, 292) for y in (8, 82)}
    counts = Counter(kind for kind, _ in entities)
    assert counts["DIMENSION"] == 6


def check_native(data, with_areas):
    assert data.startswith(bytes.fromhex("0000001003500904"))
    assert struct.unpack_from(">8I", data, 0x5456) == (0, 9, 8, 6, 8, 1, 1, 0)
    assert b"Horseshoe scorekeeper" in data
    assert b"44 holes dia 6" in data and b"pitch5" in data
    region = (-40, -38, 310, 128) if with_areas else (0, 0, 0, 0)
    for offset in (0x8A6, 0x8C6):
        assert struct.unpack_from(">4d", data, offset) == region


def finder_info(sidecar):
    assert struct.unpack_from(">II", sidecar) == (0x00051607, 0x00020000)
    entries = struct.unpack_from(">H", sidecar, 24)[0]
    for i in range(entries):
        kind, offset, size = struct.unpack_from(">III", sidecar, 26 + i*12)
        if kind == 9:
            return sidecar[offset:offset + size]
    raise ValueError("Missing Finder information")


def check_iges(data, rounded):
    records = data.splitlines()
    assert records[0][72:73] == b"S"
    counts = Counter(int(line[:8]) for line in records
                     if line[72:73] == b"D" and int(line[73:80]) % 2)
    assert counts[408] == 8
    assert counts[100] == (13 if rounded else 9)
    assert counts[110] == (4 if rounded else 0)


def main():
    with ZipFile(Path(sys.argv[1])) as archive:
        assert archive.testzip() is None
        native = "scorekeeper.cad"
        native_path, = (name for name in archive.namelist()
                        if name.endswith("/" + native))
        folder = native_path.rsplit("/", 1)[0]
        stationery = "scorekeeper-stationery.cad"
        for name in (native, stationery):
            check_native(archive.read(f"{folder}/{name}"), name == stationery)
            info = finder_info(archive.read(f"__MACOSX/{folder}/._{name}"))
            flags = struct.unpack_from(">H", info, 8)[0]
            assert bool(flags & 0x0800) == (name == stationery)
        check_dxf(archive.read(f"{folder}/scorekeeper.DXF"))
        check_iges(archive.read(f"{folder}/scorekeeper.IGS"), rounded=False)
        check_iges(archive.read(f"{folder}/scorekeeper-r8.igs"), rounded=True)
    print("44 hole centers/radii, four R8 corners, eight symbols, six dimensions, stationery flag, and both IGES copies verified")


if __name__ == "__main__":
    main()
