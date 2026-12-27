#!/usr/bin/env python3
"""Check the master and the authentic CAD outputs and prepare review images."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re
import runpy
import subprocess

from PIL import Image, ImageDraw


def run(*args, **kw):
    return subprocess.run(args, check=True, **kw)


OUTLINE = [(20, 43), (176, 43), (176, 50), (198, 50), (206, 58), (206, 70),
           (198, 78), (176, 78), (176, 85), (20, 85), (20, 43)]
HOLES = {(48, 64, 3), (88, 64, 6), (128, 64, 9)}
LABELS = {"SEED METERING SLIDE": (113, 117), "DIA 6": (48, 29),
          "DIA 12": (88, 29), "DIA 18": (128, 29), "ALL IN MM": (182, 29)}


def native(path, reader_path):
    reader = runpy.run_path(str(reader_path))
    parsed = reader["read"](path.read_bytes())
    objects = parsed["objects"]
    if path.suffix == ".ulb":
        groups = [group for group in parsed["attributes"] if group["kind"] == "GRPI"]
        assembly = next(group for group in groups if group["name"] == "Metering_Slide")
        assert {item["group"] for item in objects} == {assembly["id"]}
    assert Counter(item["kind"] for item in objects) == {"line": 18, "text": 7, "ellipse": 3}
    assert [(tuple(item["start"]), tuple(item["end"])) for item in objects[:10]] == list(
        zip(OUTLINE, OUTLINE[1:]))
    holes = set()
    for item in objects:
        if item["kind"] == "ellipse":
            rx, ry = item["radii"]
            assert rx == ry
            assert abs(item["angles"][1] - 6.2831853) < 0.00001
            holes.add((*item["center"], rx))
    assert holes == HOLES
    labels = [item for item in objects if item["kind"] == "text"]
    assert {item["text"]: tuple(item["position"]) for item in labels
            if item["text"] != "40.0"} == LABELS
    assert {tuple(item["position"]) for item in labels
            if item["text"] == "40.0"} == {(68, 98.5), (108, 98.5)}
    print(f"{path.name}: 10 perimeter edges, 8 dimension/witness lines, 3 circles, 7 labels")


def dxf(path):
    rows = path.read_text(encoding="latin1").splitlines()
    assert len(rows) % 2 == 0
    pairs = [(code.strip(), value.strip()) for code, value in zip(rows[::2], rows[1::2])]
    assert pairs[-1] == ("0", "EOF")
    entity_section = pairs.index(("2", "ENTITIES"))
    end = pairs.index(("0", "ENDSEC"), entity_section)
    entities = []
    for code, value in pairs[entity_section + 1:end]:
        if code == "0":
            entities.append((value, {}))
        else:
            entities[-1][1][code] = value
    assert Counter(kind for kind, _ in entities) == {"LINE": 18, "TEXT": 7, "INSERT": 3}
    inserts = [fields for kind, fields in entities if kind == "INSERT"]
    assert all(abs(float(fields["41"]) - float(fields["42"])) < 0.00001 for fields in inserts)
    circles = {tuple(float(fields[k]) for k in ("10", "20", "41")) for fields in inserts}
    assert circles == HOLES
    assert {fields["2"] for fields in inserts} == {"E1", "E2", "E3"}
    assert Counter(fields["1"] for kind, fields in entities if kind == "TEXT") == {
        **dict.fromkeys(LABELS, 1), "40.0": 2}
    print(f"{path.name}: DXF entity counts, circle coordinates and labels match UVW")


def plot_segments(path):
    result = []
    positions = (0, 0)
    data = path.read_text(encoding="latin1")
    if path.suffix == ".hpgl":
        tokens = re.findall(r"(PU|PD)\s*([-\d, ]+)", data)
    else:
        tokens = re.findall(r"(?m)^\s*(AU|RD|M|I)\s*([-\d, ]+)", data)
    for cmd, operands in tokens:
        numbers = list(map(int, re.findall(r"-?\d+", operands)))
        for a, b in zip(numbers[::2], numbers[1::2]):
            if cmd in {"RD", "I"}:
                target = (positions[0] + a, positions[1] + b)
            else:
                target = (a, b)
            if cmd in {"PD", "RD", "I"} and positions != target:
                result.append((positions, target))
            positions = target
    return result


def render_plot(source, path, segments):
    assert len(segments) > 100
    points = [p for line in segments for p in line]
    xmin, ymin = map(min, zip(*points))
    xmax, ymax = map(max, zip(*points))
    assert 1.97 < (xmax - xmin) / (ymax - ymin) < 2.09
    width = 1200
    scale = (width - 80) / (xmax - xmin)
    height = round((ymax - ymin) * scale) + 80
    image = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(image)
    for start, end in segments:
        draw.line([(40 + round((x - xmin) * scale), 40 + round((ymax - y) * scale))
                   for x, y in (start, end)], fill="black", width=2)
    image.save(path)
    print(f"{source.name}: reopened and rendered {len(segments)} pen-down segments")


def postscript(source, path):
    # These two PasteUp drivers encode their strokes with ml and rl.
    data = source.read_bytes().decode("latin-1")
    assert "%!PS-Adobe" in data and "%!End of File" in data
    segments = []
    x, y = 0, 0
    for dx, dy, op in re.findall(r"(?m)^(?:newpath )?(-?\d+) (-?\d+) (ml|rl)\b", data):
        a, b = int(dx), int(dy)
        if op == "ml":
            x, y = a, b
        else:
            point = (x + a, y + b)
            if point != (x, y):
                segments.append(((x, y), point))
            x, y = point
    render_plot(source, path, segments)


def film(path, work):
    info = json.loads(run("ffprobe", "-v", "error", "-show_streams", "-show_format",
                          "-of", "json", str(path), capture_output=True).stdout)
    video, audio = info["streams"]
    assert (video["codec_name"], video["width"], video["height"],
            video["r_frame_rate"], video["pix_fmt"]) == ("h264", 1920, 1080, "30/1", "yuv420p")
    assert audio["codec_name"] == "aac" and audio["sample_rate"] == "48000"
    assert abs(float(info["format"]["duration"]) - 337.0) < 0.15
    result = run("ffmpeg", "-hide_banner", "-nostdin", "-i", str(path), "-vn",
                 "-af", "loudnorm=print_format=json", "-f", "null", "-",
                 capture_output=True, text=True)
    level = json.loads(re.findall(r"\{[^{}]+\}", result.stderr)[-1])
    lufs, peak = float(level["input_i"]), float(level["input_tp"])
    assert -17.2 <= lufs <= -15.8 and peak <= -1.4
    print(f"Master: {video['width']} × {video['height']}, 30 fps, "
          f"{info['format']['duration']} s, {lufs} LUFS, {peak} dBTP")
    (work / "stream-info.json").write_text(json.dumps(info, indent=2))
    times = [3, 11, 24, 33, 40, 51, 64, 82, 95, 105, 112, 120, 134, 150,
             165, 175, 187, 209, 219, 227, 241, 252, 273, 290, 300, 306,
             321, 327, 333, 336]
    width, height = 480, 270
    sheet = Image.new("RGB", (4 * width, ((len(times)+3)//4) * (height+20)), (15, 15, 15))
    draw = ImageDraw.Draw(sheet)
    for i, at in enumerate(times):
        name = work / f"frame-{at:03d}.png"
        run("ffmpeg", "-v", "error", "-y", "-ss", str(at), "-i", str(path),
            "-frames:v", "1", "-threads", "1", str(name))
        frame = Image.open(name).resize((width, height), Image.Resampling.LANCZOS)
        x, y = (i % 4) * width, (i // 4) * (height + 20)
        sheet.paste(frame, (x, y))
        draw.text((x + 7, y + height + 2), f"{at // 60}:{at % 60:02}", "white")
    sheet.save(work / "contact-sheet.jpg", quality=92)


def fixtures(folder, reader_path):
    for ext in ("uvw", "ulb"):
        native(folder / f"metering-slide.{ext}", reader_path)
    dxf(folder / "metering-slide.dxf")
    layout = (folder / "metering-slide.upu").read_text().splitlines()
    assert [line for line in layout if line.startswith("VIEWFILE/")] == [
        "VIEWFILE/metering-slide.uvw"]
    assert "SCALE/1.000000000,1.0" in layout
    pics = folder / "pictures"
    pics.mkdir(exist_ok=True)
    with subprocess.Popen(["ilbmtoppm", "-adjustcolors", str(folder / "metering-slide.pic")],
                          stdout=subprocess.PIPE) as decoder:
        with Image.open(decoder.stdout) as img:
            img.save(pics / "metering-slide.pic.png")
        assert decoder.wait() == 0
    for ext in ("hpgl", "dmpl", "dxy"):
        source = folder / f"metering-slide.{ext}"
        render_plot(source, pics / f"metering-slide.{ext}.png", plot_segments(source))
    for ext in ("eps", "ps"):
        postscript(folder / f"metering-slide.{ext}", pics / f"metering-slide.{ext}.png")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("work", type=Path)
    p.add_argument("--film", type=Path)
    p.add_argument("--fixtures", type=Path)
    p.add_argument("--reader", type=Path)
    args = p.parse_args()
    args.work.mkdir(parents=True, exist_ok=True)
    if args.film:
        film(args.film, args.work)
    if args.fixtures:
        if args.reader is None:
            p.error("--reader is needed to check fixtures")
        fixtures(args.fixtures, args.reader)


if __name__ == "__main__":
    main()
