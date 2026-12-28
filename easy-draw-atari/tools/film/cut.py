#!/usr/bin/env python3
"""Assemble the two takes, match the workshop narration level and write the timeline."""

import argparse
import json
from pathlib import Path
import re
import subprocess
import wave

from record import FPS, LEAD, lines

FILM = Path(__file__).resolve().parents[1]
FFMPEG = ["nice", "-n", "5", "ffmpeg", "-y", "-nostdin", "-hide_banner", "-loglevel", "error",
          "-filter_threads", "2"]
WIDE = "scale=1728:1080:flags=neighbor,pad=1920:1080:96:0:color=0x1d1d1d,setsar=1"
VIDEO = [
    "-r", str(FPS), "-c:v", "libx264", "-threads", "3", "-preset", "veryfast",
    "-crf", "15", "-pix_fmt", "yuv420p", "-color_range", "tv", "-colorspace", "bt709",
    "-color_primaries", "bt709", "-color_trc", "bt709",
    "-video_track_timescale", "30000", "-movie_timescale", "30000",
]


def close(x, y, width, height):
    return f"crop={width}:{height}:{x}:{y},scale=1920:1080:flags=neighbor,setsar=1"


LABEL = close(90, 72, 496, 279)
BASKET = close(65, 125, 240, 135)
HEADING = close(270, 85, 320, 180)
SIZE_NOTE = (
    "drawtext=font=DejaVu Sans:text='5 × 2½ in':fontcolor=white:fontsize=36:"
    "x=393:y=906:box=1:boxcolor=0x242424:boxborderw=11"
)


def layout(cue, frames):
    # Keep menus and the editing strip in the wide view until the operation lands.
    if cue in {"01a", "01b", "06c", "08a", "08b"}:
        return [(frames, LABEL)]
    if cue == "02e":
        reveal = min(102, frames)
        return [(reveal, WIDE), (frames - reveal, f"{WIDE},{SIZE_NOTE}")]
    if cue == "02f":
        return [(frames, f"{WIDE},{SIZE_NOTE}")]
    if cue == "04c":
        reveal = min(111, frames)
        return [(reveal, WIDE), (frames - reveal, HEADING)]
    if cue == "06d":
        return [(frames, BASKET)]
    return [(frames, WIDE)]


def timing(directory, name):
    result = {}
    for line in (directory / f"{name}.tsv").read_text().splitlines():
        cue, first, count = line.split("\t")
        result[cue] = (directory / f"{name}.mkv", int(first), int(count))
    return result


def ff(*args, **kwargs):
    return subprocess.run([*FFMPEG, *map(str, args)], check=True, **kwargs)


def encode(source, first, count, filters, dest):
    seek = max(0, first / FPS - 0.007)
    ff("-ss", f"{seek:.6f}", "-i", source, "-vf",
       f"{filters},tpad=stop_mode=clone:stop_duration=0.5", "-frames:v", count,
       "-an", *VIDEO, dest)


def make_mix(cues, voices, output):
    with wave.open(str(voices / "01a.wav"), "rb") as first:
        params = first.getparams()
    with wave.open(str(output), "wb") as mix:
        mix.setparams(params)
        frame = 0
        for cue, (_, _, frames) in cues.items():
            with wave.open(str(voices / f"{cue}.wav"), "rb") as source:
                if source.getparams()[:3] != params[:3]:
                    raise ValueError(f"Unexpected WAV parameters for {cue}")
                samples = source.getnframes()
                pcm = source.readframes(samples)
            pcm_width = params.sampwidth * params.nchannels
            lead = round(LEAD * params.framerate)
            budget = (round((frame + frames) * params.framerate / FPS)
                      - round(frame * params.framerate / FPS))
            trail = budget - lead - samples
            if trail < 0:
                raise ValueError(f"Narration overruns {cue}")
            mix.writeframesraw(bytes(lead * pcm_width) + pcm + bytes(trail * pcm_width))
            frame += frames


def normalizer(path):
    filt = "pan=stereo|c0=c0|c1=c0,loudnorm=I=-16.5:TP=-3.8:LRA=6"
    report = subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostats", "-i", str(path),
         "-af", filt + ":print_format=json", "-f", "null", "-"],
        check=True, capture_output=True, text=True,
    ).stderr
    measured = json.loads(re.findall(r"\{[^{}]+\}", report)[-1])
    keys = {"I": "input_i", "LRA": "input_lra", "TP": "input_tp", "thresh": "input_thresh"}
    values = ":".join(f"measured_{a}={measured[b]}" for a, b in keys.items())
    return f"{filt}:{values}:offset={measured['target_offset']}:linear=true"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--body", type=Path, nargs="+", required=True)
    parser.add_argument("--opening", type=Path, required=True)
    parser.add_argument("--voices", type=Path, required=True)
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    work = args.work.resolve()
    work.mkdir(parents=True, exist_ok=True)
    takes = timing(args.opening, "opening")
    for directory in args.body:
        takes.update(timing(directory, "body"))
    cues = {cue: takes[cue] for cue in lines()}
    mix = work / "narration.wav"
    make_mix(cues, args.voices, mix)

    timeline = ["cue\tstart_seconds\tend_seconds"]
    clips = []
    elapsed = 0
    for cue, (source, first, frames) in cues.items():
        print(f"{cue}  {elapsed / FPS:6.2f}–{(elapsed + frames) / FPS:6.2f}s", flush=True)
        for index, (count, filters) in enumerate(layout(cue, frames), 1):
            if count:
                dest = work / f"{cue}-{index}.mp4"
                encode(source, first, count, filters, dest)
                clips.append(dest)
            first += count
        timeline.append(f"{cue}\t{elapsed / FPS:.3f}\t{(elapsed + frames) / FPS:.3f}")
        elapsed += frames
    (work / "timeline.tsv").write_text("\n".join(timeline) + "\n")

    join = work / "join.txt"
    join.write_text("".join(f"file '{path.name}'\n" for path in clips))
    ff("-f", "concat", "-safe", "1", "-i", join, "-i", mix, "-map", "0:v", "-map", "1:a",
       "-c:v", "copy", "-af", normalizer(mix), "-c:a", "aac", "-b:a", "160k", "-ar", "48000",
       "-map_metadata", "-1", "-video_track_timescale", "30000", "-movie_timescale", "30000",
       "-movflags", "+faststart", args.output)


if __name__ == "__main__":
    main()
