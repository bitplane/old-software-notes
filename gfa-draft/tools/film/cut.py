#!/usr/bin/env python3
"""Frame and assemble the Atari capture with the timed narration."""

import argparse
from array import array
import json
from pathlib import Path
import subprocess
import wave

from framing import END, VIEWS

HERE = Path(__file__).resolve().parent
FPS = 30


def ffmpeg(*args):
    subprocess.run(
        ["ffmpeg", "-nostdin", "-y", "-hide_banner", "-loglevel", "error", *map(str, args)],
        check=True,
    )


def narration(wavs, output):
    with wave.open(str(wavs / "01a.wav")) as first:
        rate = first.getframerate()
    mix = array("h", [0]) * round(END * rate)
    end = 0
    for line in (HERE / "script.txt").read_text().splitlines():
        if line.startswith("#") or not line.strip():
            continue
        start, cue, _ = map(str.strip, line.split("|", 2))
        begin = round(float(start) * rate)
        with wave.open(str(wavs / f"{cue}.wav")) as voice:
            if (voice.getnchannels(), voice.getsampwidth(), voice.getframerate()) != (1, 2, rate):
                raise ValueError(f"Unexpected audio format for {cue}")
            samples = array("h", voice.readframes(voice.getnframes()))
        if begin < end:
            raise ValueError(f"Narration overlaps at {cue} by {(end - begin) / rate:.3f} seconds")
        end = begin + len(samples)
        if end > len(mix):
            raise ValueError(f"Narration exceeds the cut at {cue}")
        mix[begin:end] = samples

    with wave.open(str(output), "wb") as out:
        out.setparams((1, 2, rate, 0, "NONE", "not compressed"))
        out.writeframes(mix.tobytes())


def segments(take, part):
    marks = json.loads((take / f"part-{part}.json").read_text())
    for (at, start, view), (next_at, stop, _) in zip(marks, marks[1:]):
        if at >= END and at < 302:
            continue
        if at >= 321:
            break
        limit = 321 if at >= 302 else END
        if next_at > limit:
            stop = start + (stop - start) * (limit - at) / (next_at - at)
            next_at = limit
        yield at, next_at, start, stop, view


def clips(take, work, part):
    patchfile = take / "patches.json"
    patches = {float(k): v for k, v in json.loads(patchfile.read_text()).items()} if patchfile.exists() else {}
    for film_start, film_end, start, stop, view in segments(take, part):
        source = f"part-{part}.mkv"
        if film_start in patches:
            source, start, stop = patches[film_start]
        first_frame = round(film_start * FPS)
        count = round(film_end * FPS) - first_frame
        if count <= 0:
            continue
        duration = count / FPS
        source_length = max(2 / FPS, stop - start)
        playback_scale = min(1, duration / source_length)
        x, y, width, height = VIEWS[view]
        factor = min(1920 / width, 1080 / height)
        output_w, output_h = [2 * round(n * factor / 2) for n in (width, height)]
        # The short capture pauses are held in the edit. Pointer and keyboard
        # activity inside each captured beat plays at its recorded speed.
        filters = (
            f"trim=duration={source_length:.6f},setpts=(PTS-STARTPTS)*{playback_scale:.6f},"
            f"fps={FPS},crop={width}:{height}:{x}:{y}:exact=1,"
            f"scale={output_w}:{output_h}:flags=neighbor,setsar=1,"
            "pad=1920:1080:(ow-iw)/2:(oh-ih)/2:color=0x171717,format=yuv420p,"
            f"tpad=stop_mode=clone:stop_duration={duration:.6f}"
        )
        # Frame numbers make the concat order independent of segment render order.
        name = f"clip-{first_frame:05d}.mp4"
        ffmpeg("-ss", f"{max(start - 0.08, 0):.6f}", "-i", take / source,
               "-an", "-filter_threads", "2", "-vf", filters, "-frames:v", count,
               "-c:v", "libx264", "-preset", "veryfast", "-crf", "14",
               "-threads", "3", "-color_range", "tv", work / name)
        print(f"{name}  {film_start:6.2f} to {film_end:6.2f}  {view}", flush=True)


def manifest(work):
    m = work / "clips.ffconcat"
    main, opening = [], []
    for file in sorted(work.glob("clip-*.mp4")):
        frame = int(file.stem.split("-")[1])
        (opening if frame >= 302 * FPS else main).append(file.name)
    m.write_text("ffconcat version 1.0\n" + "".join(f"file {name}\n" for name in opening + main))
    return m


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("take", type=Path)
    parser.add_argument("wavs", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--part", type=int, choices=range(1, 5), help="render one capture part")
    parser.add_argument("--join", action="store_true", help="join pre-rendered parts and narration")
    args = parser.parse_args()
    work = args.take / "edit"
    work.mkdir(exist_ok=True)
    if args.part:
        clips(args.take, work, args.part)
        return
    if not args.join:
        for part in range(1, 5):
            clips(args.take, work, part)
    wav = work / "mix.wav"
    narration(args.wavs, wav)
    ffmpeg("-f", "concat", "-safe", "1", "-i", manifest(work), "-i", wav, "-map", "0:v", "-map", "1:a",
           "-map_metadata", "-1", "-c:v", "copy", "-af",
           "pan=stereo|c0=c0|c1=c0,loudnorm=I=-16.5:LRA=7:TP=-2", "-ar", "48000",
           "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", args.output)


if __name__ == "__main__":
    main()
