#!/usr/bin/env python3
"""Check the shuttle DXF and film streams, and make a contact sheet for review."""

import argparse
from collections import Counter
import json
from pathlib import Path
import subprocess


CUES = (3, 16, 23, 36, 44, 55, 71, 79, 101, 122, 133, 155, 174, 193,
        203, 211, 224, 242, 252, 264, 273, 282, 297, 302, 310, 320, 332, 341)


def dxf_entities(path):
    lines = path.read_text().splitlines()
    groups = [(int(code), value.strip())
              for code, value in zip(lines[::2], lines[1::2], strict=True)]
    start = next(index + 2 for index, group in enumerate(groups[:-1])
                 if group == (0, "SECTION") and groups[index + 1] == (2, "ENTITIES"))
    entities = []
    for code, value in groups[start:]:
        if code == 0:
            if value == "ENDSEC":
                break
            entities.append((value, {}))
        else:
            entities[-1][1][code] = value.strip()
    return entities


def check_dxf(path):
    entities = dxf_entities(path)
    counts = Counter(kind for kind, _ in entities)
    assert counts == Counter(LINE=22, ARC=2, POLYLINE=1, VERTEX=16, SEQEND=1, SOLID=8, TEXT=7)
    lines = {tuple(float(fields[code]) for code in (10, 20, 11, 21))
             for kind, fields in entities if kind == "LINE"}
    for side in (-1, 1):
        assert (0.1875, side * .25, 3, side) in lines
        assert (3, side, 9, side) in lines
        assert (9, side, 11.8125, side * .25) in lines

    arcs = sorted((float(fields[10]), float(fields[20]), float(fields[40]))
                  for kind, fields in entities if kind == "ARC")
    assert abs(arcs[0][0] - arcs[0][2]) <= .0002
    assert abs(arcs[1][0] + arcs[1][2] - 12) <= .0002
    assert all(y == 0 and abs(radius - .2604) <= .0002 for _, y, radius in arcs)

    vertices = [(float(fields[10]), float(fields[20]))
                for kind, fields in entities if kind == "VERTEX"]
    xs, ys = zip(*vertices)
    bounds = (min(xs), max(xs), min(ys), max(ys))
    assert all(abs(actual - expected) <= .0002
               for actual, expected in zip(bounds, (3.5, 8.5, -.625, .625)))

    labels = {fields[1] for kind, fields in entities if kind == "TEXT"}
    assert labels == {"1.25", "5.00", "12.00", "2.00", "BOAT SHUTTLE",
                      "TOP VIEW - INCHES", "3/8 IN. OF WOOD EACH SIDE AT CENTER"}
    print(f"{path.name}: verified profile, pocket and lettering")


def check_film(path, shots):
    info = json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", path,
    ], text=True))
    video, voice = info["streams"]
    assert video["codec_name"] == "h264" and voice["codec_name"] == "aac"
    assert (video["width"], video["height"], video["avg_frame_rate"]) == (1920, 1080, "30/1")
    assert abs(float(info["format"]["duration"]) - 345) <= .1
    print(f"{path.name}: 1920 × 1080, 30 fps, 5:45, H.264 and AAC")

    shots.mkdir(parents=True, exist_ok=True)
    frames = []
    for second in CUES:
        minute, remainder = divmod(second, 60)
        frame = shots / f"{minute:02}m{remainder:02}s.png"
        subprocess.run([
            "ffmpeg", "-v", "error", "-y", "-ss", str(second), "-i", path, "-frames:v", "1",
            "-vf", "scale=480:-2", frame,
        ], check=True)
        frames.append(frame)
    subprocess.run([
        "montage", "-font", "DejaVu-Sans", "-pointsize", "13", "-label", "%t",
        *frames, "-tile", "4x", "-geometry", "+4+5", "-background", "white",
        shots / "contact.png",
    ], check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dxf", type=Path)
    parser.add_argument("film", type=Path, nargs="?")
    parser.add_argument("shots", type=Path, nargs="?")
    args = parser.parse_args()
    check_dxf(args.dxf)
    if args.film:
        if args.shots is None:
            parser.error("give a directory for the contact sheet")
        check_film(args.film, args.shots)


if __name__ == "__main__":
    main()
