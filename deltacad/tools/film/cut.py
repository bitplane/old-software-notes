#!/usr/bin/env python3
"""Make the timed voice track and cut the DeltaCad screen capture."""

import argparse
import json
from pathlib import Path
import re
import subprocess
import wave


RATE = 22_050
OPENING = 18
END = 345
OPENING_SOURCE = 331
TARGET = "I=-16.5:TP=-2.0:LRA=7"


def voice_track(work, speak):
    script = Path(__file__).with_name("narration.tsv")
    clips = work / "voice"
    clips.mkdir(exist_ok=True)
    track = bytearray(END * RATE * 2)
    end = 0
    for number, line in enumerate(script.read_text().splitlines(), 1):
        timestamp, words = line.split("\t", 1)
        offset = round(float(timestamp) * RATE) * 2
        path = clips / f"{number:02}.wav"
        subprocess.run([str(speak), str(path), words], check=True)
        with wave.open(str(path), "rb") as clip:
            if (clip.getframerate(), clip.getnchannels(), clip.getsampwidth()) != (RATE, 1, 2):
                raise ValueError(f"Unexpected voice format in {path}")
            samples = clip.readframes(clip.getnframes())
        if offset < end or offset + len(samples) > len(track):
            raise ValueError(f"Line {number} at {timestamp} overlaps the previous line or film end")
        end = offset + len(samples)
        track[offset:end] = samples

    with wave.open(str(work / "narration.wav"), "wb") as output:
        output.setparams((1, 2, RATE, 0, "NONE", "not compressed"))
        output.writeframes(track)


def normalize(work):
    voice = work / "narration.wav"
    report = subprocess.run([
        "ffmpeg", "-hide_banner", "-nostats", "-i", str(voice), "-af",
        f"loudnorm={TARGET}:print_format=json", "-f", "null", "-",
    ], check=True, capture_output=True, text=True)
    stats = json.loads(re.search(r'\{[^{}]*"input_i"[^{}]*\}', report.stderr).group())
    measurements = {
        "measured_I": "input_i", "measured_TP": "input_tp",
        "measured_LRA": "input_lra", "measured_thresh": "input_thresh",
        "offset": "target_offset",
    }
    params = ":".join(f"{key}={stats[value]}" for key, value in measurements.items())
    return f"loudnorm={TARGET}:{params}:linear=true"


def render(work, output):
    take = work / "take.mkv"
    voice = work / "narration.wav"
    subprocess.run([
        "ffmpeg", "-hide_banner", "-loglevel", "warning", "-nostdin", "-y",
        "-ss", str(OPENING_SOURCE), "-t", str(OPENING), "-i", str(take),
        "-t", str(END - OPENING), "-i", str(take), "-i", str(voice),
        "-filter_complex_threads", "2", "-filter_complex",
        "[0:v][1:v]concat=n=2:v=1:a=0,"
        "fps=30,scale=1920:1080:flags=lanczos:in_color_matrix=bt601:out_color_matrix=bt709,"
        "setsar=1,format=yuv420p[v]",
        "-map", "[v]", "-map", "2:a", "-af", normalize(work),
        "-c:v", "libx264", "-threads:v", "5", "-preset", "fast", "-crf", "15",
        "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
        "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-movflags", "+faststart",
        "-metadata", "title=A weaving shuttle in DeltaCad 2.4 (Windows, 1997)", str(output),
    ], check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("voice").add_argument("speak", type=Path)
    commands.add_parser("render").add_argument("output", type=Path)
    args = parser.parse_args()
    work = args.work.resolve()
    if args.command == "voice":
        voice_track(work, args.speak.resolve())
    else:
        render(work, args.output)


if __name__ == "__main__":
    main()
