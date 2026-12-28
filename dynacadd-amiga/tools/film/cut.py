#!/usr/bin/env python3
"""Cut the original Amiga captures with the workshop narration."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
import json
from pathlib import Path
import subprocess

FRAMINGS = {
    "full": (127, 102, 1024, 820),
    "work": (250, 335, 898, 570),
    "end": (350, 408, 380, 430),
    "sheet": (346, 346, 790, 500),
}
CHAPTERS = {
    "open-shot": "The cream can",
    "params": "Two views of the same part",
    "edge": "The V-notch outline",
    "project": "Project the board",
    "copy-tool": "Copy the board",
    "skid-boxes": "Add the skids",
    "hidden-settings": "Remove hidden lines",
    "circle": "Check deck clearance",
}
BASE = ["nice", "-n", "10", "ffmpeg", "-hide_banner", "-nostats", "-loglevel", "error", "-y"]


def duration(path):
    return float(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", path,
    ], text=True))


def cut(row, rushes, narration, scratch):
    shot = row["shot"]
    source = rushes / f"{shot}.mkv"
    voice = narration / f"{shot}.wav"
    picture_length = duration(source)
    speech_length = duration(voice)
    lead = 0.45 if shot != "open-shot" else 0.65
    tail = 1.1 if shot != "reveal" else 2.0
    length = max(float(row["seconds"]), speech_length + lead + tail)
    frames = round(length * 30)
    length = frames / 30
    x, y, width, height = FRAMINGS[row["framing"]]
    # Preserve the guest's pixel aspect ratio. Keep illustrations clear of the cut.
    scale = min(1920 / width, 1080 / height)
    target_width, target_height = (2 * round(n * scale / 2) for n in (width, height))
    speed = max(0.69, picture_length / (length - 0.7))
    video = (
        f"crop={width}:{height}:{x-127}:{y-102},"
        f"setpts=(PTS-STARTPTS)/{speed:.8f},fps=30,"
        f"scale={target_width}:{target_height}:flags=neighbor,setsar=1,"
        "pad=1920:1080:(ow-iw)/2:(oh-ih)/2:color=0x141414,"
        f"tpad=stop_mode=clone:stop_duration={length:.6f},trim=end_frame={frames},"
        "format=yuv420p"
    )
    subprocess.run(BASE + [
        "-filter_threads", "1", "-i", str(source), "-i", str(voice), "-vf", video,
        "-af", f"aresample=48000,adelay={round(1000*lead)},apad,atrim=end_sample={frames*1600}",
        "-map", "0:v", "-map", "1:a",
        "-c:v", "libx264", "-threads", "2", "-preset", "veryfast", "-tune", "animation",
        "-crf", "16", "-c:a", "pcm_s16le", "-f", "matroska",
        str(scratch / f"{shot}.mkv"),
    ], check=True)
    print(f"{shot:18s} source {picture_length:5.1f} s  speech {speech_length:5.1f} s  cut {length:5.1f} s", flush=True)
    return frames


def chapters(rows, frame_counts, path):
    title = "A cream-can cradle in DynaCADD 2.04 (Amiga, 1993)"
    current = 0
    sections = []
    for row, count in zip(rows, frame_counts):
        if row["shot"] in CHAPTERS:
            sections.append((current, CHAPTERS[row["shot"]]))
        current += count
    with path.open("w") as metadata:
        metadata.write(f";FFMETADATA1\ntitle={title}\n")
        for (start, name), (end, _) in zip(sections, sections[1:] + [(current, "")]):
            metadata.write(f"[CHAPTER]\nTIMEBASE=1/30\nSTART={start}\nEND={end}\ntitle={name}\n")


def master(rows, counts, scratch, destination):
    clips = scratch / "clips.txt"
    clips.write_text("".join(f"file '{row['shot']}.mkv'\nduration {count/30:.6f}\n"
                             for row, count in zip(rows, counts)))
    meta = scratch / "chapters.txt"
    chapters(rows, counts, meta)
    source = ["-f", "concat", "-safe", "1", "-i", str(clips)]
    norm = "loudnorm=I=-16.5:TP=-1.5:LRA=11"
    scan = subprocess.run(
        BASE[:-2] + ["info"] + source + ["-vn", "-af", f"{norm}:print_format=json", "-f", "null", "-"],
        capture_output=True, text=True, check=True,
    )
    levels, _ = json.JSONDecoder().raw_decode(scan.stderr[scan.stderr.rfind("{"):])
    measured = ":".join(f"measured_{k}={levels[f'input_{k.lower()}']}" for k in ("I", "TP", "LRA", "thresh"))
    subprocess.run(BASE + source + [
        "-i", str(meta), "-map_metadata", "1", "-map_chapters", "1", "-map", "0:v", "-map", "0:a",
        "-c:v", "copy", "-af", f"{norm}:{measured}:offset={levels['target_offset']}:linear=true",
        "-c:a", "aac", "-ar", "48000", "-b:a", "128k", "-movflags", "+faststart", str(destination),
    ], check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("script", type=Path)
    parser.add_argument("rushes", type=Path)
    parser.add_argument("narration", type=Path)
    parser.add_argument("scratch", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--shots", nargs="+", help="Render only these clips, without assembling the film")
    args = parser.parse_args()

    with args.script.open() as script:
        rows = list(csv.DictReader(script, delimiter="\t"))
    if args.shots:
        rows = [row for row in rows if row["shot"] in args.shots]
    args.scratch.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(max_workers=2) as workers:
        count = list(workers.map(lambda row: cut(row, args.rushes, args.narration, args.scratch), rows))
    if not args.shots:
        master(rows, count, args.scratch, args.output)


if __name__ == "__main__":
    main()
