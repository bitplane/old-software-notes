#!/usr/bin/env python3
"""Reorder the live take, frame the editor, and sync the narrator at 30 fps."""
import argparse
from collections import OrderedDict
from dataclasses import dataclass
import json
from pathlib import Path
import re
import subprocess
import wave

from narrate import script

FPS = 30
# mCAD draws a 20-unit grid as roughly 14 by 11.3 capture pixels.
# All framings apply the same correction for that horizontal stretch.
WIDE = "scale=1450:1080:flags=lanczos:out_color_matrix=bt709,pad=1920:1080:235:0:0x242421"
CROPS = {
    "outline": (536, 242, 70, 112),
    "neck": (582, 264, 74, 94),
    "circle": (440, 200, 96, 105),
    "small-outline": (520, 236, 118, 118),
    "notes": (550, 248, 188, 204),
}
CAPTIONS = {
    "grid": ("½ in per grid space", 320, 854),
    "neck": ("7 in to the shoulder", 155, 776),
    "wide-end": ("8 in across the wide end", 1180, 926),
    "neck-width": ("3 in across the neck", 155, 776),
    "first": ("1½ in from the narrow end", 120, 918),
    "diameter": ("½ in diameter", 1090, 610),
    "across": ("2 in across centers", 780, 615),
    "pitch": ("3 in between pairs", 695, 410),
}
FFMPEG = ["ffmpeg", "-y", "-nostdin", "-hide_banner", "-loglevel", "error", "-filter_threads", "2"]
VIDEO = [
    "-c:v", "libx264", "-preset", "veryfast", "-threads", "3", "-crf", "16", "-g", "60",
    "-bf", "0", "-pix_fmt", "yuv420p", "-color_range", "tv", "-colorspace", "bt709",
    "-color_primaries", "bt709", "-color_trc", "bt709", "-an",
]


def ff(*args):
    subprocess.run([*FFMPEG, *map(str, args)], check=True)


def label(words, x, y, size, box=True):
    backdrop = ":box=1:boxcolor=0x282821@0.94:boxborderw=18" if box else ""
    return (f"drawtext=font=DejaVu Sans:text='{words}':x={x}:y={y}:fontsize={size}"
            f":fontcolor=0xfff7e8{backdrop}")


def framing(camera, caption):
    if camera == "wide":
        filters = [WIDE]
    else:
        w, h, x, y = CROPS[camera]
        filters = [f"crop={w}:{h}:{x}:{y},scale=1920:1080:flags=lanczos:out_color_matrix=bt709"]
    filters.append("setsar=1")
    if caption == "intro":
        filters.extend((
            "drawbox=x=1230:y=422:w=420:h=156:color=0x282821@0.96:t=fill",
            "drawbox=x=1230:y=422:w=5:h=156:color=0xc49655:t=fill",
            label("A windmill tail vane", 1258, 456, 35, box=False),
            label("mCAD 1.2.5  ·  Amiga  ·  1987", 1258, 519, 23, box=False),
        ))
    elif caption:
        filters.append(label(*CAPTIONS[caption], 43))
    return ",".join(filters)


def measured_filter(voice):
    loudness = "pan=stereo|c0=c0|c1=c0,loudnorm=I=-16.5:TP=-3.8:LRA=6"
    analysis = subprocess.run(
        ["ffmpeg", "-nostdin", "-hide_banner", "-nostats", "-i", str(voice),
         "-af", loudness + ":print_format=json", "-f", "null", "-"],
        check=True, text=True, capture_output=True,
    )
    measures = json.loads(re.findall(r"\{[^{}]+\}", analysis.stderr)[-1])
    for option, key in (
        ("measured_I", "input_i"), ("measured_LRA", "input_lra"),
        ("measured_TP", "input_tp"), ("measured_thresh", "input_thresh"),
        ("offset", "target_offset"),
    ):
        loudness += f":{option}={measures[key]}"
    return loudness + ":linear=true"


def seconds(frame):
    return f"{frame / FPS:.8f}"


@dataclass(frozen=True)
class Shot:
    source: Path
    start: int
    end: int
    camera: str
    caption: str = ""
    hold: float = 0

    @property
    def frames(self):
        return self.end - self.start + round(self.hold * FPS)


def make_shot(source, start, end, camera="wide", caption="", hold=0):
    return Shot(source, round(start * FPS), round(end * FPS), camera, caption, hold)


def build_shots(work, pickup, scenes, pickups, cue):
    source = (pickup if cue in pickups else work) / "capture.mkv"
    scene = pickups.get(cue) or scenes[cue]
    start, end = scene["start"], scene["end"]

    if cue == "11b":
        # Keep one TextSize visit, then cut between the four live typing passes.
        shots = [make_shot(source, start, start + 4.30)]
        note_holds = [2.14, 1.65, 1.48, 1.36]
        rows = [(a[0], b[0]) for a, b in zip(scene["shots"], scene["shots"][1:])
                if a[1] == "notes"]
        rows.append((scene["shots"][-1][0], end))
        for (row_in, row_out), hold in zip(rows, note_holds, strict=True):
            shots.append(make_shot(source, row_in, min(end, row_out + .1), "notes", hold=hold))
        return shots

    if cue == "12" and pickup:
        # Keep the native save, trimming the wait while the file field is cleared.
        # The reopen was filmed in a fresh editor using the saved file from this take.
        reopen = pickups["12-open"]
        opening = pickup / "capture.mkv"
        first = reopen["start"]
        return [
            make_shot(source, start, start + 7.50),
            make_shot(source, start + 9.40, start + 11.68),
            make_shot(opening, first + .62, first + 2.18),
            make_shot(opening, first + 4.71, first + 5.51),
            make_shot(opening, first + 6.50, reopen["end"]),
        ]

    marks = [(start, *scene["shots"][0][1:]), *scene["shots"][1:], (end, "", "")]
    return [make_shot(source, begin, stop, camera, caption)
            for (begin, camera, caption), (stop, _, _) in zip(marks, marks[1:])]


def cut(work, destination, pickup):
    scenes = {s["cue"]: s for s in json.loads((work / "take.json").read_text())}
    pickups = {s["cue"]: s for s in json.loads((pickup / "take.json").read_text())} if pickup else {}
    clips = work / "clips"
    clips.mkdir(exist_ok=True)
    sequence = []
    timeline = ["cue\tfilm start\tfilm end\tchapter"]
    chapter_bounds = OrderedDict()
    elapsed = 0
    voice_path = work / "voice.wav"
    with wave.open(str(work / "audio" / "01a.wav")) as first:
        params = first.getparams()
    with wave.open(str(voice_path), "wb") as voice:
        voice.setparams(params)
        for chapter, cue, _, _ in script():
            shots = build_shots(work, pickup, scenes, pickups, cue)
            frame_count = sum(shot.frames for shot in shots)
            print(f"Cut {cue}  {seconds(frame_count)}s", flush=True)
            for number, shot in enumerate(shots):
                if shot.frames <= 0:
                    continue
                clip = clips / f"{cue}-{number:02}.mp4"
                filters = framing(shot.camera, shot.caption)
                if shot.hold:
                    # Trim the source before holding the last frame of the typed row.
                    filters = (f"trim=duration={seconds(shot.end - shot.start)},"
                               f"setpts=PTS-STARTPTS,{filters},"
                               f"tpad=stop_mode=clone:stop_duration={shot.hold + .07}")
                ff("-ss", seconds(shot.start), "-i", shot.source, "-vf", filters,
                   "-frames:v", shot.frames, "-r", FPS, *VIDEO, clip)
                sequence.append((clip.name, shot.frames))
            next_frame = elapsed + frame_count
            samples = round(next_frame * params.framerate / FPS) - round(elapsed * params.framerate / FPS)
            align = round(0.24 * params.framerate)
            with wave.open(str(work / "audio" / f"{cue}.wav")) as segment:
                count = segment.getnframes()
                content = segment.readframes(count)
            if samples < count + align:
                raise RuntimeError(f"{cue}: narration exceeds captured picture")
            bytes_per_sample = params.sampwidth * params.nchannels
            voice.writeframesraw(bytes(align * bytes_per_sample) + content
                                 + bytes((samples - count - align) * bytes_per_sample))
            begin_chapter = chapter_bounds.get(chapter, (elapsed, None))[0]
            chapter_bounds[chapter] = begin_chapter, next_frame
            timeline.append(f"{cue}\t{seconds(elapsed)}\t{seconds(next_frame)}"
                            f"\t{chapter}")
            elapsed = next_frame
    (work / "timeline.tsv").write_text("\n".join(timeline) + "\n")
    join = clips / "join.txt"
    join.write_text("".join(f"file '{name}'\nduration {seconds(frames)}\n"
                            for name, frames in sequence))
    chapters = work / "chapters.ffmeta"
    chapters.write_text(";FFMETADATA1\ntitle=A windmill tail vane in mCAD 1.2.5\n" + "".join(
        f"[CHAPTER]\nTIMEBASE=1/{FPS}\nSTART={start}\nEND={end}\ntitle={name}\n"
        for name, (start, end) in chapter_bounds.items()
    ))
    ff("-f", "concat", "-safe", "1", "-i", join, "-i", voice_path,
       "-f", "ffmetadata", "-i", chapters, "-map", "0:v:0", "-map", "1:a:0",
       "-map_metadata", "2", "-map_chapters", "2", "-c:v", "copy", "-af",
       measured_filter(voice_path), "-c:a", "aac", "-b:a", "160k", "-ar", "48000",
       "-movflags", "+faststart", destination)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path)
    parser.add_argument("destination", type=Path)
    parser.add_argument("--pickup", type=Path, help="reopen and finished-sheet capture")
    args = parser.parse_args()
    cut(args.work.resolve(), args.destination.resolve(),
        args.pickup.resolve() if args.pickup else None)


if __name__ == "__main__":
    main()
