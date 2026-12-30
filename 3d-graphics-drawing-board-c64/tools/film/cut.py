#!/usr/bin/env python3
"""Cut native VICE frames against the scene narration and make a 1080p master."""
import itertools
import json
import math
from pathlib import Path
import subprocess
import sys
import wave

from PIL import Image

FPS = 30
FILM = Path(__file__).resolve().parent.parent
work = Path(sys.argv[1]).resolve()
output = Path(sys.argv[2]).resolve()
manifest = json.loads((work / "frames.json").read_text())
manifest["purpose"] = [[manifest["finish"][-1][0], 7.4]]


def select(frames, start, end):
    """Take a continuous interval of the recorded moment."""
    selected = []
    elapsed = 0.0
    for image, seconds in frames:
        overlap = min(elapsed + seconds, end) - max(elapsed, start)
        if overlap > 0:
            selected.append((image, overlap))
        elapsed += seconds
    return selected


for line in (FILM / "plan/edits.tsv").read_text().splitlines()[1:]:
    destination, source, start, end = line.split("\t")
    manifest[destination] = select(manifest[source], float(start), float(end))

scene_names = [
    line.split("\t", 1)[0] for line in (FILM / "plan/script.tsv").read_text().splitlines()
]


def timestamp(frames):
    seconds = frames / FPS
    minutes, seconds = divmod(seconds, 60)
    return f"{int(minutes):02}:{seconds:06.3f}"


def timeline():
    frame_number = 0
    with wave.open(str(work / "narration.wav"), "wb") as soundtrack:
        with (work / "timeline.tsv").open("w") as notes:
            notes.write("start\tend\tscene\tvoice start\tvoice end\n")
            for scene in scene_names:
                with wave.open(str(work / "voice" / f"{scene}.wav"), "rb") as voice:
                    params = (voice.getnchannels(), voice.getsampwidth(), voice.getframerate())
                    if frame_number == 0:
                        soundtrack.setnchannels(params[0])
                        soundtrack.setsampwidth(params[1])
                        soundtrack.setframerate(params[2])
                    assert params == (1, 2, 22050)
                    samples = voice.readframes(voice.getnframes())
                source = manifest[scene]
                runtime = sum(seconds for _, seconds in source)
                speech = len(samples) / 2 / params[2]

                # Keep the icon selections and cursor movement readable. Condense
                # repetitive travel, then leave the final frame up for the spoken result.
                lead = 0.18 if scene == "title" else 0.45
                tail = 2.7 if scene == "finish" else 0.75
                picture_time = speech + (1.6 if runtime > 18 else 0.55)
                if scene in {"title", "purpose", "finish"}:
                    picture_time = runtime
                speed = runtime / picture_time
                duration = max(speech + lead + tail, picture_time + 0.4)
                frame_count = math.ceil(duration * FPS)
                samples_count = round((frame_number + frame_count) * params[2] / FPS) - round(
                    frame_number * params[2] / FPS
                )
                lead_samples = round(lead * params[2])
                tail_samples = samples_count - lead_samples - len(samples) // 2
                soundtrack.writeframes(b"\0\0" * lead_samples + samples + b"\0\0" * tail_samples)

                frame_ends = list(itertools.accumulate(seconds / speed for _, seconds in source))
                seq = []
                index = 0
                for local_frame in range(frame_count):
                    while index + 1 < len(source) and local_frame / FPS >= frame_ends[index]:
                        index += 1
                    seq.append(source[index][0])
                notes.write(
                    f"{timestamp(frame_number)}\t{timestamp(frame_number + frame_count)}\t{scene}\t"
                    f"{timestamp(frame_number + lead * FPS)}\t"
                    f"{timestamp(frame_number + (lead + speech) * FPS)}\n"
                )
                frame_number += frame_count
                yield from seq


sequence = list(timeline())
video = [
    "ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "warning", "-y",
    "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "360x272", "-r", str(FPS), "-i", "pipe:0",
    "-i", str(work / "narration.wav"), "-filter_threads", "2",
    "-vf", "crop=360:240:0:16,scale=1600:1080:flags=neighbor,pad=1920:1080:160:0:black,setsar=1",
    "-af", "loudnorm=I=-16.5:TP=-1.5:LRA=7:linear=false",
    "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-tune", "animation",
    "-threads", "5", "-pix_fmt", "yuv420p", "-c:a", "aac", "-ar", "48000", "-b:a", "160k",
    "-movflags", "+faststart", str(output),
]
with subprocess.Popen(video, stdin=subprocess.PIPE) as ffmpeg:
    for frame, group in itertools.groupby(sequence):
        with Image.open(work / "frames" / f"{frame:05}.png") as image:
            pixels = image.convert("RGB").tobytes()
        ffmpeg.stdin.write(pixels * len(list(group)))
    ffmpeg.stdin.close()
    if ffmpeg.wait():
        raise RuntimeError("ffmpeg failed to encode the film")
