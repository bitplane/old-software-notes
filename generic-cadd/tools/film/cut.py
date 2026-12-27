#!/usr/bin/env python3
"""Cut the recorded CADD window, assemble the voice track, and write the MP4."""
from itertools import groupby
import argparse
import json
from pathlib import Path
import re
import subprocess
import wave

from take import FPS, wav

BASE = ["ffmpeg", "-hide_banner", "-nostdin", "-y", "-loglevel", "error", "-filter_threads", "2"]
WIDE = "scale=1440:1080:flags=lanczos"
# Crops are named in the screenplay. The DOS display was captured at 2×.
CROPS = {
    "sheet": (8, 42, 512, 358),
    "pairs": (120, 80, 314, 255),
    "notch": (123, 124, 308, 173),
}
VIDEO = [
    "-c:v", "libx264", "-preset", "veryfast", "-threads", "3", "-crf", "15",
    "-g", "60", "-bf", "0", "-pix_fmt", "yuv420p",
    "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709",
    "-color_trc", "bt709", "-an", "-map_metadata", "-1",
]


def ff(*args):
    subprocess.run([*BASE, *map(str, args)], check=True)


def framing(style):
    filters = []
    if style == "wide":
        filters.append(WIDE)
    else:
        x, y, width, height = (2 * n for n in CROPS[style])
        filters.append(f"crop={width}:{height}:{x}:{y}")
        output_height = min(1080, round(1920 * height / width / 2) * 2)
        output_width = min(1920, round(output_height * width / height / 2) * 2)
        filters.append(f"scale={output_width}:{output_height}:flags=lanczos")
    filters.extend(["pad=1920:1080:(ow-iw)/2:(oh-ih)/2:color=0x181818", "setsar=1",
                    "scale=out_color_matrix=bt709", "format=yuv420p"])
    return ",".join(filters)


def set_timeline(script):
    clock = 0
    lines = ["start_seconds\tend_seconds\tcue\tframing"]
    for beat in script:
        if "start" in beat:
            beat["in_frame"] = round(beat["start"] * FPS)
            beat["out_frame"] = round(beat["end"] * FPS)
            count = beat["out_frame"] - beat["in_frame"]
        else:
            count = round(beat["duration"] * FPS)
        beat["at_frame"] = clock
        beat["frames"] = count
        clock += count
        lines.append(f"{beat['at_frame']/FPS:.3f}\t{clock/FPS:.3f}\t{beat['cue']}\t{beat['framing']}")
    Path("timeline.tsv").write_text("\n".join(lines) + "\n")


def write_voice(script):
    with wave.open(str(wav(script[0]))) as source:
        channels, width, rate = source.getparams()[:3]

    def silence(samples):
        if samples < 0:
            raise ValueError("Speech runs past the cut")
        return bytes(samples * channels * width)

    with wave.open("voice.wav", "wb") as mix:
        mix.setnchannels(channels)
        mix.setsampwidth(width)
        mix.setframerate(rate)
        for beat in script:
            start = round(beat["at_frame"] / FPS * rate)
            end = round((beat["at_frame"] + beat["frames"]) / FPS * rate)
            lead = round(.24 * rate)
            with wave.open(str(wav(beat))) as source:
                if source.getparams()[:3] != (channels, width, rate):
                    raise ValueError(f"Unexpected wave format in {wav(beat)}")
                frames = source.getnframes()
                content = source.readframes(frames)
            mix.writeframesraw(silence(lead))
            mix.writeframesraw(content)
            mix.writeframesraw(silence(end - start - frames - lead))


def loudness_filter():
    target = "pan=stereo|c0=c0|c1=c0,loudnorm=I=-16.5:TP=-3.8:LRA=6"
    measure = subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostats", "-i", "voice.wav", "-af",
         target + ":print_format=json", "-f", "null", "-"],
        capture_output=True, text=True, check=True,
    )
    measured = json.loads(re.findall(r"\{[^{}]+\}", measure.stderr)[-1])
    keys = {"measured_I": "input_i", "measured_LRA": "input_lra", "measured_TP": "input_tp",
            "measured_thresh": "input_thresh", "offset": "target_offset"}
    return target + "".join(f":{key}={measured[value]}" for key, value in keys.items()) + ":linear=true"


def cut(take):
    script = [
        beat for beat in json.loads(Path("take.json").read_text())
        if beat["cue"] != "show-sizes"
    ]
    set_timeline(script)
    write_voice(script)
    segments = Path("segments")
    segments.mkdir(exist_ok=True)
    names = []
    # Keep a separate clip on either side of the removed cue.
    for i, ((recorded, style, _), group) in enumerate(
        groupby(script, key=lambda beat: (
            "start" in beat, beat["framing"], beat["id"] > 38,
        )), 1
    ):
        part = list(group)
        name = f"{i:02}.mp4"
        dest = segments / name
        count = sum(beat["frames"] for beat in part)
        if recorded:
            start = part[0]["in_frame"] / FPS
            source = ["-ss", f"{start:.6f}", "-i", take]
        else:
            source = ["-loop", "1", "-framerate", str(FPS), "-i", "shots/native-reopened.png"]
        print(f"{name}  {style:6}  {count/FPS:.2f}s", flush=True)
        filtergraph = f"{framing(style)},fps={FPS}"
        if recorded and part[-1]["cue"].startswith("reopen:"):
            filtergraph += ",tpad=stop_mode=clone:stop_duration=2.0"
        ff(*source, "-frames:v", count, "-vf", filtergraph, *VIDEO, dest)
        encoded = subprocess.check_output(
            ["ffprobe", "-v", "error", "-select_streams", "v:0",
             "-show_entries", "stream=nb_frames", "-of", "csv=p=0", dest], text=True,
        ).strip()
        if encoded != str(count):
            raise ValueError(f"{dest}: expected {count} frames, got {encoded!r}")
        names.append((name, count))

    join = segments / "join.txt"
    join.write_text("".join(f"file '{name}'\nduration {count/FPS:.9f}\n"
                            for name, count in names))
    mux(join)


def mux(join):
    ff("-f", "concat", "-safe", "1", "-i", join, "-i", "voice.wav",
       "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-af", loudness_filter(),
       "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-shortest", "-movflags", "+faststart",
       "-map_metadata", "-1", "generic-cadd.mp4")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--take", type=Path, default=Path("take.mkv"))
    parser.add_argument("--mux-only", action="store_true")
    args = parser.parse_args()
    if args.mux_only:
        mux(Path("segments/join.txt"))
    else:
        cut(args.take)
