#!/usr/bin/env python3
"""Cut the timed capture and mix the shared workshop narration."""
import argparse
from array import array
import json
from pathlib import Path
import re
import subprocess
import wave

FPS = 30
RATE = 22050
INTRO = 13 * FPS
OUTRO = 12 * FPS

CROPS = {
    "full": (1120, 840, 0, 0),
    "hero": (680, 686, 236, 106),
    "units": (658, 370, 0, 0),
    "file": (424, 174, 0, 0),
    "options": (374, 416, 374, 210),
    "palette": (546, 378, 326, 236),
    "nail": (352, 198, 230, 547),
    "pattern": (522, 424, 270, 218),
    "measure": (404, 226, 358, 308),
    "width": (640, 360, 222, 460),
    "height": (422, 238, 510, 323),
}


def command(*args, capture_output=False):
    return subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-loglevel",
                           "info" if capture_output else "error", "-y",
                           *map(str, args)], check=True, text=True,
                          capture_output=capture_output)


def fit(width, height):
    factor = min(1920 / width, 1080 / height)
    return 2 * round(width * factor / 2), 2 * round(height * factor / 2)


def framing(name):
    inset = {"status": (190, 18, 765, 822), "snap": (164, 18, 952, 822)}
    width, height, x, y = CROPS.get(name, CROPS["full"])
    scaled_width, scaled_height = fit(width, height)
    base = (f"crop={width}:{height}:{x}:{y},"
            f"scale={scaled_width}:{scaled_height}:flags=lanczos,"
            "pad=1920:1080:(ow-iw)/2:(oh-ih)/2:color=0x20262a,setsar=1")
    if name in inset:
        iw, ih, ix, iy = inset[name]
        # Enlarge the native readout beside the work. The numbers remain live.
        dest_x, dest_y = (901, 970) if name == "status" else (1002, 965)
        graph = (f"[0:v]split[screen][bar];[screen]{base}[view];"
                 f"[bar]crop={iw}:{ih}:{ix}:{iy},scale=iw*4:ih*4:flags=neighbor,"
                 "pad=iw+10:ih+10:5:5:color=0x393d40[readout];"
                 f"[view][readout]overlay={dest_x}:{dest_y}:format=auto")
    else:
        graph = f"[0:v]{base}"
    return graph + ",format=yuv420p"


def timeline(raw):
    capture_start = float((raw / "capture-start.txt").read_text())
    events = json.loads((raw / "events.json").read_text())
    frames = [(round((event["time"] - capture_start) * FPS),
               event["kind"], event["name"]) for event in events]
    first = frames[0][0]
    cursor = first
    total = INTRO
    shot = "full"
    picker_count = 0
    segments = []
    voices = [("01.1", 24)]

    for frame, kind, name in frames:
        if kind in {"shot", "skip", "end"}:
            if frame > cursor:
                segments.append((shot, cursor, frame - cursor))
                total += frame - cursor
            cursor = frame
            if kind == "shot":
                shot = name
        elif kind == "resume":
            cursor = frame
            picker_count += 1
            shot = "file" if picker_count == 1 else "full"
        elif kind == "voice":
            if name == "10.1":
                shot = "width entry"
            elif name == "10.2":
                segments.append((shot, cursor, frame - cursor))
                total += frame - cursor
                cursor = frame
                shot = "measure"
            voices.append((name, total + frame - cursor + 6))
    voices.append(("12.3", total + 18))
    return segments, voices, total + OUTRO


def make_voice(voices, audio_dir, frames, path):
    mix = array("h", [0]) * round((frames / FPS) * RATE)
    previous_end = 0
    for cue, frame in voices:
        with wave.open(str(audio_dir / f"{cue}.wav")) as source:
            if (source.getnchannels(), source.getsampwidth(), source.getframerate()) != (1, 2, RATE):
                raise ValueError(f"Unexpected PCM format for cue {cue}")
            samples = array("h", source.readframes(source.getnframes()))
        offset = round(frame * RATE / FPS)
        if offset < previous_end:
            raise ValueError(f"Narration overlaps at cue {cue}")
        if offset + len(samples) > len(mix):
            raise ValueError(f"Narration overruns the film at cue {cue}")
        previous_end = offset + len(samples)
        mix[offset:previous_end] = samples
    with wave.open(str(path), "wb") as out:
        out.setparams((1, 2, RATE, 0, "NONE", "not compressed"))
        out.writeframes(mix.tobytes())


def render(raw, audio, output):
    segments, voices, total = timeline(raw)
    build = raw / "edit"
    build.mkdir(exist_ok=True)
    clean = raw / "piesafe-reopened.png"
    clips = [("hero", 0, INTRO, clean)]
    for shot, start, frames in segments:
        if shot == "width entry":
            # Hold the native number before the text pointer passes over it.
            still = build / "width-entry.png"
            command("-ss", f"{start / FPS:.6f}", "-i", raw / "take.mkv",
                    "-frames:v", 1, still)
            clips.append(("measure", 0, frames, still))
        else:
            clips.append((shot, start, frames, raw / "take.mkv"))
    clips.append(("hero", 0, OUTRO, clean))
    concat = []
    for i, (shot, start, frames, source) in enumerate(clips):
        clip = build / f"cut-{i:02d}.mp4"
        opening = ["-loop", "1", "-framerate", "30"] if source.suffix == ".png" else [
            "-ss", f"{start / FPS:.6f}"
        ]
        filters = framing(shot)
        if i == len(clips) - 1:
            filters += ",fade=t=out:st=11.5:d=0.5:color=0x20262a"
        command(*opening, "-i", source, "-filter_complex_threads", 2,
                "-filter_complex", filters, "-an", "-frames:v", frames,
                "-r", FPS, "-c:v", "libx264", "-threads", 3, "-preset", "veryfast",
                "-crf", 17, "-pix_fmt", "yuv420p", clip)
        concat.extend((f"file '{clip.name}'", f"duration {frames / FPS:.9f}"))
        print(f"Rendered {i + 1}/{len(clips)} ({shot})", flush=True)

    (build / "clips.txt").write_text("\n".join(concat) + "\n")
    (build / "cues.tsv").write_text("".join(
        f"{frame / FPS:.2f}\t{cue}\n" for cue, frame in voices))
    voice = build / "voice.wav"
    make_voice(voices, audio, total, voice)
    stats = command("-i", voice, "-af", "loudnorm=print_format=json", "-f", "null",
                    "-", capture_output=True)
    reading = json.loads(re.findall(r"\{[^{}]+\}", stats.stderr)[-1])
    # Match the reference episode and limit the occasional speech peak.
    gain = -16.55 - float(reading["input_i"])
    levels = f"volume={gain:.2f}dB,aresample=48000,alimiter=limit=0.84:level=false:latency=true"
    command("-f", "concat", "-safe", 0, "-i", build / "clips.txt", "-i", voice,
            "-map", "0:v:0", "-map", "1:a:0", "-map_metadata", "-1", "-c:v", "copy",
            "-af", levels, "-c:a", "aac", "-ar", 48000, "-b:a", "160k",
            "-movflags", "+faststart", output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("capture", type=Path)
    parser.add_argument("audio", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    render(args.capture, args.audio, args.output)


if __name__ == "__main__":
    main()
