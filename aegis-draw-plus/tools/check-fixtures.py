import importlib.util
from pathlib import Path
import re
import struct
import sys

root = Path(sys.argv[1])
reader_path = root.parent / "notes" / "tools" / "read-draw-plus.py"
spec = importlib.util.spec_from_file_location("aegis_reader", reader_path)
reader = importlib.util.module_from_spec(spec)
spec.loader.exec_module(reader)
counts = {
    "EMPTY": 0, "LINE": 1, "BOX": 2, "FORMS": 7, "MARKS": 9,
    "LAYER": 10, "STYLE": 12, "GROUPED": 12, "PLACED": 13, "BRACKET": 4,
    "EDITBASE": 2, "ARRAYED": 4, "NUMEDIT": 5, "SHEET": 5, "ROWONE": 3,
    "COPYBOX": 3, "REFLECT": 6, "PARTFORM": 12, "CURVES": 2,
}
drawings = {}


def check_bitmap(name, height):
    bitmap = (root / f"{name}.hpic").read_bytes()
    assert bitmap[:4] == b"FORM" and bitmap[8:12] == b"ILBM", name
    assert len(bitmap) == struct.unpack_from(">I", bitmap, 4)[0] + 8, name
    chunks = {}
    offset = 12
    while offset < len(bitmap):
        tag, size = struct.unpack_from(">4sI", bitmap, offset)
        start = offset + 8
        end = start + size
        assert tag not in chunks and end <= len(bitmap), (name, tag)
        assert size % 2 == 0 or bitmap[end] == 0, (name, tag, "padding")
        chunks[tag] = bitmap[start:end]
        offset = end + size % 2
    assert set(chunks) == {b"BMHD", b"CMAP", b"BODY"}, name
    header = chunks[b"BMHD"]
    assert struct.unpack_from(">HH", header) == (640, height), name
    assert header[8:11] == bytes([4, 0, 1]), name
    assert len(chunks[b"CMAP"]) == 48, name
    body = chunks[b"BODY"]
    position = 0
    for _ in range(height * 4):
        row = 0
        while row < 80:
            run = body[position]
            position += 1
            if run < 128:
                length = run + 1
                position += length
            elif run > 128:
                length = 257 - run
                position += 1
            else:
                continue
            row += length
        assert row == 80 and position <= len(body), (name, row, position)
    assert body[position:] == (b"\x00" if position % 2 else b""), (name, position, len(body))
    return len(bitmap)


for name, count in counts.items():
    contents = (root / name).read_bytes()
    drawing = reader.Reader(contents.decode("ascii")).read()
    assert drawing["name"] == name, name
    assert len(drawing["entities"]) == count, (name, len(drawing["entities"]))
    expected_bounds = [-10, -5, 180, 105] if name == "SHEET" else [0, 0, 168, 120]
    assert drawing["drawing_bounds"] == expected_bounds, name
    assert drawing["scale_field"] == (2 if name == "SHEET" else 1), name
    drawings[name] = drawing
    assert re.fullmatch(rb'[\x09\x0a\x20-\x7e]+', contents), name
    strings = [
        entry.decode("ascii") for entry in re.findall(rb'"([^"]*)"', contents)
    ]
    assert set(strings) <= {name, "TAB", "CLIP"}, (name, strings)

    bitmap_size = check_bitmap(name, 200)
    plot = (root / f"{name}.hpgl").read_bytes()
    assert plot.endswith(b"SP;PU;\n"), name
    instructions = plot.strip().split(b";")
    assert instructions.pop() == b"", name
    pen_coordinates = 0
    for instruction in instructions:
        command = instruction.strip()
        assert re.fullmatch(rb'(?:LT|SP|PU|PD|PA)(?:\s+-?\d+(?:,-?\d+)?)?', command), (
            name, command
        )
        pen_coordinates += command.startswith(b"PA ")
    assert bool(pen_coordinates) == bool(count), (name, pen_coordinates)
    print(f"{name:8} {count:2} entities   {bitmap_size:5} bitmap bytes   {pen_coordinates:4} plot coordinates")

check_bitmap("EDITBASE-hires", 400)

standalone = reader.Reader((root / "CLIP.part").read_bytes().decode("ascii")).read()
assert standalone["name"] == "CLIP" and len(standalone["entities"]) == 1
for file, count in (("GROUPED", 1), ("PLACED", 2)):
    grouped = reader.Reader((root / file).read_bytes().decode("ascii")).read()
    assert grouped["parts"][0]["entities"] == standalone["entities"]
    assert sum(entity.get("part") == "CLIP" for entity in grouped["entities"]) == count
assert re.fullmatch(rb'Part List for GROUPED\n\nCLIP +# +1\n', (root / "CLIP.LST").read_bytes())

assert drawings["SHEET"]["entities"] == drawings["NUMEDIT"]["entities"]
assert sorted(e["bounds"] for e in drawings["ARRAYED"]["entities"] if e["type"] == "path") == [
    [20, 15, 40, 25], [50, 30, 70, 40], [80, 45, 100, 55],
]
exact_line = next(e for e in drawings["NUMEDIT"]["entities"] if e["bounds"][0] == 110)
assert sorted(exact_line["points"]) == [[110, 25], [129.486, 36.25]]
b1 = [e for e in drawings["ROWONE"]["entities"] if e["layer"] == 26]
assert len(b1) == 1 and sorted(b1[0]["points"]) == [[100, 42], [120, 49]]
assert any(e["bounds"] == [100, 60, 120, 70] for e in drawings["COPYBOX"]["entities"])
reflected = next(e for e in drawings["REFLECT"]["entities"] if e["bounds"][2] == 160)
assert sorted(reflected["points"]) == [[140.514, 36.25], [160, 25]]
partform = drawings["PARTFORM"]
assert partform["parts"][0]["bounds"] == standalone["bounds"]
instance = next(e for e in partform["entities"] if e.get("part") == "CLIP")
assert instance["scale"] == [0.500001, 0.999996]
assert instance["angle"] == 0.523596
straight, smooth = sorted(drawings["CURVES"]["entities"], key=lambda e: e["bounds"][0])
assert straight["flags_field"] == 0 and smooth["flags_field"] == 2
assert sorted(smooth["points"]) == sorted([x + 80, y] for x, y in straight["points"])

palette = (root / "TINT.hcol").read_bytes()
assert palette[:20] == b"FORM\0\0\0XILBMBMHD\0\0\0\x14"
assert palette[40:48] == b"CMAP" + struct.pack(">I", 48) and len(palette) == 96
base_settings = (root / "SETBASE").read_text("ascii").split()
grid_settings = (root / "SETGRID").read_text("ascii").split()
assert base_settings[0] == grid_settings[0] == "111786"
assert base_settings[:-7] == grid_settings[:-7]
assert base_settings[-7:-5] == ["5.00000", "5.00000"]
assert grid_settings[-7:-5] == ["10.0000", "7.00000"]
assert base_settings[-5:] == grid_settings[-5:]

other_plots = {
    "epson": (b"DF", b"DF", rb"(?:LT\d|SP \d+|(?:MA|DA) -?\d+,-?\d+)", b"DA "),
    "pixy": (b"B60", b"H", rb"(?:L\d|J\d+|[MD]-?\d+,-?\d+)", b"D"),
    "dmp": (b";:HA", b"UH", rb"(?:L\d|P\d+,|A[UD] -?\d+,-?\d+,)", b"AD "),
}
for suffix, (header, trailer, instruction, pen_down) in other_plots.items():
    lines = (root / f"EDITBASE.{suffix}").read_bytes().splitlines()
    assert lines[0] == header and lines[-1] == trailer, suffix
    assert all(re.fullmatch(instruction, line.rstrip()) for line in lines[1:-1]), suffix
    assert any(line.startswith(pen_down) for line in lines[1:-1]), suffix
