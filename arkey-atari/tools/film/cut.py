#!/usr/bin/env python3
"""Frame a recorded ARKEY take and align its locally generated voice lines."""
import argparse
import itertools
import json
from pathlib import Path
import re
import shutil
import subprocess
import wave

FPS = 30
FRAMES = {
    "full": (640, 400, 0, 0),
    "readout": (512, 320, 120, 78),
    "plan": (512, 320, 64, 67),
    "detail": (416, 260, 112, 137),
}

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("recording", type=Path, help="directory with take.mkv and take-timing.json")
parser.add_argument("voice", type=Path, help="directory with narration WAVs")
parser.add_argument("work", type=Path, help="directory for edit intermediates")
parser.add_argument("output", type=Path)
parser.add_argument("--retake", type=Path, help="replace the ending from the first scene in this timeline")
parser.add_argument("--reuse-parts", action="store_true",
                    help="reuse complete parts when rerunning the same edit after an interruption")
args = parser.parse_args()
args.work.mkdir(parents=True, exist_ok=True)

scenes = json.loads((args.recording / "take-timing.json").read_text())
if args.retake:
    ending = json.loads(args.retake.read_text())
    replace_at = [scene["scene"] for scene in scenes].index(ending[0]["scene"])
    scenes = scenes[:replace_at] + ending

    # Keep the File menu on screen and close on the unobstructed model.
    ending_scenes = {scene["scene"]: scene for scene in ending}
    menu = ending_scenes["save_limit"]
    menu["end"] = menu["start"] + 9.0
    menu["motion_seconds"] = 5.1
    final = ending_scenes["finish"]
    final["start"] = menu["start"] + 0.6
    final["end"] = final["start"] + 9.0
    final["motion_seconds"] = 1 / FPS

audio_path = args.work / "narration.wav"
frame_count = 0
movie_timing = []
for scene in scenes:
    scene["first_frame"] = round(scene["start"] * FPS)
    scene["end_frame"] = round(scene["end"] * FPS)
    scene["output_first"] = frame_count
    frame_count += scene["end_frame"] - scene["first_frame"]
    scene["output_end"] = frame_count
    if scene["frame"] not in FRAMES:
        raise SystemExit(f"Unknown framing for {scene['scene']}: {scene['frame']}")
    movie_timing.append({
        "scene": scene["scene"],
        "start": scene["output_first"] / FPS,
        "end": scene["output_end"] / FPS,
    })
(args.work / "movie-timing.json").write_text(json.dumps(movie_timing, indent=2) + "\n")

sample_rate = 22050
samples = bytearray(round(frame_count * sample_rate / FPS) * 2)

for scene in scenes:
    start = scene["output_first"] / FPS + 0.32
    with wave.open(str(args.voice / f"{scene['scene']}.wav")) as input_audio:
        if (input_audio.getframerate(), input_audio.getnchannels(), input_audio.getsampwidth()) != (sample_rate, 1, 2):
            raise ValueError(f"Unexpected narration format in {scene['scene']}")
        clip = input_audio.readframes(input_audio.getnframes())
    position = round(start * sample_rate) * 2
    end = position + len(clip)
    if end > round(scene["output_end"] * sample_rate / FPS) * 2:
        raise ValueError(f"Narration extends past scene {scene['scene']}")
    samples[position:end] = clip

with wave.open(str(audio_path), "wb") as output_audio:
    output_audio.setparams((1, 2, sample_rate, 0, "NONE", "not compressed"))
    output_audio.writeframes(samples)

analysis = subprocess.run(
    ["ffmpeg", "-hide_banner", "-i", str(audio_path), "-af", "volumedetect", "-f", "null", "-"],
    check=True, capture_output=True, text=True,
).stderr
gain = -21 - float(re.search(r"mean_volume: (-?[0-9.]+) dB", analysis)[1])

def view_key(scene):
    return scene.get("source", "take.mkv"), scene["frame"], scene.get("motion_seconds")


def part_complete(part, frame_count):
    if not args.reuse_parts or not part.is_file():
        return False
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0",
         "-show_entries", "stream=width,height,nb_frames", "-of", "json", str(part)],
        capture_output=True, text=True,
    )
    if result.returncode:
        return False
    streams = json.loads(result.stdout)["streams"]
    return streams == [{"width": 1920, "height": 1080, "nb_frames": str(frame_count)}]


parts = []
for index, ((source, framing, motion), group) in enumerate(itertools.groupby(scenes, key=view_key)):
    group = list(group)
    start = group[0]["first_frame"]
    count = group[-1]["output_end"] - group[0]["output_first"]
    width, height, x, y = FRAMES[framing]
    frame_filter = (
        f"crop={width}:{height}:{x}:{y},"
        f"scale={width * 4}:{height * 4}:flags=neighbor,"
        "scale=1728:1080:flags=area,pad=1920:1080:96:0:color=0x17191b,setsar=1"
    )
    if motion is not None:
        live_frames = round(motion * FPS)
        frame_filter = f"trim=end_frame={live_frames},tpad=stop_mode=clone:stop={count - live_frames}," + frame_filter
    part = args.work / f"part-{index:02d}.mp4"
    parts.append("file " + part.name)
    if part_complete(part, count):
        print(f"Reused {group[0]['scene']} through {group[-1]['scene']}", flush=True)
        continue
    subprocess.run(
        [
            "ffmpeg", "-v", "error", "-nostdin", "-y", "-ss", f"{start / FPS:.6f}",
            "-threads", "2", "-i", str(args.recording / source), "-an",
            "-filter_threads", "2", "-vf", frame_filter, "-frames:v", str(count),
            "-r", str(FPS), "-c:v", "libx264", "-preset", "veryfast", "-tune", "animation",
            "-crf", "16", "-pix_fmt", "yuv420p", "-threads", "4",
            "-movie_timescale", "30000", str(part),
        ],
        check=True,
    )
    print(f"Rendered {group[0]['scene']} through {group[-1]['scene']}", flush=True)

parts_path = args.work / "parts.ffconcat"
parts_path.write_text("ffconcat version 1.0\n" + "\n".join(parts) + "\n")
master = args.work / "finished.mp4"
title = (Path(__file__).resolve().parents[1] / "arkey-atari.txt").read_text().splitlines()[0]
subprocess.run(
    [
        "ffmpeg", "-v", "error", "-nostdin", "-y", "-f", "concat", "-i", str(parts_path),
        "-i", str(audio_path), "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy",
        "-af", f"volume={gain:.1f}dB,alimiter=limit=0.66:level=0:latency=1",
        "-ar", "48000", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart",
        "-movie_timescale", "30000",
        "-metadata", f"title={title}", "-metadata", "language=eng", str(master),
    ],
    check=True,
)
shutil.copyfile(master, args.output)
