#!/usr/bin/env python3
"""Cut the recorded Dizzy session to its cue sheet and mux the narration."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import subprocess

from PIL import Image, ImageDraw, ImageFont

from cues import CUES

WIDTH, HEIGHT = 1920, 1080
FFMPEG = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y"]
VIDEO = ["-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p",
         "-threads", "3", "-r", "30", "-g", "60"]
FONT = Path("/usr/share/fonts/truetype/dejavu")
PAPER = "#fcfaf4"
INK = "#242925"
ACCENT = "#bc9b6b"
FRAME = "#111718"
PANEL = (98, 135, 1822, 936)

# X, Y, width and height in the live DOS text raster, then scale at 1080p.
VIEWS = {
    "inputs": (0, 0, 538, 224, 3),
    "slopes": (0, 0, 528, 352, 2),
    "startup": (0, 0, 704, 240, 2.25),
    "menu": (0, 0, 526, 224, 3),
    "batch": (0, 0, 532, 240, 3),
    "params": (0, 0, 542, 224, 3),
    "export": (0, 0, 720, 280, 2.25),
    "roadline": (0, 0, 516, 288, 2.5),
    "table": (0, 0, 590, 400, 1.75),
    "center-z": (0, 64, 548, 48, 3),
    "left-z": (0, 224, 548, 48, 3),
    "right-z": (0, 80, 548, 48, 3),
}

# Coordinates follow the fixed-width 9×16 DOS text cells.
# The times are relative to the genuinely recorded screen changes.
MARKS = {
    "sequence": [(45, 142, 18, 5.4, 12.9)],
    "slopes": [(0, 142, 108, 5.2, 12), (0, 158, 108, 5.2, 12),
               (0, 238, 99, 7.5, 14), (0, 254, 99, 7.5, 14)],
    "junctions": [(27, 110, 63, 2.4, 10.9), (27, 158, 63, 2.4, 10.9)],
    "radius": [(27, 158, 63, 3.1, 9.9)],
    "center-z": [(270, 94, 63, 0, 5)],
    "left-z": [(279, 254, 63, 0, 5)],
    "right-z": [(279, 110, 63, 0, 5)],
}

CHAPTERS = [
    (1, "Survey controls"),
    (3, "Profile and cross slopes"),
    (7, "Centerline stakes"),
    (11, "Inside and outside stakes"),
    (18, "Export and save"),
    (23, "Check the saved elevations"),
]


def font(size, face=""):
    return ImageFont.truetype(str(FONT / f"DejaVuSans{face}.ttf"), size)


def chapter_for(index):
    return next(title for first, title in reversed(CHAPTERS) if first <= index)


def backdrop(cue, chapter, dst):
    image = Image.new("RGBA", (WIDTH, HEIGHT), FRAME)
    draw = ImageDraw.Draw(image)
    draw.rectangle(PANEL, fill="#000000", outline="#415052", width=2)
    draw.text((98, 57), chapter, font=font(39, "-Bold"), fill="#f6f2e9")
    draw.text((1822, 70), "DIZZY  /  DOS  /  1994", font=font(24, "Mono"),
              fill="#adb9b7", anchor="ra")
    draw.rectangle((98, 973, 103, 1020), fill=ACCENT)
    draw.text((126, 974), cue.note, font=font(31), fill="#e3dbcc")
    image.save(dst)


def figures(plot, output):
    image = Image.open(plot).convert("RGB")
    road = image.crop((97, 168, 981, 1024))
    opening = Image.new("RGB", (WIDTH, HEIGHT), PAPER)
    opening.paste(road, (969, 151))
    draw = ImageDraw.Draw(opening)
    draw.rectangle((113, 220, 224, 227), fill="#08766f")
    draw.text((110, 257), "DIZZY  /  DOS  /  1994", font=font(29, "Mono"), fill="#515b64")
    draw.multiline_text((101, 326), "A springhouse\nlane", font=font(103, "-Bold"),
                        fill=INK, spacing=7)
    draw.text((111, 660), "Stake a 16-foot gravel lane\nthrough a 60-foot-radius bend.",
              font=font(40), fill="#515b64", spacing=10)
    draw.text((111, 951), "Plan plotted from Dizzy’s saved files", font=font(23), fill="#515b64")
    opening.save(output / "map.png")

    section = Image.new("RGB", (WIDTH, HEIGHT), PAPER)
    detail = image.crop((1045, 277, 1845, 808)).resize((1376, 914), Image.Resampling.LANCZOS)
    section.paste(detail, (272, 74))
    ImageDraw.Draw(section).text((100, 1014), "Section plotted from Dizzy’s saved stakes",
                                 font=font(23), fill="#515b64")
    section.save(output / "section.png")


def cut_video(source, figure, folder, schedule, pace, pair):
    index, cue = pair
    print(f"Cutting {cue.name}", flush=True)
    out = folder / f"{index:02}.mp4"
    if cue.view in ("map", "section", "fullplot"):
        image = figure if cue.view == "fullplot" else folder / (cue.view + ".png")
        subprocess.run(FFMPEG + ["-loop", "1", "-framerate", "30", "-i", str(image),
                                 "-t", str(cue.seconds), *VIDEO, str(out)], check=True)
        return out

    overlays = folder / (cue.name + ".png")
    backdrop(cue, chapter_for(index), overlays)
    x, y, w, h, zoom = VIEWS[cue.view]
    sx = (round(w * zoom) // 2) * 2
    sy = (round(h * zoom) // 2) * 2
    position_y = {"table": 178, "center-z": 442, "left-z": 442, "right-z": 442}.get(cue.view, 171)
    boxes = "".join(f",drawbox=x={mx}:y={my}:w={mw}:h=2:color={ACCENT}:t=fill:"
                    f"enable='between(t,{start},{end})'"
                    for mx, my, mw, start, end in MARKS.get(cue.name, ()))
    filters = (f"[0:v]setpts=(PTS-STARTPTS)/{pace},fps=30{boxes},crop={w}:{h}:{x}:{y},"
               f"scale={sx}:{sy}:flags=neighbor[dos];[1:v][dos]overlay=141:{position_y}:shortest=1")
    subprocess.run(
        FFMPEG + ["-filter_complex_threads", "2", "-ss", str(schedule[cue.name]), "-i", str(source),
                  "-loop", "1", "-framerate", "30", "-i", str(overlays),
                  "-filter_complex", filters, "-t", str(cue.seconds), "-an", *VIDEO, str(out)],
        check=True,
    )
    return out


def mix_audio(source, output):
    target = "loudnorm=I=-16:LRA=7:TP=-1.5"
    scan = subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostats", "-i", str(source),
         "-af", target + ":print_format=json", "-f", "null", "-"],
        check=True, capture_output=True, text=True,
    )
    levels, _ = json.JSONDecoder().raw_decode(scan.stderr[scan.stderr.rfind("{"):])
    for field in ["I", "TP", "LRA", "thresh"]:
        target += f":measured_{field}={levels['input_' + field.lower()]}"
    target += f":offset={levels['target_offset']}:linear=true"
    subprocess.run(FFMPEG + ["-i", str(source), "-af", target, "-ar", "48000",
                             "-c:a", "aac", "-b:a", "160k", str(output)], check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("take", type=Path)
    parser.add_argument("plot", type=Path)
    parser.add_argument("narration", type=Path)
    parser.add_argument("scratch", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    scratch = args.scratch.resolve()
    scratch.mkdir(parents=True, exist_ok=True)
    figures(args.plot, scratch)
    timing = json.loads((args.take / "schedule.json").read_text())
    schedule = {entry["name"]: entry["start"] for entry in timing["shots"]}
    with ThreadPoolExecutor(max_workers=4) as pool:
        audio = scratch / "narration.m4a"
        audio_job = pool.submit(mix_audio, args.narration, audio)
        cuts = list(pool.map(
            lambda pair: cut_video(args.take / "dos.mkv", args.plot, scratch, schedule, timing["pace"], pair),
            enumerate(CUES),
        ))
        audio_job.result()

    manifest = scratch / "cuts.ffconcat"
    manifest.write_text("ffconcat version 1.0\n" +
                        "".join(f"file {cut.name}\n" for cut in cuts))
    subprocess.run(FFMPEG + ["-f", "concat", "-i", str(manifest), "-i", str(audio),
                             "-map", "0:v", "-map", "1:a", "-c", "copy", "-movflags", "+faststart",
                             "-metadata", "title=A springhouse lane in Dizzy (DOS, 1994)",
                             str(args.output)], check=True)


if __name__ == "__main__":
    main()
