#!/usr/bin/env python3
"""Cut the three QuikGrid takes, enlarge dialogs, and mix the workshop voice."""
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import re
import subprocess
import sys
import wave

WORK, OUTPUT = map(Path, sys.argv[1:3])
SHOTS = WORK / "shots"
FPS = 30
RATE = 22050
TARGET_LUFS = -16.5
FFMPEG = ["ffmpeg", "-hide_banner", "-nostdin", "-loglevel", "error", "-y"]


def run(*args):
    subprocess.run([*FFMPEG, *map(str, args)], check=True)


def ramp(second):
    t = f"clip((on-{round(second * FPS)})/12,0,1)"
    return f"({t}*{t}*(3-2*{t}))"


def coordinate(positions, initial):
    values = [str(initial)]
    previous = initial
    for second, target in positions:
        if second == 0:
            values = [str(target)]
        elif previous != target:
            values.append(f"{target - previous:+}*{ramp(second)}")
        previous = target
    return "".join(values)


def render(item):
    number, shot = item
    edits = shot["zoom"]
    filters = ["fps=30", "tpad=stop_mode=clone:stop_duration=0.30"]
    if edits:
        width = coordinate([(second, size) for second, size, _, _ in edits], 1024)
        x = coordinate([(second, x * 2) for second, _, x, _ in edits], 0)
        y = coordinate([(second, y * 2) for second, _, _, y in edits], 0)
        filters += ["scale=2048:1536:flags=lanczos",
                    f"zoompan=z='1024/({width})':x='{x}':y='{y}':d=1:s=1440x1080:fps=30"]
    else:
        filters.append("scale=1440:1080:flags=lanczos")
    filters += ["setsar=1", "pad=1920:1080:240:0:color=0x101216"]
    if number == "18":
        tail_start = (shot["frames"] - 20) / FPS
        filters.append(f"fade=t=out:st={tail_start:.3f}:d=0.65")
    render_path = SHOTS / f"edit-{number}.mp4"
    run("-filter_threads", 2, "-i", SHOTS / f"{number}.mkv", "-vf", ",".join(filters),
        "-an", "-frames:v", shot["frames"], "-c:v", "libx264", "-threads", 3,
        "-preset", "fast", "-crf", 17, "-pix_fmt", "yuv420p",
        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", render_path)
    print(f"Cut cue {number}.", flush=True)
    return render_path


def narration(timeline):
    path = WORK / "narration.wav"
    with wave.open(str(path), "wb") as output:
        output.setparams((1, 2, RATE, 0, "NONE", "not compressed"))
        for number, shot in timeline:
            with wave.open(str(WORK / "voice" / f"{number}.wav")) as source:
                assert (source.getnchannels(), source.getsampwidth(), source.getframerate()) == (1, 2, RATE)
                lead = round(shot["voice_lead"] * RATE)
                tail = shot["frames"] * RATE // FPS - lead - source.getnframes()
                assert tail >= 0
                output.writeframes(b"\0" * (2 * lead))
                output.writeframes(source.readframes(source.getnframes()))
                output.writeframes(b"\0" * (2 * tail))
    return path


def read_timeline(numbers):
    return [(number, json.loads((SHOTS / f"timing-{number}.json").read_text())) for number in numbers]


def cut(timeline):
    with ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(render, timeline))


def mix(timeline):
    edited = [SHOTS / f"edit-{number}.mp4" for number, _ in timeline]
    voice = narration(timeline)
    meter = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", voice, "-af", "ebur128", "-f", "null", "-"],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True).stderr
    measured = float(re.findall(r"\bI:\s+([-\d.]+) LUFS", meter)[-1])
    concat = SHOTS / "edit-list.txt"
    concat.write_text("".join(f"file '{path.name}'\n" for path in edited))
    run("-f", "concat", "-safe", 0, "-i", concat, "-i", voice, "-map", "0:v:0", "-map", "1:a:0",
        "-c:v", "copy", "-af", f"volume={TARGET_LUFS - measured:.2f}dB,alimiter=limit=0.84:level=0:latency=1",
        "-c:a", "aac", "-b:a", "128k", "-ar", 48000, "-movflags", "+faststart", OUTPUT)


if __name__ == "__main__":
    if sys.argv[3:4] == ["--cut"]:
        cut(read_timeline(sys.argv[4:]))
    else:
        timeline = read_timeline([f"{number:02d}" for number in range(1, 19)])
        if sys.argv[3:4] != ["--mux"]:
            cut(timeline)
        mix(timeline)
