#!/usr/bin/env python3
"""Cut the live WinRail footage and mix the timed narration into the film."""

import argparse
import json
import re
import subprocess as sp
from pathlib import Path

from take import DURATIONS

PLAN = (0, 4, 1280, 720)
VIEWER = (3, 7, 954, 593)
CUTS = {
    1: [(0, (130, 108, 704, 396))],
    2: [(0, PLAN), (11.5, (352, 240, 576, 324)), (20.4, PLAN),
        (30, (105, 196, 608, 342))],
    3: [(0, (71, 250, 560, 315))],
    4: [(0, (40, 187, 944, 531)), (9.6, PLAN)],
    5: [(0, PLAN), (5.25, (416, 263, 448, 252)), (21, PLAN)],
    6: [(0, PLAN), (3.15, (96, 327, 416, 234)), (9.6, PLAN),
        (15.85, (431, 281, 416, 234)), (23.5, PLAN)],
    7: [(0, PLAN), (3.2, (248, 144, 800, 450)), (27.7, PLAN)],
    8: [(0, PLAN), (2.65, (699, 315, 512, 288))],
    9: [(0, PLAN), (29, (646, 254, 512, 288))],
    10: [(0, PLAN), (32, (704, 271, 512, 288))],
    11: [(0, PLAN), (3.5, VIEWER), (12.0, (36, 92, 864, 486))],
    12: [(0, VIEWER), (12, (105, 105, 720, 405))],
    13: [(0, PLAN), (22.6, (80, 181, 1056, 594))],
}


def ffmpeg(*args, **options):
    return sp.run(
        ["ffmpeg", "-nostdin", "-hide_banner", "-y", *map(str, args)],
        check=True, **options,
    )


def picture(source, folder, number):
    cuts = CUTS[number]
    end_points = [start for start, _ in cuts[1:]] + [DURATIONS[number - 1]]
    for index, ((start, crop), end) in enumerate(zip(cuts, end_points), 1):
        x, y, width, height = crop
        filters = (
            f"crop={width}:{height}:{x}:{y}:exact=1,"
            "scale=1920:1080:force_original_aspect_ratio=decrease:"
            "force_divisible_by=2:flags=lanczos,"
            "pad=1920:1080:(ow-iw)/2:(oh-ih)/2:color=0x24282b,setsar=1"
        )
        if number == 1:
            filters += ",fade=t=in:d=0.35"
        out = folder / f"{number:02}-{index:02}.mp4"
        pending = out.with_suffix(".part.mp4")
        ffmpeg("-loglevel", "error", "-threads", 2, "-filter_threads", 2,
               "-ss", start, "-i", source, "-t", end - start, "-an", "-vf", filters,
               "-c:v", "libx264", "-threads", 3, "-preset", "veryfast", "-crf", 17,
               "-pix_fmt", "yuv420p", "-r", 30, pending)
        pending.replace(out)


def normalise(voice, folder):
    target = "loudnorm=I=-16.5:LRA=7:TP=-2"
    measured = ffmpeg("-i", voice, "-af", target + ":print_format=json", "-f", "null", "-",
                      capture_output=True, text=True)
    result = json.loads(re.search(r'\{[^{}]*"input_i"[^{}]*\}', measured.stderr)[0])
    corrections = (
        f":measured_I={result['input_i']}:measured_LRA={result['input_lra']}"
        f":measured_TP={result['input_tp']}:measured_thresh={result['input_thresh']}"
        f":offset={result['target_offset']}:linear=true"
    )
    output = folder / "voice.m4a"
    ffmpeg("-loglevel", "warning", "-i", voice, "-af", target + corrections,
           "-ar", 48000, "-c:a", "aac", "-b:a", "128k", output)
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("footage", type=Path)
    parser.add_argument("voice", type=Path, help="narration.wav from speak.py")
    parser.add_argument("work", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--scenes", type=int, nargs="+", choices=sorted(CUTS),
                        help="render just these scenes without assembling the film")
    parser.add_argument("--reuse-cuts", action="store_true",
                        help="reuse cuts already rendered in this edit directory")
    options = parser.parse_args()
    folder = options.work.resolve()
    folder.mkdir(parents=True, exist_ok=True)
    for number in options.scenes or sorted(CUTS):
        if options.reuse_cuts and all(
            (folder / f"{number:02}-{index:02}.mp4").is_file()
            for index in range(1, len(CUTS[number]) + 1)
        ):
            continue
        print(f"Cutting scene {number:02}", flush=True)
        picture(options.footage / f"{number:02}.mkv", folder, number)

    if options.scenes is not None:
        return

    manifest = folder / "picture.ffconcat"
    manifest.write_text("ffconcat version 1.0\n" + "".join(
        f"file {number:02}-{index:02}.mp4\n"
        for number, cuts in sorted(CUTS.items()) for index in range(1, len(cuts) + 1)
    ))
    voice = normalise(options.voice, folder)
    ffmpeg("-loglevel", "warning", "-f", "concat", "-i", manifest, "-i", voice,
           "-map", "0:v", "-map", "1:a", "-c", "copy", "-movflags", "+faststart",
           options.output)


if __name__ == "__main__":
    main()
