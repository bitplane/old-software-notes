#!/usr/bin/env python3
"""Collect the drawings from the filmed take and reopen or render each file."""
import argparse
import os
from pathlib import Path
import re
import shutil
import subprocess as sp
import tempfile
import time
from xml.etree import ElementTree as ET

from PIL import Image, ImageDraw


def run(*args, env=None):
    return sp.check_output(args, env=env, text=True).strip()


def inspect_native(drafts, patterns):
    patterns.mkdir()
    size_pair = []
    for name, width in (("SleeveBoard.val", "16"), ("SleeveBoardWide.val", "18")):
        original = (drafts / name).read_text()
        cleaned, count = re.subn(r'(<measurements\b[^>]*\bpath=")[^"]+(")', r'\g<1>SleeveBoard.vit\2', original)
        assert count == 1
        tree = ET.fromstring(cleaned)
        increments = {element.get("name"): element.get("base") for element in tree.findall("./increments/increment")}
        assert increments == {"Cover_W": width, "Cover_L": "36"}
        points = {element.get("name"): element.attrib for element in tree.findall("./draw/calculation/point")}
        assert points["A1"]["length"] == "Cover_L-Cover_W/2"
        for name_of_shoulder in ("A2", "A3"):
            assert points[name_of_shoulder]["length"] == "Cover_W/2"
            assert points[name_of_shoulder]["typeLine"] == "dotLine"
            assert points[name_of_shoulder]["angle"] == "270"
        assert points["A4"]["length"] == "Line_A_A1"
        arc = tree.find("./draw/calculation/arc")
        assert (arc.get("radius"), arc.get("angle1"), arc.get("angle2")) == ("Cover_W/2", "270", "90")
        detail = tree.find("./draw/details/detail")
        assert [detail.get(key) for key in ("name", "width", "closed", "supplement")] == ["CoverTop", "1", "1", "1"]
        assert [node.get("type") for node in detail] == ["NodePoint", "NodePoint", "NodeArc", "NodePoint", "NodePoint"]
        assert detail[2].get("reverse") == "0"
        (patterns / name).write_text(cleaned)
        size_pair.append(cleaned)
    assert size_pair[0].replace('base="16"', 'base="18"', 1) == size_pair[1]
    shutil.copyfile(drafts / "SleeveBoard.vit", patterns / "SleeveBoard.vit")


def reopen(launcher, work, display, pattern, pictures, base):
    env = dict(os.environ, DISPLAY=display, XAUTHORITY=str(work / "runtime" / "state" / f"Xauthority-{display[1:]}"))
    app = sp.Popen([launcher, work, display, pattern], stdout=sp.DEVNULL)
    before = pattern.read_bytes()
    try:
        relinked = False
        deadline = time.monotonic() + 12
        while time.monotonic() < deadline:
            output = sp.run(["wmctrl", "-l"], capture_output=True, text=True, env=env).stdout
            if pattern.name in output:
                break
            if "Loading measurements file" in output and not relinked:
                run("wmctrl", "-a", "Loading measurements file", env=env)
                run("xdotool", "key", "Return", "sleep", ".45", env=env)
                assert "Open file" in run("wmctrl", "-l", env=env)
                run("xdotool", "type", str(pattern.parent / "SleeveBoard.vit"), env=env)
                for _ in range(3):
                    if "Open file" not in run("wmctrl", "-l", env=env):
                        break
                    run("xdotool", "key", "Return", "sleep", ".4", env=env)
                relinked = True
            if app.poll() is not None:
                raise RuntimeError(f"Valentina stopped opening {pattern.name}")
            time.sleep(.2)
        else:
            raise RuntimeError(f"Valentina did not reopen {pattern.name}: {output}")
        run("wmctrl", "-r", pattern.name, "-b", "add,maximized_vert,maximized_horz", env=env)
        time.sleep(.4)
        run("xdotool", "key", "ctrl+e", "sleep", ".35", "key", "ctrl+equal", "sleep", ".35",
            "mousemove", "628", "62", "click", "1", "mousemove", "1139", "693", env=env)
        time.sleep(.4)
        name = "base" if base else "wide"
        run("import", "-window", "root", str(pictures / f"{name}.png"), env=env)
        if base:
            run("xdotool", "key", "ctrl+t", env=env)
            time.sleep(.6)
            assert "Tables of Variables" in run("wmctrl", "-l", env=env)
            run("import", "-window", "root", str(pictures / "measurements.png"), env=env)
            run("wmctrl", "-c", "Tables of Variables", env=env)
            time.sleep(.35)
        run("wmctrl", "-c", pattern.name, env=env)
        time.sleep(.45)
        if app.poll() is None and "Unsaved change" in run("wmctrl", "-l", env=env):
            # Closing the last window can shut down X before xdotool disconnects.
            sp.run(["xdotool", "mousemove", "630", "354", "click", "1"], env=env, capture_output=True)
        if app.wait(timeout=5) != 0:
            raise RuntimeError(f"Valentina exited with status {app.returncode}")
        assert pattern.read_bytes() == before
    finally:
        if app.poll() is None:
            app.terminate()
            app.wait(timeout=10)


def on_white(source, target):
    with Image.open(source) as image:
        layer = image.convert("RGBA")
        sheet = Image.new("RGBA", layer.size, "white")
        sheet.alpha_composite(layer)
        sheet.convert("RGB").save(target)


def svg_geometry(svg):
    tree = ET.parse(svg).getroot()
    assert tree.get("viewBox") == "0 0 1587 1122"
    path, = tree.findall(".//{http://www.w3.org/2000/svg}path")
    boxes = []
    for contour in path.get("d").split("M")[1:]:
        points = [(int(x), int(y)) for x, y in re.findall(r"(\d+),(\d+)", contour)]
        assert points[0] == points[-1]
        xs, ys = zip(*points)
        boxes.append((max(xs) - min(xs), max(ys) - min(ys)))
    assert len(boxes) == 2
    for got, wanted in zip(boxes, [(36, 18), (38, 20)]):
        cm = tuple(round(size * 2.54 / 96, 3) for size in got)
        assert all(abs(a - b) < .03 for a, b in zip(cm, wanted))
        print(f"SVG bounds {got[0]} × {got[1]} pixels = {cm[0]:.3f} × {cm[1]:.3f} cm")
    return boxes


def plot_mesh(mesh, target):
    vertices, faces = [], []
    for row in mesh.read_text().splitlines():
        fields = row.split()
        if not fields:
            continue
        if fields[0] == "v":
            x, y, z = map(float, fields[1:4])
            assert z == 0.0
            vertices.append((x, y))
        elif fields[0] == "f":
            faces.append([int(index.split("/")[0]) - 1 for index in fields[1:]])
    assert vertices and faces
    all_x, all_y = zip(*vertices)
    scale = 580 / max(max(all_x) - min(all_x), max(all_y) - min(all_y))
    width = round((max(all_x) - min(all_x)) * scale) + 48
    height = round((max(all_y) - min(all_y)) * scale) + 48
    points = [((x - min(all_x)) * scale + 24, (max(all_y) - y) * scale + 24) for x, y in vertices]
    image = Image.new("RGB", (width, height), "white")
    drawing = ImageDraw.Draw(image)
    for face in faces:
        drawing.polygon([points[index] for index in face], fill="#d6e6f1", outline="#344b5c")
    image.save(target)
    print(f"OBJ mesh: {len(vertices)} vertex entries and {len(faces)} planar faces")


def render_exports(exports, layout, pictures):
    layout.mkdir()
    for ext in ("eps", "png", "pdf", "ps", "svg", "obj"):
        source = exports / f"SleeveBoardWide_1.{ext}"
        assert source.is_file() and source.stat().st_size > 0
        shutil.copy2(source, layout)
    export = layout / "SleeveBoardWide_1"
    metadata = run("pdfinfo", str(export.with_suffix(".pdf")))
    assert re.search(r"^Pages:\s+1$", metadata, re.M)
    assert re.search(r"^Page size:\s+1190 x 841 pts \(A3\)$", metadata, re.M)
    print("PDF: one A3 landscape page, 1190 × 841 pt")
    svg_geometry(export.with_suffix(".svg"))
    run("pdftoppm", "-r", "96", "-png", "-singlefile", str(export.with_suffix(".pdf")),
        str(pictures / "pdf"))
    run("ffmpeg", "-loglevel", "error", "-y", "-width", "1587", "-height", "1122", "-i", str(export.with_suffix(".svg")),
        "-frames:v", "1", str(pictures / "svg-alpha.png"))
    on_white(pictures / "svg-alpha.png", pictures / "svg.png")
    (pictures / "svg-alpha.png").unlink()
    on_white(export.with_suffix(".png"), pictures / "png.png")
    # Ghostscript's host profile allows generated inputs and outputs in /tmp.
    with tempfile.TemporaryDirectory(prefix="valentina-proof-") as temporary:
        scratch = Path(temporary)
        for ext in ("ps", "eps"):
            source = scratch / f"panel.{ext}"
            rendered = scratch / f"{ext}.png"
            shutil.copyfile(export.with_suffix(f".{ext}"), source)
            crop = ["-dEPSCrop"] if ext == "eps" else []
            run("gs", "-q", "-dSAFER", "-dBATCH", "-dNOPAUSE", *crop, "-sDEVICE=png16m", "-r96",
                f"-sOutputFile={rendered}", str(source))
            shutil.copyfile(rendered, pictures / f"{ext}.png")
    for ext in ("pdf", "ps", "eps", "svg", "png"):
        with Image.open(pictures / f"{ext}.png") as image:
            mask = image.convert("L").point(lambda n: 255 if n < 160 else 0)
            left, top, right, bottom = mask.getbbox()
            bounds_cm = ((right - left) * 2.54 / 96, (bottom - top) * 2.54 / 96)
            assert all(abs(a - b) < .15 for a, b in zip(bounds_cm, (38, 20))), (ext, bounds_cm)
    plot_mesh(export.with_suffix(".obj"), pictures / "obj.png")
    for path in layout.iterdir():
        data = path.read_bytes()
        assert b"/data/gaz" not in data and b"/home/gaz" not in data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workshop", type=Path)
    parser.add_argument("work", type=Path)
    parser.add_argument("take", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("display")
    args = parser.parse_args()
    assert re.fullmatch(r":139[0-9]", args.display)
    launcher = args.workshop.resolve() / "programs/valentina/new/film/plan/tools/run-hidden"
    work, take, output = args.work.resolve(), args.take.resolve(), args.output.resolve()
    patterns, layout, pictures = [output / name for name in ("patterns", "layout", "pictures")]
    pictures.mkdir(parents=True)
    inspect_native(take / "drafts", patterns)
    render_exports(take / "exports", layout, pictures)
    for is_base, name in ((True, "SleeveBoard.val"), (False, "SleeveBoardWide.val")):
        reopen(launcher, work, args.display, patterns / name, pictures, is_base)
    print("Both native patterns reopened after choosing the adjacent measurements file.")


if __name__ == "__main__":
    main()
