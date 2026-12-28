#!/usr/bin/env python3
"""Validate the film streams and make contact sheets at edits and within shots."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from io import BytesIO
import json
from pathlib import Path
import re
import subprocess as sp

from PIL import Image, ImageDraw


def still(film, sec):
    frame = sp.check_output(["ffmpeg", "-hide_banner", "-loglevel", "error", "-threads", "2",
                             "-ss", f"{sec:.6f}", "-i", film, "-frames:v", "1",
                             "-filter_threads", "1", "-vf", "scale=400:225",
                             "-c:v", "png", "-f", "image2pipe", "-"])
    with Image.open(BytesIO(frame)) as image:
        return image.convert("RGB")


def sheet(film, samples, output):
    width, height = 400, 249
    cards = 4
    rows = (len(samples) + cards - 1) // cards
    image = Image.new("RGB", (cards * width, height * rows), "#e7eaed")
    draw = ImageDraw.Draw(image)
    with ThreadPoolExecutor(max_workers=4) as pool:
        photos = pool.map(lambda sample: still(film, sample[0]), samples)
        for index, ((second, label), photo) in enumerate(zip(samples, photos)):
            x, y = (index % cards) * width, (index // cards) * height
            image.paste(photo, (x, y))
            draw.text((x + 8, y + 229), f"{second:6.2f}  {label}", fill="#18212c")
    image.save(output)


def main():
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("film", type=Path)
    args.add_argument("edit", type=Path)
    args = args.parse_args()
    film, edit = args.film.resolve(), args.edit.resolve()
    streams = json.loads(sp.check_output(
        ["ffprobe", "-v", "error", "-show_streams", "-of", "json", film]
    ))["streams"]
    video, audio = streams
    assert (video["codec_name"], video["width"], video["height"], video["avg_frame_rate"]) == (
        "h264", 1920, 1080, "30/1",
    )
    assert audio["codec_name"] == "aac"
    assert abs(float(video["duration"]) - float(audio["duration"])) < .07
    result = sp.run(
        ["nice", "ffmpeg", "-hide_banner", "-nostats", "-threads", "3", "-xerror",
         "-i", film, "-af", "ebur128=peak=true", "-f", "null", "-"],
        stderr=sp.PIPE, text=True, check=True,
    )
    summary = result.stderr.split("Summary:")[-1]
    measured = float(re.search(r"I:\s+(-?[\d.]+) LUFS", summary).group(1))
    peak = float(re.search(r"Peak:\s+(-?[\d.]+) dBFS", summary).group(1))
    assert abs(measured - (-16.5)) <= .7 and peak <= -1.0
    print(f"{video['duration']} s, {video['nb_frames']} frames, {measured} LUFS, {peak} dBTP")
    timeline = (edit / "timeline.tsv").read_text().splitlines()[1:]
    shots = [(float(start), float(end), label)
             for start, end, label in (row.split("\t") for row in timeline)]
    midpoints = [((start + end) / 2, label) for start, end, label in shots]
    for page in range(0, len(midpoints), 16):
        sheet(film, midpoints[page:page + 16], edit / f"shots-{page // 16 + 1}.png")
    sensitive = {"Individual measurements", "First point", "Before changing the width",
                 "Wider pattern in Details", "PDF format", "Finished A3 sheet"}
    transition = [sample for start, end, label in shots if label in sensitive
                  for sample in [(start + .045, f"Start of {label}"), (end - .055, f"End of {label}")]]
    sheet(film, transition, edit / "cut-edges.png")


if __name__ == "__main__":
    main()
