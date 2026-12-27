#!/usr/bin/env python3
"""Check the rendered episode and sample frames for visual review."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
import json
from pathlib import Path
import re
import subprocess


def review(film, capture, review_dir):
    probe = subprocess.check_output([
        "ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", film
    ], text=True)
    metadata = json.loads(probe)
    video, audio = metadata["streams"]
    if (video["width"], video["height"], video["codec_name"], audio["codec_name"]) != (
        1920, 1080, "h264", "aac"
    ):
        raise ValueError("Unexpected picture dimensions or codecs")
    if Fraction(video["avg_frame_rate"]) != 30 or Fraction(video["r_frame_rate"]) != 30:
        raise ValueError("Expected an exact 30 fps stream")
    if abs(float(video["duration"]) - float(audio["duration"])) > .05:
        raise ValueError("Audio and picture durations differ")

    decoding = subprocess.run([
        "ffmpeg", "-nostdin", "-hide_banner", "-nostats", "-v", "info", "-xerror",
        "-threads", "3", "-i", film, "-af", "loudnorm=print_format=json",
        "-f", "null", "-",
    ], check=True, text=True, capture_output=True)
    loudness = json.loads(re.findall(r"\{[^{}]+\}", decoding.stderr)[-1])
    if not -17.5 <= float(loudness["input_i"]) <= -15.5:
        raise ValueError(f"Unexpected integrated loudness {loudness['input_i']} LUFS")
    if float(loudness["input_tp"]) > -.5:
        raise ValueError(f"Unexpected true peak {loudness['input_tp']} dBTP")

    review_dir.mkdir(exist_ok=True)
    cues = (capture / "edit/cues.tsv").read_text().splitlines()
    samples = [(line.split()[1], float(line.split()[0]) + 2) for line in cues]
    samples.extend([("play-ring", dict(samples)["12.2"] + 5),
                    ("play-diamond", dict(samples)["12.2"] + 9)])
    samples.sort(key=lambda sample: sample[1])

    def sample_frame(item):
        cue, at = item
        path = review_dir / f"{cue}.png"
        subprocess.run([
            "ffmpeg", "-nostdin", "-y", "-v", "error", "-ss", f"{at:.3f}",
            "-threads", "2", "-i", film, "-frames:v", "1", "-vf", "scale=640:360",
            "-threads", "1", path,
        ], check=True)
        return path

    with ThreadPoolExecutor(max_workers=3) as executor:
        filenames = list(executor.map(sample_frame, samples))
    subprocess.run([
        "montage", *filenames, "-tile", "4x", "-geometry", "480x270+4+4",
        "-background", "#20262a", review_dir / "contact.png"
    ], check=True)
    print(f"{video['width']} × {video['height']}, {video['avg_frame_rate']} fps, "
          f"{video['nb_frames']} frames, {video['duration']} seconds")
    print(f"{loudness['input_i']} LUFS integrated, {loudness['input_tp']} dBTP")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("film", type=Path)
    parser.add_argument("capture", type=Path)
    parser.add_argument("review_dir", type=Path)
    args = parser.parse_args()
    review(args.film, args.capture, args.review_dir)


if __name__ == "__main__":
    main()
