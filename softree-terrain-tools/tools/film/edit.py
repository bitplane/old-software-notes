#!/usr/bin/env python3
"""Cut the Terrain recordings at cue marks and lay in the rendered narration."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import subprocess
import wave

import numpy as np

# Native VGA crop rectangles (x, y, width, height). The full plane is
# retained for menu actions and every crop keeps the relevant dialog or map whole.
FRAMES = {
    "full": (0, 0, 640, 480),
    "map": (208, 104, 400, 296),
    "scale": (156, 68, 328, 352),
    "new": (83, 130, 474, 220),
    "coordinate": (0, 30, 640, 420),
    "line": (72, 55, 496, 370),
    "labels": (71, 64, 498, 360),
    "advanced": (72, 64, 444, 312),
    "stations": (0, 59, 610, 250),
}
FPS = 30
MATTE = "0x16191e"


def ffmpeg(*args, capture=False):
    return subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostdin", "-loglevel", "info" if capture else "error",
         "-y", *map(str, args)],
        check=True, stdout=subprocess.PIPE if capture else None,
        stderr=subprocess.PIPE if capture else None, text=capture,
    )


def timeline(media):
    shots = []
    lines = []
    chapters = {}
    offset = 0
    for scene in ("opener", "film"):
        source = media / f"{scene}.mkv"
        cues = json.loads((media / f"{scene}.json").read_text())
        intervals = cues["shots"]
        first = round(intervals[0][0] * FPS)
        kept = []
        for (start, view, name), (end, _, _) in zip(intervals, intervals[1:]):
            start = round(start * FPS)
            end = round(end * FPS)
            if view == "skip":
                continue
            chapters[name] = offset / FPS
            kept.append((start, end, offset))
            if (shots and shots[-1][0] == source and shots[-1][3] == view
                    and shots[-1][2] == start):
                shots[-1] = (source, shots[-1][1], end, view)
            else:
                shots.append((source, start, end, view))
            offset += end - start
        for when, cue in cues["lines"]:
            frame = max(first, when * FPS)
            for start, end, position in kept:
                if start <= frame < end:
                    lines.append(((position + frame - start) / FPS, cue))
                    break
            else:
                raise ValueError(f"Speech cue {cue} starts in discarded footage.")
    return shots, lines, offset / FPS, chapters


def encode(task):
    target, (source, start, end, view) = task
    x, y, width, height = FRAMES[view]
    scale = min(1920 / width, 1080 / height)
    out_width, out_height = [round(n * scale / 2) * 2 for n in (width, height)]
    filters = (
        f"crop={width}:{height}:{x}:{y},"
        f"scale={out_width}:{out_height}:flags=neighbor:out_color_matrix=bt709,"
        f"pad=1920:1080:(ow-iw)/2:(oh-ih)/2:color={MATTE},"
        "setsar=1,format=yuv420p"
    )
    ffmpeg("-ss", f"{start / FPS:.6f}", "-threads", 2, "-i", source,
           "-filter_threads", 2, "-vf", filters, "-r", FPS, "-frames:v", end-start,
           "-an", "-c:v", "libx264", "-threads", 3, "-preset", "veryfast", "-crf", 16,
           "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", target)
    print(f"Cut {target.stem}: {view} ({(end-start)/FPS:.2f} s)", flush=True)


def mix(lines, duration, voice, target):
    rate = 22050
    data = np.zeros(round(rate * duration), dtype=np.int16)
    previous_end = 0
    for when, cue in lines:
        with wave.open(str(voice / f"{cue}.wav")) as source:
            assert source.getframerate() == rate and source.getnchannels() == 1
            samples = np.frombuffer(source.readframes(source.getnframes()), dtype="<i2")
        at = round(when * rate)
        end = at + len(samples)
        if at < previous_end or end > len(data):
            raise ValueError(f"Speech cue {cue} overlaps another cue or the end of the cut.")
        data[at:end] = samples
        previous_end = end
    with wave.open(str(target), "wb") as destination:
        destination.setparams((1, 2, rate, 0, "NONE", "not compressed"))
        destination.writeframes(data.astype("<i2", copy=False).tobytes())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("media", type=Path, help="location of both MKVs and cue JSONs")
    parser.add_argument("voice", type=Path, help="location of the rendered voice WAVs")
    parser.add_argument("work", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.work.mkdir(parents=True, exist_ok=True)
    shots, lines, duration, chapters = timeline(args.media)
    (args.work / "shot-times.json").write_text(json.dumps(chapters, indent=2) + "\n")
    speech = args.work / "narration.wav"
    mix(lines, duration, args.voice, speech)
    target = [args.work.resolve() / f"cut-{i:02}.mp4" for i in range(len(shots))]
    with ThreadPoolExecutor(max_workers=2) as pool:
        list(pool.map(encode, zip(target, shots)))
    concat = args.work / "cuts.ffconcat"
    concat.write_text("ffconcat version 1.0\n" + "".join(f"file {path.name}\n" for path in target))
    measure = ffmpeg("-i", speech, "-af",
                     "loudnorm=I=-16.5:LRA=7:TP=-1.5:print_format=json",
                     "-f", "null", "-", capture=True)
    report = json.loads(measure.stderr[measure.stderr.index('{'):measure.stderr.rindex('}')+1])
    volume = (
        "loudnorm=I=-16.5:LRA=7:TP=-1.5:linear=true"
        f":measured_I={report['input_i']}:measured_LRA={report['input_lra']}"
        f":measured_TP={report['input_tp']}:measured_thresh={report['input_thresh']}"
        f":offset={report['target_offset']}"
    )
    ffmpeg("-f", "concat", "-safe", 0, "-i", concat, "-i", speech,
           "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", volume,
           "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-movflags", "+faststart",
           "-metadata", "title=A Farm Lane Ditch in Softree Terrain Tools 3.11",
           args.output)


if __name__ == "__main__":
    main()
