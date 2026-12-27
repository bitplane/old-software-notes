#!/usr/bin/env python3
"""Cut the timed pump-shed takes and lay narration against the recorded cues."""
import argparse
import json
from pathlib import Path
import subprocess
import wave

import numpy as np

from production import script

FPS = 30
FULL = "scale=1920:768:flags=neighbor"
CLOSE = "crop=630:580:145:160,scale=1920:966:flags=neighbor"
BACKGROUND = "0x172025"
TITLE = (
    "drawtext=fontfile=/usr/share/fonts/truetype/lato/Lato-Bold.ttf:"
    "text='A pump shed in CYCAS 1.78':fontsize=49:fontcolor=0xf2f3ed:x=58:y=48,"
    "drawtext=fontfile=/usr/share/fonts/truetype/lato/Lato-Medium.ttf:"
    "text='Amiga  /  2005 release':fontsize=28:fontcolor=0xced9d8:x=60:y=108"
)
CHAPTERS = {
    "intro": "The tank and the doorway",
    "zoom": "Draw the walls",
    "door-height": "Cut the door and window",
    "tank-center": "Model the tank",
    "label": "Dimension the plan",
    "front-view": "Check the front elevation",
    "iso": "Make a hidden-line isometry",
}


def ffmpeg(*args):
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *map(str, args)], check=True)


def frame(seconds):
    return round(seconds * FPS)


def timings(path):
    return {name: frame(sec) for name, sec in json.loads(path.read_text()).items()}


def video_segment(source, start, end, view, out, overlay=None):
    filters = f"fps={FPS},{view},setsar=1,pad=1920:1080:(ow-iw)/2:(oh-ih)/2:{BACKGROUND}"
    if overlay:
        filters += "," + overlay
    ffmpeg(
        "-ss", f"{start / FPS:.5f}", "-i", source, "-map", "0:v",
        "-frames:v", end - start, "-filter_threads", 3, "-vf", filters,
        "-c:v", "libx264", "-threads", 5, "-preset", "veryfast", "-crf", 17,
        "-pix_fmt", "yuv420p", "-an", out,
    )


def narration(directory, offset_by_name, frame_count):
    sample_rate = 22050
    bed = np.zeros(round(frame_count * sample_rate / FPS), dtype="<i2")
    for name, _ in script():
        with wave.open(str(directory / "voice" / f"{name}.wav")) as wav:
            if (wav.getnchannels(), wav.getsampwidth(), wav.getframerate()) != (1, 2, sample_rate):
                raise ValueError(f"Unexpected WAV format for {name}")
            samples = np.frombuffer(wav.readframes(wav.getnframes()), dtype="<i2")
        offset = round((offset_by_name[name] / FPS + 0.24) * sample_rate)
        if np.any(bed[offset:offset + len(samples)]):
            raise ValueError(f"Narration overlap at {name}")
        bed[offset:offset + len(samples)] = samples
    output = directory / "narration.wav"
    with wave.open(str(output), "wb") as wav:
        wav.setparams((1, 2, sample_rate, 0, "NONE", "not compressed"))
        wav.writeframes(bed.tobytes())
    return output


def cut(directory, out):
    intro = timings(directory / "intro.json")
    build = timings(directory / "build.json")
    lead = max(0, intro["intro"] - frame(0.45))
    zoom = max(0, build["zoom"] - frame(0.40))
    # The cut omits the native file requester and resumes on the saved plan.
    recovery = directory / "finish.json"
    finish = timings(recovery) if recovery.exists() else build
    closing = "finish" if recovery.exists() else "build"
    segments = [
        ("intro", lead, intro["end"], FULL, TITLE),
        ("build", zoom, build["plan-check"], FULL, None),
        ("build", build["plan-check"], build["front-view"], CLOSE, None),
    ]
    if closing == "finish":
        segments.append(("build", build["front-view"], build["iso-layer"], FULL, None))
        closing_start = finish["iso-layer"]
    else:
        closing_start = build["front-view"]
    segments.append((closing, closing_start, finish["save-dialog"], FULL, None))
    outro_file = directory / "outro.json"
    outro = timings(outro_file) if outro_file.exists() else finish
    segments.append(("outro" if outro_file.exists() else closing,
                     outro["saved"], outro["end"], FULL, None))
    take_timings = {"build": build, "finish": finish}
    offsets = {"intro": intro["intro"] - lead}
    offset = 0
    parts = []
    for index, (take, start, end, view, overlay) in enumerate(segments):
        part = directory / f"segment-{index}.mp4"
        source = directory / f"{take}.mkv"
        indexed = directory / f"{take}-indexed.mkv"
        video_segment(indexed if indexed.exists() else source, start, end, view, part, overlay)
        if take in take_timings:
            offsets.update({key: offset + ts - start for key, ts in take_timings[take].items() if start <= ts < end})
        offset += end - start
        parts.append(part.name)
    playlist = directory / "video.concat"
    playlist.write_text("".join(f"file '{part}'\n" for part in parts))
    audio = narration(directory, offsets, offset)
    ffmpeg(
        "-f", "concat", "-safe", 0, "-i", playlist, "-i", audio,
        "-map", "0:v", "-map", "1:a", "-c:v", "copy",
        "-af", "loudnorm=I=-16.5:TP=-1.5:LRA=7", "-ar", 48000,
        "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", out,
    )
    chapters = []
    for name, title in CHAPTERS.items():
        seconds = offsets[name] // FPS
        chapters.append(f"{seconds // 60}:{seconds % 60:02d} {title}")
    (directory / "chapters.txt").write_text("\n".join(chapters) + "\n")
    print(f"{offset / FPS:.2f} seconds")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    cut(args.directory.resolve(), args.output.resolve())


if __name__ == "__main__":
    main()
