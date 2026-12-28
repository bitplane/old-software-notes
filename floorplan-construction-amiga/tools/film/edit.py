#!/usr/bin/env python3
"""Cut the two FLO takes and sync the recorded picture to individual voice cues."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import wave

FPS = 30
WIDTH = 1920
HEIGHT = 1080
# Hold the preceding image through the brief black frames during a FLO redraw.
REMOVE_BLANKS = (
    "blackframe=amount=0:threshold=32,"
    "metadata=mode=select:key=lavfi.blackframe.pblack:value=85:function=less,"
    "fps=30:start_time=0"
)
# Let the pointer clear the shelf dimensions as the narrator reads them.
VOICE_LEAD = {"shelf_clip": 1.8}
FFMPEG = ["ffmpeg", "-y", "-nostdin", "-hide_banner", "-loglevel", "error"]


def ff(*args, **kwargs):
    return subprocess.run([*FFMPEG, *map(str, args)], check=True, **kwargs)


def fit(crop):
    x, y, w, h = crop
    ratio = min(WIDTH / w, HEIGHT / h)
    width, height = (round(length * ratio / 4) * 4 for length in (w, h))
    return (f"crop={w}:{h}:{x}:{y}:exact=1,"
            f"scale={width}:{height}:flags=lanczos:out_color_matrix=bt709,"
            f"pad={WIDTH}:{HEIGHT}:(ow-iw)/2:(oh-ih)/2:color=0x202020,"
            "setsar=1,format=yuv420p")


def cut_video(capture, clips):
    sequence = []
    cues = []
    elapsed = 0
    for name in ("intro", "walls", "checkout", "reading"):
        take = json.loads((capture / f"{name}.json").read_text())
        views = take["views"]
        first = round(views[0][0] * FPS)
        end = round(take["end"] * FPS)
        cues.extend((cue, elapsed + round(t * FPS) - first) for cue, t in take["cues"])
        for index, (time, crop) in enumerate(views):
            start = round(time * FPS)
            after = round(views[index + 1][0] * FPS) if index + 1 < len(views) else end
            frames = after - start
            path = clips / f"{name}-{index:02}.mp4"
            print(f"{path.name}: {frames / FPS:.2f}s", flush=True)
            ff("-ss", f"{start / FPS:.6f}", "-i", capture / f"{name}.mkv",
               "-frames:v", frames, "-an", "-vf", f"{REMOVE_BLANKS},{fit(crop)}",
               "-filter_threads", 2,
               "-r", FPS, "-c:v", "libx264", "-threads", 3, "-preset", "veryfast",
               "-crf", 16, "-g", 60, "-bf", 0, "-map_metadata", "-1",
               "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
               path)
            sequence.append(path)
        elapsed += end - first
    join = clips / "sequence.txt"
    join.write_text("".join(f"file '{path.name}'\n" for path in sequence))
    return join, cues, elapsed


def pace_voice(cues, total, source, destination):
    with wave.open(str(source / f"{cues[0][0]}.wav")) as first:
        channels, sample_bytes, rate = first.getparams()[:3]
    with wave.open(str(destination), "wb") as mix:
        mix.setnchannels(channels)
        mix.setsampwidth(sample_bytes)
        mix.setframerate(rate)
        cursor = 0
        for cue, frame in cues:
            start = round((frame / FPS + VOICE_LEAD.get(cue, .24)) * rate)
            if start < cursor:
                raise RuntimeError(f"Narration overlaps the start of {cue}")
            with wave.open(str(source / f"{cue}.wav")) as part:
                if part.getparams()[:3] != (channels, sample_bytes, rate):
                    raise RuntimeError(f"Unexpected audio format for {cue}")
                count = part.getnframes()
                mix.writeframesraw(bytes((start - cursor) * channels * sample_bytes))
                mix.writeframesraw(part.readframes(count))
            cursor = start + count
        silence = round(total * rate / FPS) - cursor
        if silence < 0:
            raise RuntimeError("Narration extends beyond the last frame")
        mix.writeframesraw(bytes(silence * channels * sample_bytes))


def level(mix):
    chain = "pan=stereo|c0=c0|c1=c0,loudnorm=I=-16.5:TP=-3.8:LRA=6"
    measure = subprocess.run(
        ["ffmpeg", "-nostdin", "-hide_banner", "-nostats", "-i", str(mix),
         "-af", chain + ":print_format=json", "-f", "null", "-"],
        text=True, capture_output=True, check=True)
    values = json.loads(re.findall(r"\{[^{}]+\}", measure.stderr)[-1])
    parameters = (("I", "input_i"), ("LRA", "input_lra"), ("TP", "input_tp"),
                  ("thresh", "input_thresh"))
    measured = ":".join(f"measured_{key}={values[field]}" for key, field in parameters)
    return f"{chain}:{measured}:offset={values['target_offset']}:linear=true"


def clock(frame):
    seconds = frame / FPS
    minutes, seconds = divmod(seconds, 60)
    return f"{int(minutes):02d}:{seconds:06.3f}"


def assemble(join, cues, elapsed, voice, work, movie):
    mix = work / "narration.wav"
    pace_voice(cues, elapsed, voice, mix)
    ff("-f", "concat", "-safe", 1, "-i", join, "-i", mix,
       "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy",
       "-af", level(mix), "-c:a", "aac", "-ar", 48000, "-b:a", "160k",
       "-map_metadata", "-1", "-movflags", "+faststart", movie)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("capture", type=Path, help="scene recordings and cue marks")
    parser.add_argument("voice", type=Path, help="narration WAV directory")
    parser.add_argument("work", type=Path, help="directory for edit intermediates")
    parser.add_argument("movie", type=Path)
    args = parser.parse_args()
    args.work.mkdir(parents=True, exist_ok=True)
    join, cues, elapsed = cut_video(args.capture, args.work)
    timeline = ["Cue\tStart\tEnd"]
    ends = [frame for _, frame in cues[1:]] + [elapsed]
    for (cue, start), end in zip(cues, ends, strict=True):
        timeline.append(f"{cue}\t{clock(start)}\t{clock(end)}")
    args.movie.with_name("timeline.tsv").write_text("\n".join(timeline) + "\n")
    assemble(join, cues, elapsed, args.voice, args.work, args.movie)


if __name__ == "__main__":
    main()
