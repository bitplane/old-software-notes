#!/usr/bin/env python3
"""Frame the live takes and lay the narration over the recorded actions."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from pathlib import Path
import re
import subprocess
import wave

FPS = 30
WIDE = (50, 16, 858, 540)
FULL = (50, 16, 858, 694)
FRONT = (84, 268, 386, 238)
LEFT = (72, 273, 386, 238)
ITEM = (52, 232, 852, 394)
QUANTITIES = (52, 296, 398, 181)
SUMMARY = (228, 220, 500, 272)


@dataclass
class Shot:
    take: str
    start: float
    stop: float
    crop: tuple
    measure: bool = False
    seconds: float | None = None


def clock_origin(path):
    with path.open() as log:
        for line in log:
            match = re.search(r"Duration: N/A, start: ([0-9.]+)", line)
            if match:
                return float(match.group(1))
    raise ValueError(f"No x11grab time origin in {path}")


def cue_times(path, origin):
    with path.open() as log:
        return {cue: float(seconds) - origin for cue, seconds in
                (line.split() for line in log if re.fullmatch(r"[\w-]+ \d+\.\d+\n", line))}


def frame(seconds):
    return round(seconds * FPS)


def crop_filter(crop):
    x, y, width, height = crop
    factor = min(1920 / width, 1080 / height)
    out_width = round(width * factor / 2) * 2
    out_height = round(height * factor / 2) * 2
    return (f"crop={width}:{height}:{x}:{y}:exact=1,"
            f"scale={out_width}:{out_height}:flags=neighbor,"
            f"pad=1920:1080:(ow-iw)/2:(oh-ih)/2:color=0x171820,setsar=1")


def build_shots(cue, take, times, closing_take, closing):
    start, end = (times[cue], times[f"{cue}-end"])
    wide = WIDE
    if cue == "01a":
        completed = closing["08-end"] - 8.1
        return [Shot(closing_take, completed, completed + 7, wide),
                Shot(take, start + 7, end, wide)]
    if cue == "02c":
        return [Shot(take, start, start + 3.0, wide),
                Shot(take, start + 3.0, start + 8.9, wide, True),
                Shot(take, start + 8.9, end, wide)]
    if cue == "06b":
        front, front_out, left = (times[k] for k in ("front-in", "front-out", "left-in"))
        return [Shot(take, start, front, wide, seconds=9.0),
                Shot(take, front, front_out, FRONT, seconds=2.5),
                Shot(take, front_out, left, wide, seconds=3.35),
                Shot(take, left, min(left + .4, end), LEFT, seconds=3.6)]
    if cue == "07a":
        item = times["item-in"]
        return [Shot(take, start, item, FULL, seconds=13.4),
                Shot(take, item, max(item + .4, end), ITEM, seconds=1.5)]
    if cue == "07b":
        return [Shot(take, start, start + 8.4, QUANTITIES),
                Shot(take, start + 8.4, end, ITEM)]
    if cue == "07c":
        summary = times["summary-in"]
        return [Shot(take, start, summary, FULL), Shot(take, summary, end, SUMMARY)]
    return [Shot(take, start, end, wide)]


def run(*args, capture=False):
    return subprocess.run(args, check=True, capture_output=capture, text=capture)


def encode_shot(raw, part, shot, frames):
    start = frame(shot.start) / FPS
    vf = crop_filter(shot.crop)
    if shot.seconds is not None:
        original = (frame(shot.stop) - frame(shot.start)) / FPS
        factor = min(1, shot.seconds / original)
        vf = (f"trim=duration={original:.6f},setpts=(PTS-STARTPTS)*{factor:.8f},fps={FPS},"
              f"tpad=stop_mode=clone:stop_duration={shot.seconds:.3f},{vf}")
    filters = ["-vf", vf]
    if shot.measure:
        filters = ["-filter_complex",
                   f"[0:v]split[full][readout];[full]{vf}[cam];"
                   "[readout]crop=416:32:242:47:exact=1,scale=1248:96:flags=neighbor,"
                   "pad=1260:108:6:6:color=0x37384a[inset];"
                   "[cam][inset]overlay=330:950"]
    run("ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-filter_threads", "1",
        "-filter_complex_threads", "1", "-ss", f"{start:.6f}", "-i", raw,
        *filters, "-frames:v", str(frames), "-an", "-c:v", "libx264", "-preset", "fast",
        "-crf", "16", "-pix_fmt", "yuv420p", "-bf", "0", "-threads", "2", "-video_track_timescale",
        "90000", part)
    return part


def assemble_audio(path, entries, voice):
    with wave.open(str(path), "wb") as joined:
        joined.setparams((1, 2, 22050, 0, "NONE", "not compressed"))
        for cue, frames in entries:
            with wave.open(str(voice / f"{cue}.wav")) as clip:
                assert (clip.getnchannels(), clip.getsampwidth(), clip.getframerate()) == (1, 2, 22050)
                data = clip.readframes(clip.getnframes())
            samples = frames * 735  # 22,050 samples/sec at 30 frames/sec
            if len(data) // 2 > samples:
                raise ValueError(f"Shot sequence is shorter than {cue} narration")
            joined.writeframes(data + bytes(samples * 2 - len(data)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("production", type=Path)
    parser.add_argument("voice", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--script", type=Path, default=Path(__file__).resolve().parents[1] / "narration.txt")
    parser.add_argument("--loudness", type=float, default=-16.5)
    args = parser.parse_args()
    pieces = args.production / "edit-parts"
    pieces.mkdir(exist_ok=True)
    clocks = {take: cue_times(args.production / f"{take}-cues.log",
                              clock_origin(args.production / f"{take}-capture.log"))
              for take in ("draw", "verify", "price")
              if (args.production / f"{take}-cues.log").is_file()}
    closing_take = next(take for take in reversed(clocks) if "08-end" in clocks[take])

    entries, files, jobs = [], [], []
    for row in args.script.read_text().splitlines()[1:]:
        _, cue, _, _ = row.split("|")
        take = next(take for take in reversed(clocks) if f"{cue}-end" in clocks[take])
        shots = build_shots(cue, take, clocks[take], closing_take, clocks[closing_take])
        cue_frames = 0
        for i, shot in enumerate(shots):
            frames = frame(shot.seconds) if shot.seconds else frame(shot.stop) - frame(shot.start)
            if frames <= 0:
                continue
            file = pieces / f"{cue}-{i}.mp4"
            files.append(file)
            jobs.append((args.production / f"{shot.take}.mkv", file, shot, frames))
            cue_frames += frames
        entries.append((cue, cue_frames))

    with ThreadPoolExecutor(2) as pool:
        for part in pool.map(lambda job: encode_shot(*job), jobs):
            print(f"Cut {part.name}", flush=True)

    listing = pieces / "concat.txt"
    listing.write_text("".join(
        f"file '{file.name}'\nduration {frames / FPS:.9f}\n"
        for file, (_, _, _, frames) in zip(files, jobs)
    ))
    narration = pieces / "narration.wav"
    assemble_audio(narration, entries, args.voice)
    analysis = run("ffmpeg", "-hide_banner", "-i", narration, "-af", "ebur128=peak=true",
                   "-f", "null", "-", capture=True).stderr
    loudness = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", analysis)[-1])
    peak = float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", analysis)[-1])
    gain = args.loudness - loudness
    print(f"Narration {loudness} LUFS, {peak} dBTP. Applying {gain:+.1f} dB and peak limiting.", flush=True)
    mux(listing, narration, args.output, gain)


def mux(listing, narration, output, gain):
    # Each cut encodes frames in presentation order. Number them on one
    # 30 Hz clock across the cuts to keep the video aligned with the audio.
    run("ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0",
        "-i", listing, "-i", narration, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
        "-bsf:v", "setts=pts=N*3000:dts=N*3000:duration=3000",
        "-af", f"aresample=48000,volume={gain}dB,alimiter=limit=0.79:level=false:latency=true",
        "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", "-metadata",
        "title=A farm stand in Home Builders CAD 2.0 (Amiga, 1990)", output)


if __name__ == "__main__":
    main()
