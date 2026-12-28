#!/usr/bin/env python3
"""Check the delivered streams and diagram, then make a still sheet for review."""

import argparse
from collections import Counter
import json
from pathlib import Path
import re
import subprocess

FILM = Path(__file__).resolve().parents[1]
FFPROBE = ["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json"]


def check_drawing(path):
    reader = FILM.parent / "read_easy_draw.py"
    parsed = json.loads(subprocess.check_output(["python3", reader, path]))
    records = parsed["records"]
    counts = Counter(r["name"] for r in records)
    styles = {}
    for r in records:
        if r["name"] == "text point size":
            size = r["ints"][0]
        if r["name"] == "text effects":
            effects = r["ints"][0]
        if r["name"] == "justified text":
            styles[r["ascii"]] = (size, effects)
    expected = {"PLEASE RETURN CARTON": (12, 0), "ONE DOZEN": (12, 0),
                "PACKED ON": (12, 0), "FARM EGGS": (24, 1)}
    if styles != expected or counts["ellipse"] != 3 or counts["rounded rectangle"] != 2:
        raise ValueError(f"Unexpected label geometry or type: {counts}, {styles}")
    if counts["bar"] != 1 or counts["bitmap reference"] or counts["begin figure"] != 6:
        raise ValueError("Expected six vector figures and no bitmap links")
    border = next(r["points"] for r in records if r["name"] == "rounded rectangle")
    lower, upper = border
    if abs(upper[0] - lower[0] - 4550) > 30 or abs(lower[1] - upper[1] - 2280) > 30:
        raise ValueError(f"Unexpected label trim size: {border}")
    fills = [r["ints"] for r in records if r["name"] == "fill style"]
    if fills[-1] != [16]:
        raise ValueError("Expected the built-in basket weave")
    print("GEM: six vector figures, four correctly styled text blocks, woven fill")


def check_video(movie, timeline):
    metadata = json.loads(subprocess.check_output([*FFPROBE, movie]))
    video, audio = metadata["streams"]
    if (video["codec_name"], video["width"], video["height"], video["r_frame_rate"]) != (
            "h264", 1920, 1080, "30/1"):
        raise ValueError("Expected H.264 at 1920×1080 and 30 fps")
    if (audio["codec_name"], audio["sample_rate"], audio["channels"]) != ("aac", "48000", 2):
        raise ValueError("Expected 48 kHz stereo AAC")
    length = float(metadata["format"]["duration"])
    expected = float(timeline[-1].split("\t")[-1])
    if abs(length - expected) > 0.10:
        raise ValueError(f"Timeline and movie duration differ: {expected:.2f}s versus {length:.2f}s")
    if abs(float(video["duration"]) - float(audio["duration"])) > 0.05:
        raise ValueError("Video and audio lengths differ by more than one frame")
    log = subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostats", "-threads", "3", "-i", movie,
         "-filter_threads", "2", "-vf", "blackdetect=d=0.05", "-af", "ebur128=peak=true",
         "-f", "null", "-"],
        check=True, capture_output=True, text=True,
    ).stderr
    summary = log.rsplit("Summary:", 1)[-1]
    loudness = float(re.search(r"\bI:\s+([\d.-]+) LUFS", summary)[1])
    peak = float(re.search(r"\bPeak:\s+([\d.-]+) dBFS", summary)[1])
    if abs(loudness + 16.5) > 0.8 or peak > -2.5:
        raise ValueError(f"Unexpected narration levels: {loudness} LUFS / {peak} dBTP")
    if "black_start:" in log:
        raise ValueError("Found black video frames")
    print(f"MP4: {length:.2f}s, 1920×1080 at 30fps, {loudness} LUFS, {peak} dBTP")


def sheet(movie, timeline, work):
    work.mkdir(parents=True, exist_ok=True)
    stills = []
    for row in timeline:
        cue, start, end = row.split("\t")
        for fraction in ((0.35, 0.72) if cue in {"02e", "03b", "06b", "06c", "07a", "07c"} else (0.65,)):
            at = float(start) + fraction * (float(end) - float(start))
            path = work / f"{cue}-{int(fraction * 100)}.png"
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-threads", "2", "-ss", f"{at:.4f}",
                            "-i", movie, "-frames:v", "1", "-vf", "scale=384:216", path], check=True)
            stills += ["-label", f"{cue}  {int(at)//60}:{int(at)%60:02d}", str(path)]
    subprocess.run(["montage", *stills, "-font", "DejaVu-Sans", "-pointsize", "14",
                    "-tile", "4x", "-geometry", "384x216+3+4", work / "contact.png"], check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("movie", type=Path)
    parser.add_argument("drawing", type=Path)
    parser.add_argument("timeline", type=Path)
    parser.add_argument("work", type=Path)
    args = parser.parse_args()
    timeline = args.timeline.read_text().splitlines()[1:]
    check_drawing(args.drawing)
    check_video(args.movie, timeline)
    sheet(args.movie, timeline, args.work)


if __name__ == "__main__":
    main()
