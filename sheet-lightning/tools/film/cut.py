#!/usr/bin/env python3
"""Cut the captured DOS action, print page and narrator into the delivery film."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
import json
from pathlib import Path
import subprocess
import wave

from PIL import Image

from record import HERE, cues


WIDTH, HEIGHT, FPS = 1920, 1080, 30
MATTE = "0x111316"
CROPS = {
    "full": (0, 0, 640, 480, 1440, 1080),
    "dialog": (0, 0, 640, 360, 1920, 1080),
    "menus": (0, 0, 580, 340, 1740, 1020),
    "joint": (136, 25, 460, 350, 1380, 1050),
    "can": (156, 69, 370, 298, 1332, 1072),
    "side": (10, 36, 620, 350, 1860, 1050),
    "edit": (17, 43, 602, 281, 1806, 843),
    "body-flat": (102, 38, 266, 215, 1330, 1075),
    "spout-flat": (102, 38, 266, 215, 1330, 1075),
    "output": (52, 0, 471, 354, 1413, 1062),
}
PAPER = {
    "page": (0, 0, 210, 297),
    "paper-body": (5, 25, 205, 145),
    "paper-spout": (5, 144, 186, 289),
}


def ffmpeg(*args, **kwargs):
    return subprocess.run(["ffmpeg", "-hide_banner", "-nostdin", "-nostats", "-y",
                           *map(str, args)], check=True, **kwargs)


def make_page_frames(pdf, directory):
    subprocess.run(["pdftoppm", "-r", "200", "-png", "-singlefile", pdf, directory / "page-raster"],
                   check=True)
    with Image.open(directory / "page-raster.png") as page:
        for name, (x0, y0, x1, y1) in PAPER.items():
            region = page.crop((round(x0*page.width/210), round(y0*page.height/297),
                                round(x1*page.width/210), round(y1*page.height/297)))
            region.thumbnail((WIDTH-100, HEIGHT-70), Image.Resampling.LANCZOS)
            canvas = Image.new("RGB", (WIDTH, HEIGHT), "#111316")
            canvas.paste(region, ((WIDTH-region.width)//2, (HEIGHT-region.height)//2))
            canvas.save(directory / f"{name}.png")


def edit_ranges():
    edits = {}
    for line in (HERE / "edits.tsv").read_text().splitlines():
        if line and not line.startswith("#"):
            cue, ranges = line.split("\t")
            edits[cue] = [tuple(map(float, span.split(":"))) for span in ranges.split()]
    return edits


def cue_holds():
    holds = {}
    for line in (HERE / "holds.tsv").read_text().splitlines():
        if line and not line.startswith("#"):
            cue, at, duration = line.split("\t")
            holds.setdefault(cue, []).append((float(at), float(duration)))
    return holds


def picture(cue, view, directory, times, frames, edits, holds):
    output = directory / f"{cue}.mp4"
    if view in PAPER:
        source = ["-loop", "1", "-framerate", FPS, "-i", directory / f"{view}.png"]
        filters = "format=yuv420p"
    else:
        x, y, width, height, scaled_w, scaled_h = CROPS[view]
        if cue == "open-a":
            start, finish = times["cut"]["end"]-2.5, times["cut"]["end"]-.08
        elif cue == "open-b":
            start, finish = times["new-profile"]["end"]-2, times["new-profile"]["end"]-.08
        else:
            start, finish = times[cue]["start"], times[cue]["end"]
        media_cue = {"open-a": "cut", "open-b": "new-profile"}.get(cue, cue)
        source = ["-ss", f"{start:.3f}", "-i", times[media_cue]["media"]]
        output_seconds = frames / FPS
        source_seconds = finish-start
        ranges = edits.get(cue, [(0, source_seconds)])
        keep = "+".join(f"between(t,{first:.3f},{min(last, source_seconds):.3f})"
                        for first, last in ranges if first < source_seconds)
        kept_seconds = sum(min(last, source_seconds)-first for first, last in ranges
                           if first < source_seconds)
        pauses = []
        for at, duration in holds.get(cue, []):
            if any(first <= at <= last for first, last in ranges):
                index = round(FPS * sum(max(0, min(last, at)-first) for first, last in ranges))
                pauses.append((index+1, duration))
        speed = min(1.0, (output_seconds-sum(duration for _, duration in pauses))/kept_seconds)
        delay = "".join(f"+gte(N,{index})*{duration:.3f}" for index, duration in pauses)
        filters = (f"fps={FPS},trim=duration={source_seconds:.3f},select='{keep}',"
                   f"setpts='{speed:.6f}*N/({FPS}*TB)+({delay or 0})/TB',"
                   f"crop={width}:{height}:{x}:{y},scale={scaled_w}:{scaled_h}:flags=neighbor,"
                   f"pad={WIDTH}:{HEIGHT}:(ow-iw)/2:(oh-ih)/2:color={MATTE},"
                   f"fps={FPS},tpad=stop_mode=clone:stop_duration={output_seconds:.3f},format=yuv420p")
    ffmpeg("-loglevel", "error", *source, "-filter_threads", 2, "-vf", filters,
           "-frames:v", frames, "-an", "-c:v", "libx264", "-preset", "veryfast",
           "-crf", 15, "-threads", 3, "-video_track_timescale", 30000, output)
    return output


def mix_voice(take, rows, destination):
    with wave.open(str(take / "voice/open-a.wav")) as first:
        channels, width, rate = first.getnchannels(), first.getsampwidth(), first.getframerate()
    with wave.open(str(destination), "wb") as wav:
        wav.setparams((channels, width, rate, 0, "NONE", "not compressed"))
        frame = 0
        for cue, _, frames in rows:
            with wave.open(str(take / "voice" / f"{cue}.wav")) as line:
                assert (line.getnchannels(), line.getsampwidth(), line.getframerate()) == (
                    channels, width, rate)
                silence = round(.32*rate)
                length = line.getnframes()
                next_frame = frame+frames
                room = round(next_frame*rate/FPS)-round(frame*rate/FPS)-silence-length
                if room < 0:
                    raise ValueError(f"Voice doesn't fit {cue}")
                wav.writeframes(bytes(silence*width*channels))
                wav.writeframes(line.readframes(length))
                wav.writeframes(bytes(room*width*channels))
                frame = next_frame


def normalisation(wav):
    stereo = "pan=stereo|c0=c0|c1=c0,aresample=48000"
    loudnorm = "loudnorm=I=-16.5:LRA=5:TP=-2"
    report = ffmpeg("-i", wav, "-af", f"{stereo},{loudnorm}:print_format=json",
                    "-f", "null", "-", capture_output=True, text=True).stderr
    measured = json.loads(report[report.rfind("{"):report.rfind("}")+1])
    return (f"{stereo},{loudnorm}:linear=true:measured_I={measured['input_i']}:"
            f"measured_LRA={measured['input_lra']}:measured_TP={measured['input_tp']}:"
            f"measured_thresh={measured['input_thresh']}:offset={measured['target_offset']}")


def cut(take, pdf, output, pickups=()):
    directory = take / "edit"
    directory.mkdir(exist_ok=True)
    make_page_frames(pdf, directory)
    times = {}
    for source in (take, *pickups):
        if source is None:
            continue
        media = source / "desk.mkv"
        with (source / "take.tsv").open() as timeline:
            for row in csv.DictReader(timeline, delimiter="\t"):
                times[row["cue"]] = {"media": media, **{
                    key: float(row[key]) for key in ("start", "action_end", "end")}}
    if "body-hole" not in times and "body-flat" in times:
        source = times["body-flat"]
        times["body-hole"] = {**source, "start": source["end"]-3.18}
    rows = []
    edits = edit_ranges()
    holds = cue_holds()
    for cue, view, minimum, _, _ in cues():
        with wave.open(str(take / "voice" / f"{cue}.wav")) as line:
            seconds = max(minimum, line.getnframes()/line.getframerate()+1.15)
        rows.append((cue, view, round(seconds*FPS)))
    with (directory / "final.tsv").open("w") as timeline:
        timeline.write("cue\tstart\tend\n")
        frame = 0
        for cue, _, frames in rows:
            timeline.write(f"{cue}\t{frame/FPS:.3f}\t{(frame+frames)/FPS:.3f}\n")
            frame += frames
    mix = directory / "voice.wav"
    mix_voice(take, rows, mix)
    with ThreadPoolExecutor(max_workers=3) as pool:
        clips = list(pool.map(lambda row: picture(row[0], row[1], directory, times, row[2], edits, holds),
                              rows))
    playlist = directory / "clips.txt"
    playlist.write_text("".join(f"file '{clip.name}'\n" for clip in clips))
    ffmpeg("-loglevel", "error", "-f", "concat", "-safe", 0, "-i", playlist, "-i", mix,
           "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy",
           "-af", normalisation(mix), "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
           "-movflags", "+faststart", output)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("take", type=Path)
    parser.add_argument("pdf", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--pickup", type=Path, action="append", default=[])
    args = parser.parse_args()
    cut(args.take.resolve(), args.pdf.resolve(), args.output.resolve(),
        pickups=[folder.resolve() for folder in args.pickup])
