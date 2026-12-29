#!/usr/bin/env python3
"""Cut the recorded VersaCAD window to the spoken cues and master the MP4."""
import argparse
import csv
import json
from pathlib import Path
import re
import subprocess
import wave


SCRIPTS = Path(__file__).resolve().parent
FPS = 30
# Crop the source pixels before scaling. The default keeps the entire DOS window.
CROPS = {
    "01-preview": "crop=630:496:170:12,scale=1372:1080:flags=neighbor,pad=1920:1080:274:0",
    "19-width-detail": "crop=384:216:168:300,scale=1920:1080:flags=neighbor",
    "22-height-detail": "crop=432:243:165:111,scale=1920:1080:flags=neighbor",
    "25-pattern": "crop=400:225:400:198,scale=1920:1080:flags=neighbor",
}
FULL_VIEW = "scale=1440:1080:flags=neighbor,pad=1920:1080:240:0"
BASE = ["ffmpeg", "-y", "-nostdin", "-hide_banner", "-loglevel", "error", "-filter_threads", "2"]
VIDEO = [
    "-an", "-c:v", "libx264", "-crf", "15", "-preset", "veryfast", "-threads", "3",
    "-g", "60", "-bf", "0", "-pix_fmt", "yuv420p", "-colorspace", "bt709",
    "-color_primaries", "bt709", "-color_trc", "bt709",
]


def ff(*args):
    subprocess.run([*BASE, *map(str, args)], check=True)


def read_cues(work):
    offsets = {}
    for track in ("launcher", "drafting", "seed", "dimensions", "lettering", "save", "reopen"):
        path = work / f"{track}.tsv"
        if not path.is_file():
            continue
        for line in path.read_text().splitlines():
            cue, track, start = line.split("\t")
            offsets[cue] = (track, float(start))
    with (SCRIPTS / "script.tsv").open() as script:
        return [
            (r["cue"], int(r["seconds"]), offsets.get(r["cue"]))
            for r in csv.DictReader(script, delimiter="\t")
        ]


def picture(work, cue, seconds, source, destination):
    if cue == "01-preview":
        input_args = ["-loop", "1", "-framerate", FPS, "-i", work / "shots/reopened.png"]
    else:
        track, offset = source
        input_args = ["-ss", f"{offset:.4f}", "-i", work / f"{track}.mkv"]
    view = CROPS.get(cue, FULL_VIEW)
    ff(*input_args, "-vf",
       f"fps={FPS},{view},setsar=1,scale=out_color_matrix=bt709,format=yuv420p,tpad=stop_mode=clone:stop_duration=0.25",
       "-frames:v", seconds * FPS, *VIDEO, destination)


def voice_track(work, cues):
    output = work / "mix.wav"
    with wave.open(str(work / "voice/01-preview.wav")) as first:
        params = first.getparams()
    with wave.open(str(output), "wb") as mix:
        mix.setparams(params)
        sample_bytes = params.nchannels * params.sampwidth
        for cue, seconds, _ in cues:
            with wave.open(str(work / "voice" / f"{cue}.wav")) as voice:
                if voice.getparams()[:3] != params[:3]:
                    raise ValueError(f"Unexpected audio format for {cue}")
                frames = voice.getnframes()
                data = voice.readframes(frames)
            lead = round(params.framerate * .32)
            tail = params.framerate * seconds - frames - lead
            if tail < 0:
                raise ValueError(f"Narration overruns {cue}")
            mix.writeframesraw(bytes(sample_bytes * lead) + data + bytes(sample_bytes * tail))
    return output


def level_filter(mix):
    filters = "pan=stereo|c0=c0|c1=c0,loudnorm=I=-16.5:TP=-3.8:LRA=6"
    run = subprocess.run(
        ["ffmpeg", "-nostdin", "-hide_banner", "-nostats", "-i", str(mix),
         "-af", f"{filters}:print_format=json", "-f", "null", "-"],
        capture_output=True, check=True, text=True,
    )
    m = json.loads(re.findall(r"\{[^{}]+\}", run.stderr)[-1])
    return (
        f"{filters}:measured_I={m['input_i']}:measured_LRA={m['input_lra']}"
        f":measured_TP={m['input_tp']}:measured_thresh={m['input_thresh']}"
        f":offset={m['target_offset']}:linear=true"
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    work, output = args.work.resolve(), args.output.resolve()
    clips = work / "clips"
    clips.mkdir(exist_ok=True)
    cues = read_cues(work)
    mix = voice_track(work, cues)
    elapsed = 0
    with (clips / "join.txt").open("w") as sequence, (output.parent / "timeline.tsv").open("w") as timeline:
        print("cue\tstart\tend\tcapture\tcapture_start", file=timeline)
        for cue, seconds, source in cues:
            print(cue, elapsed, elapsed + seconds, *(source or ("reopened.png", "")), sep="\t", file=timeline)
            clip = clips / f"{cue}.mp4"
            print(f"Cutting {cue}", flush=True)
            picture(work, cue, seconds, source, clip)
            print(f"file '{clip.name}'", file=sequence)
            elapsed += seconds
    ff("-f", "concat", "-safe", "1", "-i", clips / "join.txt", "-i", mix,
       "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-af", level_filter(mix),
       "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-map_metadata", "-1",
       "-movflags", "+faststart", output)


if __name__ == "__main__":
    main()
