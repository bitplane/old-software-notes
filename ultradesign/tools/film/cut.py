#!/usr/bin/env python3
"""Cut the narrated film from an unaltered X11 take."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import re
import subprocess
import tempfile

from voice import COLD_LENGTH, MAIN_LENGTH


WORK_VIEW = (50, 16, 858, 486)
TEXT_VIEW = (50, 16, 858, 530)
MARGINS = (160, 178, 640, 360)
PLATE = (148, 164, 680, 382)
RADII = (50, 16, 776, 436)
REQUESTER = (144, 129, 672, 378)

# First the cold open, then time ranges from the take in chronological order.
CUTS = [
    (321.0, 321.0 + COLD_LENGTH, PLATE),
    (0.0, 5.9, WORK_VIEW),
    (5.9, 14.1, MARGINS),
    (14.1, 31.7, WORK_VIEW),
    (31.7, 69.9, PLATE),
    (69.9, 87.0, WORK_VIEW),
    (87.0, 99.4, RADII),
    (99.4, 145.3, WORK_VIEW),
    (145.3, 153.8, PLATE),
    (153.8, 196.6, WORK_VIEW),
    (196.6, 201.5, PLATE),
    (201.5, 269.9, TEXT_VIEW),
    (269.9, 281.6, PLATE),
    (281.6, 285.5, WORK_VIEW),
    (285.5, 295.5, REQUESTER),
    (295.5, 304.0, WORK_VIEW),
    (304.0, 310.2, REQUESTER),
    (310.2, 318.0, WORK_VIEW),
    (318.0, float(MAIN_LENGTH), PLATE),
]


def ffmpeg(*args, **kw):
    return subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-y", *map(str, args)],
                          check=True, **kw)


def segment(index, cut, source, folder):
    start, end, (x, y, w, h) = cut
    vf = (f"crop={w}:{h}:{x}:{y},"
          "scale=1920:1080:force_original_aspect_ratio=decrease:"
          "force_divisible_by=2:flags=neighbor:out_color_matrix=bt709,"
          "setsar=1,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,"
          "fps=30,format=yuv420p")
    path = folder / f"{index:02d}.mp4"
    ffmpeg("-loglevel", "error", "-ss", start, "-threads", "2", "-i", source,
           "-filter_threads", "2", "-t", f"{end - start:.4f}", "-an", "-vf", vf,
           "-c:v", "libx264", "-threads", "4", "-crf", "18", "-preset", "fast",
           "-color_primaries", "bt709", "-colorspace", "bt709", "-color_trc", "bt709",
           path)
    print(f"Cut {index:02d}  take {start:6.1f}–{end:5.1f}", flush=True)
    return path


def audio_filter(path):
    target = "loudnorm=I=-16.5:TP=-2.8:LRA=9"
    measured = ffmpeg("-i", path, "-af", f"{target}:print_format=json",
                      "-f", "null", "-", capture_output=True, text=True)
    data = json.loads(re.findall(r"\{[^{}]+\}", measured.stderr)[-1])
    numbers = ":".join(f"measured_{suffix}={data['input_' + key]}" for suffix, key in
                       (("I", "i"), ("TP", "tp"), ("LRA", "lra"), ("thresh", "thresh")))
    return f"{target}:{numbers}:offset={data['target_offset']}:linear=true"


def main():
    p = argparse.ArgumentParser()
    p.add_argument("take", type=Path)
    p.add_argument("narration", type=Path)
    p.add_argument("output", type=Path)
    args = p.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="cut-", dir=args.take.resolve().parent) as d:
        folder = Path(d)
        with ThreadPoolExecutor(max_workers=2) as workers:
            jobs = [workers.submit(segment, i, cut, args.take, folder)
                    for i, cut in enumerate(CUTS)]
            parts = folder / "segments.txt"
            parts.write_text("".join(f"file '{job.result().name}'\n" for job in jobs))
        ffmpeg("-loglevel", "error", "-f", "concat", "-safe", 1, "-i", parts,
               "-i", args.narration, "-map", "0:v", "-map", "1:a",
               "-c:v", "copy", "-af", audio_filter(args.narration),
               "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-movflags", "+faststart",
               "-metadata", "title=A seed metering slide in UltraDesign 1.0 (Amiga, 1990)",
               args.output)


if __name__ == "__main__":
    main()
