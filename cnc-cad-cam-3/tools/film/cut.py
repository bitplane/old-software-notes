#!/usr/bin/env python3
"""Cut the recorded window, lay in narration, and master the 1080p film."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import json
import math
from pathlib import Path
import re
import subprocess
import wave

from sequence import FILM_ORDER


FPS = 30
# Crop coordinates are relative to the DOSBox-X client.
CROPS = {
    "fields": (0, 118, 480, 270),
    "tip": (192, 103, 448, 252),
    "controls": (0, 194, 480, 270),
    "file": (0, 198, 480, 270),
    "code": (0, 30, 480, 270),
    "outline": (160, 102, 480, 270),
    "title": (160, 102, 480, 270),
}
FONT = Path("/usr/share/fonts/truetype/dejavu")


def ffmpeg(*arguments, **options):
    return subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostdin", "-y", *map(str, arguments)],
        check=True, **options,
    )


def framing(clip, seconds):
    x, y, width, height = clip["client"]
    view = clip["view"]
    left, top, w, h = CROPS.get(view, (0, 0, width, height))
    if left + w > width or top + h > height or x + width > 800 or y + height > 600:
        raise ValueError(f"Crop extends outside the captured client: {clip}")
    filters = [
        f"crop={w}:{h}:{x + left}:{y + top}",
        "scale=1920:1080:force_original_aspect_ratio=decrease:force_divisible_by=2"
        ":flags=neighbor:out_color_matrix=bt709:out_range=tv",
        "pad=1920:1080:(ow-iw)/2:(oh-ih)/2:color=0x0b0d0e", "setsar=1",
    ]
    if view == "title":
        filters.extend((
            f"drawtext=fontfile={FONT / 'DejaVuSans-Bold.ttf'}:"
            "text=A canoe paddle blade:fontsize=74:fontcolor=0xf7f5ef:x=72:y=64",
            f"drawtext=fontfile={FONT / 'DejaVuSans.ttf'}:"
            "text=CNC-CAD-CAM 3  /  IBM PC DOS  /  1995:"
            "fontsize=34:fontcolor=0xcddecd:x=76:y=156",
            "fade=in:0:10",
        ))
    if clip["name"] == "finish":
        filters.append(f"fade=out:st={seconds - 0.65:.6f}:d=0.65")
    return ",".join(filters)


def render_clip(take, clips, clip):
    frames = math.ceil(clip["seconds"] * FPS)
    seconds = frames / FPS
    offset = round(clip["source"] * FPS) / FPS
    out = clips / f"{clip['name']}.mp4"
    ffmpeg(
        "-loglevel", "error", "-ss", f"{offset:.6f}", "-threads", "2",
        "-i", take / clip["recording"], "-an", "-filter_threads", "2",
        "-vf", framing(clip, seconds), "-frames:v", frames, "-r", FPS,
        "-c:v", "libx264", "-threads", "3", "-preset", "fast", "-crf", "16",
        "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_trc", "bt709",
        "-color_primaries", "bt709", "-video_track_timescale", "30000", out,
    )
    print(f"{clip['name']:16s} {seconds:6.2f}", flush=True)
    return out.name, frames


def write_audio(path, voice, clips):
    rate = 22050
    with wave.open(str(path), "wb") as output:
        output.setparams((1, 2, rate, 0, "NONE", "not compressed"))
        frame_count = 0
        sample_count = 0
        for name, (_, video_frames) in zip(FILM_ORDER, clips, strict=True):
            with wave.open(str(voice / f"{name}.wav")) as source:
                if (source.getnchannels(), source.getsampwidth(), source.getframerate()) != (1, 2, rate):
                    raise ValueError(f"Unexpected narration format for {name}")
                speech_len = source.getnframes()
                speech = source.readframes(speech_len)
            frame_count += video_frames
            next_sample = round(frame_count * rate / FPS)
            delay = round(rate * 0.27)
            tail = next_sample - sample_count - delay - speech_len
            if tail < 0:
                raise ValueError(f"{name} has less video than narration")
            output.writeframesraw(bytes(2 * delay) + speech + bytes(2 * tail))
            sample_count = next_sample


def audio_filter(voice, log):
    target = "loudnorm=I=-16.5:TP=-2.0:LRA=7"
    measurement = ffmpeg(
        "-i", voice, "-af", target + ":print_format=json", "-f", "null", "-",
        stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True,
    )
    log.write_text(measurement.stderr)
    data = json.loads(re.findall(r"\{\s*\"input_i\".*?\}", measurement.stderr, re.S)[-1])
    values = (
        ("measured_I", "input_i"), ("measured_TP", "input_tp"),
        ("measured_LRA", "input_lra"), ("measured_thresh", "input_thresh"),
        ("offset", "target_offset"),
    )
    return target + "".join(f":{key}={data[value]}" for key, value in values) + ":linear=true"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path)
    parser.add_argument("take", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    work, take, output = args.work.resolve(), args.take.resolve(), args.output.resolve()
    clips = take / "cut"
    clips.mkdir(exist_ok=True)
    timeline = [
        clip
        for part in ("drawing", "editor")
        for clip in json.loads((take / f"timeline-{part}.json").read_text())
    ]
    plan = {clip["name"]: clip for clip in timeline}
    with ThreadPoolExecutor(max_workers=3) as workers:
        rendered = list(workers.map(
            lambda name: render_clip(take, clips, plan[name]), FILM_ORDER,
        ))
    joined = clips / "picture.ffconcat"
    joined.write_text("ffconcat version 1.0\n" + "".join(
        f"file '{name}'\nduration {frames / FPS:.9f}\n" for name, frames in rendered
    ))
    reading = clips / "reading.wav"
    write_audio(reading, work / "voice", rendered)
    loudness = audio_filter(reading, clips / "loudness.log")
    ffmpeg(
        "-loglevel", "error", "-f", "concat", "-i", joined, "-i", reading,
        "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy",
        "-af", loudness, "-ar", "48000", "-c:a", "aac", "-b:a", "160k",
        "-video_track_timescale", "30000", "-movflags", "+faststart",
        "-metadata", "title=A canoe paddle blade in CNC-CAD-CAM 3 (IBM PC DOS, 1995)",
        output,
    )


if __name__ == "__main__":
    main()
