#!/usr/bin/env python3
"""Synthesize and cut the tutorial, retaining the timing and crop decisions."""

import argparse
import json
import subprocess
import wave
from pathlib import Path

import numpy as np

from cues import SCENES

FPS = 30
RATE = 22050
CROPS = {
    # x, y, width, height within the hidden 1280 × 960 FS-UAE picture.
    "app": (126, 84, 1090, 836),
    "canvas": (126, 164, 1090, 756),
    "menu-3d": (504, 60, 708, 398),
    "menu-project": (126, 60, 720, 404),
    "block": (264, 270, 818, 460),
    "command": (126, 84, 858, 482),
    "paper": (264, 271, 818, 460),
    "file": (126, 84, 720, 404),
}


def stamped(seconds):
    minutes, remainder = divmod(seconds, 60)
    return f"{int(minutes):02d}:{remainder:04.1f}"


def sound(folder, workshop):
    folder.mkdir(parents=True, exist_ok=True)
    audio = np.zeros(sum(seconds for seconds, _ in SCENES.values()) * RATE, dtype=np.int16)
    scene_start = 0
    transcript = []
    for name, (duration, cues) in SCENES.items():
        transcript += [f"[{stamped(scene_start)}–{stamped(scene_start + duration)}] {name[3:].replace('-', ' ').title()}", ""]
        for index, (when, line) in enumerate(cues):
            take = folder / f"{name}-{index+1:02}.wav"
            result = subprocess.run(
                [workshop / "shared/voice/speak", take, line],
                stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
            )
            if result.returncode:
                raise RuntimeError(result.stderr)
            with wave.open(str(take), "rb") as reader:
                if (reader.getnchannels(), reader.getsampwidth(), reader.getframerate()) != (1, 2, RATE):
                    raise ValueError(f"Unexpected voice format in {take}")
                samples = np.frombuffer(reader.readframes(reader.getnframes()), dtype="<i2")
            limit = cues[index + 1][0] if index + 1 < len(cues) else duration
            if when + len(samples)/RATE > limit:
                raise ValueError(f"Narration overrun in {name} at {when}s, duration {len(samples)/RATE:.2f}s")
            start = round((scene_start + when) * RATE)
            audio[start:start+len(samples)] = samples
            transcript.append(f"{stamped(scene_start + when)}  {line}")
        transcript.append("")
        scene_start += duration
    with wave.open(str(folder / "narration.wav"), "wb") as writer:
        writer.setparams((1, 2, RATE, len(audio), "NONE", "not compressed"))
        writer.writeframes(audio.tobytes())
    (folder / "script.txt").write_text("\n".join(transcript) + "\n")


def intervals(takes, name, duration):
    cuts = json.loads((takes / f"{name}.json").read_text())
    frames = [(round(seconds * FPS), crop) for seconds, crop in cuts]
    bounded = [(frame, crop) for frame, crop in frames if frame < duration * FPS]
    for (first, crop), (last, _) in zip(bounded, bounded[1:] + [(duration * FPS, "")]):
        if last > first:
            yield first, last - first, crop


def picture(takes, folder, selected):
    folder.mkdir(parents=True, exist_ok=True)
    ffmpeg = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-nostdin", "-y"]
    for name, (duration, _) in SCENES.items():
        if selected is not None and name not in selected:
            continue
        for first, length, crop in intervals(takes, name, duration):
            x, y, width, height = CROPS[crop]
            frame = (
                f"crop={width}:{height}:{x}:{y},scale=1920:1080:flags=neighbor:"
                "force_original_aspect_ratio=decrease:force_divisible_by=2,"
                "pad=1920:1080:(ow-iw)/2:(oh-ih)/2:color=0x262a2e,setsar=1"
            )
            piece = folder / f"{name}-{first:04}.mp4"
            subprocess.run(ffmpeg + [
                "-ss", f"{first/FPS:.6f}", "-threads", "3", "-i", str(takes / f"{name}.mkv"),
                "-an", "-filter_threads", "2", "-vf", frame, "-r", str(FPS),
                "-frames:v", str(length), "-pix_fmt", "yuv420p", "-c:v", "libx264",
                "-threads", "4", "-crf", "16", "-preset", "veryfast", str(piece),
            ], check=True)
        print(f"Cut {name}", flush=True)


def finish(takes, folder, voice, target):
    pieces = []
    for name, (duration, _) in SCENES.items():
        for first, _, _ in intervals(takes, name, duration):
            piece = f"{name}-{first:04}.mp4"
            if not (folder / piece).is_file():
                raise FileNotFoundError(folder / piece)
            pieces.append(f"file {piece}\n")
    (folder / "picture.ffconcat").write_text("".join(pieces))
    target.mkdir(parents=True, exist_ok=True)
    subprocess.run([
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-nostdin", "-y",
        "-f", "concat", "-safe", "1", "-i", str(folder / "picture.ffconcat"),
        "-i", str(voice / "narration.wav"), "-map", "0:v", "-map", "1:a",
        "-c:v", "copy", "-af", "loudnorm=I=-16.5:TP=-2:LRA=6",
        "-ar", "48000", "-c:a", "aac", "-b:a", "160k",
        "-movflags", "+faststart", str(target / "plans-3d.mp4"),
    ], check=True)
    (target / "script.txt").write_text((voice / "script.txt").read_text())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("voice", "picture", "finish"))
    parser.add_argument("work", type=Path)
    parser.add_argument("workshop", type=Path)
    parser.add_argument("--scenes", nargs="+", choices=SCENES, help="cut only the named scenes")
    args = parser.parse_args()
    voice = args.work / "voice"
    cut = args.work / "cut"
    if args.action == "voice":
        sound(voice, args.workshop)
    elif args.action == "picture":
        picture(args.work / "takes", cut, args.scenes)
    else:
        finish(args.work / "takes", cut, voice, args.workshop / "programs/plans-3d/new/film")


if __name__ == "__main__":
    main()
