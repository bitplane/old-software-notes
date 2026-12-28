#!/usr/bin/env python3
"""Assemble the recorded screen, readable detail crops, and timed narration."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
import math
from pathlib import Path
import subprocess
import wave

FRAMINGS = {
    "wide": "scale=1440:1080:flags=neighbor,pad=1920:1080:240:0:color=0x11171d",
    "setup": "crop=576:324:0:0,scale=1920:1080:flags=neighbor",
    "entry": "crop=640:360:0:0,scale=1920:1080:flags=neighbor",
    "corner": "crop=576:324:36:401,scale=1920:1080:flags=neighbor",
    "layer": "crop=640:360:0:0,scale=1920:1080:flags=neighbor",
    "lettering": "crop=640:360:0:0,scale=1920:1080:flags=neighbor",
    "footer": "crop=864:486:22:233,scale=1920:1080:flags=neighbor",
}
CHAPTERS = {
    "opening": "The drain board",
    "setup": "Set up the sheet and size the box",
    "explode": "Explode the box and fillet the corners",
    "circle": "Make the first drain hole",
    "pick-array": "Array five columns by three rows",
    "layer": "Draw the centerlines on a layer",
    "title-layer": "Letter the sheet and hide the guides",
    "save": "Save and reopen the SSD",
}
FPS = 30


def ffmpeg(*args, **kwargs):
    subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", *args],
                   check=True, **kwargs)


def mix(work, ordered):
    with wave.open(str(work / "voice/opening.wav"), "rb") as first:
        hz = first.getframerate()
        width = first.getsampwidth()
    frames = bytearray(round(ordered[-1]["out"] * hz / FPS) * width)
    for cue in ordered:
        with wave.open(str(work / "voice" / f"{cue['name']}.wav"), "rb") as clip:
            assert (clip.getframerate(), clip.getsampwidth(), clip.getnchannels()) == (hz, width, 1)
            length = clip.getnframes()
            sampleno = round((cue["in"] / FPS + cue["lead"]) * hz)
            assert sampleno + length <= round(cue["out"] * hz / FPS), cue["name"]
            frames[sampleno * width:(sampleno + length) * width] = clip.readframes(length)
    raw = work / "narration.wav"
    with wave.open(str(raw), "wb") as target:
        target.setparams((1, width, hz, 0, "NONE", "not compressed"))
        target.writeframes(frames)
    return raw


def render(work, segment):
    index, first, end, framing, hold, source = segment
    clip = work / "edit" / f"{index:02d}.mp4"
    filters = f"fps={FPS},{FRAMINGS[framing]},setsar=1,format=yuv420p"
    if hold:
        filters += f",trim=end_frame={end - first},tpad=stop_mode=clone:stop={hold}"
    ffmpeg("-ss", f"{first / FPS:.9f}", "-i", str(work / source),
           "-an", "-filter_threads", "2", "-vf", filters, "-frames:v", str(end - first + hold),
           "-c:v", "libx264", "-threads", "3", "-preset", "veryfast", "-crf", "15",
           "-video_track_timescale", "30000", "-movie_timescale", "30000", str(clip))
    return clip


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path)
    parser.add_argument("movie", type=Path)
    args = parser.parse_args()
    work = args.work.resolve()
    edits = work / "edit"
    edits.mkdir(exist_ok=True)
    timeline = json.loads((work / "record.json").read_text())
    body_source = "capture-drawing.mkv" if (work / "capture-drawing.mkv").exists() else "capture.mkv"
    for cue in timeline:
        cue["source"] = body_source
    gap_files = {body_source: "gaps.json"}
    pickup = work / "record-tail.json"
    if pickup.exists():
        tail = json.loads(pickup.read_text())
        names = {cue["name"] for cue in tail}
        timeline = [cue for cue in timeline if cue["name"] not in names]
        for cue in tail:
            cue["source"] = "capture-tail.mkv"
        timeline.extend(tail)
        gap_files["capture-tail.mkv"] = "gaps-tail.json"
    expected = [line.split("\t")[0]
                for line in Path(__file__).with_name("script.tsv").read_text().splitlines()]
    if [cue["name"] for cue in timeline] != expected:
        raise RuntimeError("The recorded drawing and the opening must both be complete.")
    for cue in timeline:
        cue["first"] = round(cue["start"] * FPS)
        cue["last"] = round(cue["end"] * FPS)
    for current, future in zip(timeline, timeline[1:]):
        if current["source"] == future["source"]:
            current["last"] = future["first"]
    # The final hold doubles as a separately performed opening shot.
    ordered = [timeline[-1], *timeline[:-1]]

    chapters = []
    segments = []
    position = 0
    for cue in ordered:
        cue["in"] = position
        position += cue["last"] - cue["first"]
        cue["out"] = position
        first, last, framing, source = (cue[key] for key in ("first", "last", "framing", "source"))
        if segments and segments[-1][2:] == (first, framing, source):
            segments[-1] = (segments[-1][0], segments[-1][1], last, framing, source)
        else:
            segments.append((len(segments), first, last, framing, source))
        if cue["name"] in CHAPTERS:
            chapters.append((cue["in"], CHAPTERS[cue["name"]]))

    # Hold the last clear screen for the time taken to dismiss Wine's debugger.
    gaps = {
        source: [(math.floor(a * FPS) - 3, math.ceil(b * FPS) + 2)
                 for a, b in json.loads((work / name).read_text())]
        for source, name in gap_files.items()
    }
    edit_segments = []
    for _, begin, end, framing, source in segments:
        for left, right in gaps[source]:
            if right <= begin or left >= end:
                continue
            if not begin < left < right < end:
                raise RuntimeError(f"Recovery spans a framing boundary at {left / FPS:.2f}s.")
            edit_segments.append((len(edit_segments), begin, left, framing, right - left, source))
            begin = right
        edit_segments.append((len(edit_segments), begin, end, framing, 0, source))
    with ThreadPoolExecutor(max_workers=2) as workers:
        clips = list(workers.map(lambda segment: render(work, segment), edit_segments))
    manifest = edits / "concat.txt"
    manifest.write_text("".join(f"file '{clip.name}'\n" for clip in clips))
    chapter_file = edits / "chapters.txt"
    boundaries = [frame for frame, _ in chapters] + [position]
    chapter_file.write_text(";FFMETADATA1\n" + "".join(
        f"[CHAPTER]\nTIMEBASE=1/{FPS}\nSTART={first}\nEND={end}\ntitle={title}\n"
        for (first, title), end in zip(chapters, boundaries[1:])))
    narration = mix(work, ordered)
    measured = subprocess.run([
        "ffmpeg", "-hide_banner", "-i", str(narration),
        "-af", "loudnorm=I=-16.5:TP=-2.5:LRA=7:print_format=json", "-f", "null", "-",
    ], text=True, capture_output=True, check=True).stderr
    stats, _ = json.JSONDecoder().raw_decode(measured[measured.rfind("{"):])
    normalization = (
        "loudnorm=I=-16.5:TP=-2.5:LRA=7:linear=true"
        f":measured_I={stats['input_i']}:measured_TP={stats['input_tp']}"
        f":measured_LRA={stats['input_lra']}:measured_thresh={stats['input_thresh']}"
        f":offset={stats['target_offset']}"
    )
    ffmpeg("-f", "concat", "-safe", "0", "-i", str(manifest),
           "-i", str(narration), "-i", str(chapter_file), "-map", "0:v", "-map", "1:a",
           "-map_chapters", "2", "-c:v", "copy", "-af", normalization,
           "-ar", "48000", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart",
           "-video_track_timescale", "30000", "-movie_timescale", "30000", str(args.movie))
    (work / "cut.json").write_text(json.dumps(ordered, indent=2) + "\n")


if __name__ == "__main__":
    main()
