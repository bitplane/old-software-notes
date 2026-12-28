#!/usr/bin/env python3
"""Assemble the tutorial from the native window take and the cue narration."""
import argparse
import json
import math
from pathlib import Path
import re
import subprocess
import wave

from PIL import Image, ImageDraw

FILM = Path(__file__).resolve().parent.parent
FPS = 30
LEAD = .30
TRAIL = .55
END_HOLD = 2.0

# Source rectangles in the captured DOS raster and the displayed scale.
MENU = (0, 112, 512, 288, 3.5)
SHOOT = (0, 144, 576, 256, 3.1)
CALL = (0, 192, 480, 208, 3.8)
FILE = (0, 0, 560, 400, 2.6)
CLOSURE = (0, 160, 640, 240, 2.85)
AREA = (0, 176, 640, 224, 2.85)
REPORT = (0, 96, 624, 304, 2.95)
LIST = (0, 168, 528, 232, 3.45)
ANGLE = (384, 0, 256, 216, 4.5)
GATE = (24, 368, 320, 112, 5.5)
PREVIEW = (198, 0, 442, 302, 3.35)

FRAMING = {
    "02-menu": MENU, "03-start": SHOOT,
    "04-east": CALL, "05-north": CALL, "06-stone": CALL,
    "07-west": CALL, "08-south": CALL,
    "09-save": FILE, "10-map": FILE,
    "13-close": CLOSURE, "14-error": CLOSURE, "15-display": REPORT,
    "16-discrepancy": REPORT, "17-reenter": CALL, "18-write": FILE,
    "19-zero": CLOSURE, "20-area": AREA, "21-reopen": FILE,
    "22-list": LIST, "23-coordinates": LIST,
}
CHAPTERS = {
    "01-yard": "The mill-yard fence",
    "03-start": "Enter five boundary calls",
    "10-map": "Find the gap at the gate",
    "17-reenter": "Correct the last distance",
    "20-area": "Check the acreage",
    "21-reopen": "Reopen and verify the plot",
}

ENCODE = [
    "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-threads", "3", "-bf", "0",
    "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709",
    "-color_trc", "bt709", "-an",
]

def ff(*args, **kwargs):
    return subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostdin", "-y", *map(str, args)],
        check=True, **kwargs,
    )

def framing(spec):
    x, y, w, h, scale = spec
    width = round(w * scale / 2) * 2
    height = round(h * scale / 2) * 2
    return (
        f"crop={w}:{h}:{x}:{y},scale={width}:{height}:flags=neighbor,"
        "pad=1920:1080:(ow-iw)/2:(oh-ih)/2:black,setsar=1"
    )

def encode_clip(source, spec, frames, output, *, still=False, start=0):
    options = ["-loop", "1", "-framerate", FPS] if still else ["-ss", start / FPS]
    ff("-loglevel", "error", "-filter_threads", "2", *options, "-i", source,
       "-vf", framing(spec), "-frames:v", frames, *ENCODE, output)

def preview_without_contact(source, clean):
    image = Image.open(source).convert("RGB")
    # Omit the maker's name in the preview's top row, retaining the plot
    # line at y=0 and the left boundary at x=208. The crop omits the
    # contact block below the plotted rectangle.
    pen = ImageDraw.Draw(image)
    pen.rectangle((198, 1, 207, 15), fill="black")
    pen.rectangle((209, 1, 375, 15), fill="black")
    image.save(clean)

def normalize(mix):
    audio = "pan=stereo|c0=c0|c1=c0,loudnorm=I=-16.5:TP=-3.8:LRA=6"
    result = ff("-nostats", "-i", mix, "-af", audio + ":print_format=json",
                "-f", "null", "-", capture_output=True, text=True)
    measured = json.loads(re.findall(r"\{[^{}]+\}", result.stderr)[-1])
    params = {
        "measured_I": "input_i", "measured_LRA": "input_lra",
        "measured_TP": "input_tp", "measured_thresh": "input_thresh",
        "offset": "target_offset",
    }
    return audio + ":" + ":".join(f"{k}={measured[v]}" for k, v in params.items()) + ":linear=true"

def cut(work, output):
    clips = work / "cut"
    clips.mkdir(exist_ok=True)
    shots = work / "shots"
    clean = clips / "preview.png"
    preview_without_contact(shots / "yard-print-preview.png", clean)
    edits = {
        "01-yard": [(clean, PREVIEW, None)],
        "11-corner": [(shots / "gap-live.png", ANGLE, None)],
        "12-gap": [(shots / "gap-live.png", GATE, None)],
        "17-reenter": [(None, CALL, 10.36), (None, FILE, None)],
        "24-joined": [(shots / "yard-reopened.png", ANGLE, 3.00),
                      (shots / "yard-reopened.png", GATE, None)],
    }

    wavs = FILM / "wavs"
    names = [line.split("\t", 1)[0] for line in (FILM / "script.tsv").read_text().splitlines()]
    mix = clips / "mix.wav"
    timeline = ["cue\tstart\tend"]
    chapters = []
    sequence = []
    elapsed = 0
    with wave.open(str(mix), "wb") as voice:
        for name in names:
            with wave.open(str(wavs / f"{name}.wav")) as part:
                params = part.getparams()
                speech = part.readframes(params.nframes)
            if elapsed == 0:
                voice.setparams(params)
            assert voice.getparams()[:3] == params[:3]
            frames = math.ceil((params.nframes / params.framerate + LEAD + TRAIL) * FPS)
            if name == names[-1]:
                frames += round(END_HOLD * FPS)
            end = elapsed + frames
            if name in CHAPTERS:
                chapters.append((elapsed, CHAPTERS[name]))
            timeline.append(f"{name}\t{elapsed / FPS:.3f}\t{end / FPS:.3f}")

            print(f"Cut {name}", flush=True)
            start = 0
            cuts = edits[name] if name in edits else [(None, FRAMING[name], None)]
            for index, (still, spec, stop) in enumerate(cuts):
                last = round(stop * FPS) if stop is not None else frames
                clip = clips / f"{name}-{index}.mp4"
                encode_clip(still or work / "live" / f"{name}.mkv", spec, last - start,
                            clip, still=still is not None, start=start)
                sequence.append(clip)
                start = last

            count = round(end * params.framerate / FPS) - round(elapsed * params.framerate / FPS)
            lead = round(LEAD * params.framerate)
            tail = count - params.nframes - lead
            unit = params.sampwidth * params.nchannels
            voice.writeframesraw(bytes(lead * unit) + speech + bytes(tail * unit))
            elapsed = end

    (clips / "timeline.tsv").write_text("\n".join(timeline) + "\n")
    join = clips / "concat.txt"
    join.write_text("".join(f"file '{clip.name}'\n" for clip in sequence))
    metadata = clips / "chapters.txt"
    chapter_lines = [";FFMETADATA1"]
    for (start, label), (end, _) in zip(chapters, chapters[1:] + [(elapsed, None)]):
        chapter_lines.extend([
            "[CHAPTER]", "TIMEBASE=1/30", f"START={start}", f"END={end}", f"title={label}",
        ])
    metadata.write_text("\n".join(chapter_lines) + "\n")
    ff("-loglevel", "warning", "-f", "concat", "-safe", "0", "-i", join, "-i", mix,
       "-f", "ffmetadata", "-i", metadata, "-map", "0:v:0", "-map", "1:a:0",
       "-map_chapters", "2", "-map_metadata", "2", "-c:v", "copy",
       "-bsf:v", "setts=pts=N*512:dts=N*512:duration=512",
       "-video_track_timescale", "15360",
       "-af", f"{normalize(mix)},atrim=duration={elapsed / FPS:.9f}",
       "-c:a", "aac", "-b:a", "160k", "-ar", "48000",
       "-movflags", "+faststart", output)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("take", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    cut(args.take.resolve(), args.output.resolve())
