#!/usr/bin/env python3
"""Cut the capture takes, lay in the narration, and encode the finished film."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import argparse
import json
import subprocess
import wave

FPS = 30
SCENES = [
    ("01-intro", [("01-intro", 14)]),
    ("02-pen", [("02-pen", 13)]),
    ("03-point", [("03-point", 9.5)]),
    ("04-frame", [("04-frame", 12)]),
    ("05-inner", [("05-inner", 10.5)]),
    ("06-circle", [("06-circle", 11.6)]),
    ("07-cluster", [("07-cluster", 11.2)]),
    ("08-fill", [("08a-fill", 11.7), ("08b-fill", 6.3)]),
    ("09-shaft", [("09-shaft", 14.5)]),
    ("10-head", [("10-head", 15)]),
    ("11-arrow", [("11-arrow", 10.5)]),
    ("12-grid", [("12-grid", 14.5)]),
    ("13-type-top", [("13-type-top", 17.3)]),
    ("14-type-bottom", [("14-type-bottom", 13.2)]),
    ("15-save", [("15a-save", 10.8), ("15b-status", 3)]),
    ("16-colour", [("16a-menu", 3.5), ("16b-load", 6), ("16c-grey", 3.6)]),
    ("17-pot", [("17-pot", 13)]),
    ("18-paint", [("18-paint", 18.5)]),
    ("18b-edges", [("18b-edges", 10.3)]),
    ("19-gp", [("19a-gp", 9), ("19b-status", 5.2)]),
    ("20-return", [("20-return", 12.5)]),
]


def ffmpeg(*args, **kwargs):
    return subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-y", *map(str, args)],
                          check=True, **kwargs)


def take(input_dir, cut_dir, clip):
    name, seconds = clip
    output = cut_dir / (name + ".mp4")
    ffmpeg("-v", "error", "-i", input_dir / (name + ".mkv"), "-an",
           "-frames:v", round(FPS * seconds), "-vf",
           "fps=30,tpad=stop_mode=clone:stop_duration=2,"
           "scale=1620:1080:flags=neighbor,pad=1920:1080:150:0:black,setsar=1",
           "-c:v", "libx264", "-preset", "fast", "-crf", "17", "-pix_fmt", "yuv420p",
           "-threads", "3", output)
    return output


def narration(voice_dir, output):
    with wave.open(str(output), "wb") as track:
        track.setnchannels(1)
        track.setsampwidth(2)
        track.setframerate(22050)
        for name, clips in SCENES:
            with wave.open(str(voice_dir / (name + ".wav")), "rb") as sample:
                if (sample.getnchannels(), sample.getsampwidth(), sample.getframerate()) != (1, 2, 22050):
                    raise ValueError(f"Unexpected audio format in {name}")
                voice = sample.readframes(sample.getnframes())
            frames = sum(round(FPS * seconds) for _, seconds in clips)
            lead = round(.45 * 22050)
            tail = frames * 735 - lead - len(voice) // 2
            if tail < 0:
                raise ValueError(f"Narration runs past its scene in {name}")
            track.writeframes(b"\0\0" * lead + voice + b"\0\0" * tail)


def loudness(path):
    targets = "I=-16.5:TP=-1.5:LRA=7"
    result = ffmpeg("-i", path, "-af", f"loudnorm={targets}:print_format=json",
                    "-f", "null", "-", capture_output=True, text=True)
    measurements, _ = json.JSONDecoder().raw_decode(result.stderr[result.stderr.rindex("{"):])
    args = (("measured_I", "input_i"), ("measured_TP", "input_tp"),
            ("measured_LRA", "input_lra"), ("measured_thresh", "input_thresh"),
            ("offset", "target_offset"))
    measured = ":".join(f"{setting}={measurements[field]}" for setting, field in args)
    return f"loudnorm={targets}:{measured}:linear=true"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("takes", type=Path)
    parser.add_argument("voice", type=Path)
    parser.add_argument("work", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.work.mkdir(parents=True, exist_ok=True)
    wav = args.work / "narration.wav"
    narration(args.voice, wav)
    clips = [clip for _, group in SCENES for clip in group]
    with ThreadPoolExecutor(3) as pool:
        paths = list(pool.map(lambda clip: take(args.takes, args.work, clip), clips))
    playlist = args.work / "concat.txt"
    playlist.write_text("".join(f"file '{path.name}'\n" for path in paths))
    ffmpeg("-v", "warning", "-f", "concat", "-safe", 1, "-i", playlist, "-i", wav,
           "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-af", loudness(wav),
           "-c:a", "aac", "-ar", "48000", "-b:a", "160k", "-movflags", "+faststart",
           "-metadata", "title=A blueberry sign in Flexidraw 5.5 (Commodore 64, 1987)",
           args.output)


if __name__ == "__main__":
    main()
