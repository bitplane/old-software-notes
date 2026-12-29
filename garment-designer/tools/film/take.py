#!/usr/bin/env python3
"""Synthesize the narration, drive and record a live take, or edit that take."""
import argparse
from itertools import takewhile
import json
import math
import os
from pathlib import Path
import re
import signal
import subprocess as sp
import time
import wave

FILM = Path(__file__).resolve().parents[1]
WORKSHOP = FILM.parents[3]
FPS = 30


def read_cues():
    cues = []
    for line in (FILM / "tools/cues.txt").read_text().splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        name, seconds, speech, view, commands = (field.strip() for field in line.split("|"))
        events = []
        for event in commands.split(";"):
            offset, command = event.strip().split(maxsplit=1)
            events.append((float(offset), command))
        cues.append((name, float(seconds), float(speech), view, events))
    return cues


def get_timeline(cues):
    end = 0
    scene = 0
    edits = [(0, "full")]
    events = []
    voices = {}
    for name, duration, speech, view, actions in cues:
        if duration:
            scene, end = end, end + round(duration * FPS)
            voices[name] = (scene + round(speech * FPS), end)
            edits.append((scene, view))
        for offset, command in actions:
            frame = scene + round(offset * FPS)
            if command == "cut":
                edits.append((frame, view))
            else:
                events.append((frame, command))
    views = []
    for frame, view in sorted(dict(edits).items()):
        if not views or views[-1][1] != view:
            views.append((frame, view))
    return end, sorted(events), views, voices


def make_voice(work, voices, end):
    speaker = WORKSHOP / "shared/voice/speak"
    lines = {}
    for line in (FILM / "script.txt").read_text().splitlines():
        name, words = line.split(" | ", 1)
        lines[name] = words
    if lines.keys() != voices.keys():
        raise ValueError("Voice script and screen cue names differ")

    for name, words in lines.items():
        wav = work / f"voice-{name}.wav"
        result = sp.run([speaker, wav, words, "1.12"], capture_output=True, text=True, check=True)
        print(name, result.stdout.split("Hz", 1)[0] + "Hz", flush=True)

    # Each line has its own entry point so the spoken numbers can follow the redraw.
    rate = 22050
    audio = bytearray(end * rate // FPS * 2)
    for name, (start, stop) in voices.items():
        with wave.open(str(work / f"voice-{name}.wav")) as clip:
            assert (clip.getnchannels(), clip.getsampwidth(), clip.getframerate()) == (1, 2, rate)
            data = clip.readframes(clip.getnframes())
        position = start * rate // FPS * 2
        if position + len(data) > stop * rate // FPS * 2:
            raise ValueError(f"Narration cue {name} overruns its screen time")
        audio[position:position + len(data)] = data
    with wave.open(str(work / "narration.wav"), "wb") as track:
        track.setparams((1, 2, rate, 0, "NONE", "not compressed"))
        track.writeframes(audio)


def move(x, y):
    start = dict(line.split("=", 1) for line in
                 sp.check_output(["xdotool", "getmouselocation", "--shell"], text=True).splitlines())
    x0, y0 = int(start["X"]), int(start["Y"])
    seconds = min(0.65, 0.24 + math.hypot(x - x0, y - y0) / 1400)
    steps = max(5, round(seconds * 24))
    now = time.monotonic()
    for step in range(1, steps + 1):
        fraction = step / steps
        eased = fraction * fraction * (3 - 2 * fraction)
        time.sleep(max(0, now + seconds * fraction - time.monotonic()))
        px = round(x0 + (x - x0) * eased)
        py = round(y0 + (y - y0) * eased)
        sp.run(["xdotool", "mousemove", str(px), str(py)], check=True)


def drive(command, shots):
    verb, *args = command.split()
    if verb in ("c", "m"):
        move(*map(int, args))
        if verb == "c":
            time.sleep(0.12)
            sp.run(["xdotool", "click", "1"], check=True)
    elif verb == "k":
        sp.run(["xdotool", "key", "--delay", "130", *args], check=True)
    elif verb == "t":
        sp.run(["xdotool", "type", "--delay", "125", "--", command[2:]], check=True)
    elif verb == "s":
        sp.run(["import", "-window", "root", shots / f"{args[0]}.png"], check=True)
    else:
        raise ValueError(f"Unknown screen action {verb}")


def record(work, display, end, events):
    os.environ["DISPLAY"] = f":{display}"
    windows = sp.check_output(["xdotool", "search", "--onlyvisible", "--name",
                               "Garment Designer Demo", "getwindowname", "%@"], text=True)
    if windows.splitlines() != ["Garment Designer Demo"]:
        raise RuntimeError("Start a clean session with the first drawing still in its child window")
    shots = work / "take-stills"
    shots.mkdir(exist_ok=True)
    sp.run(["xdotool", "mousemove", "907", "717"], check=True)
    capture_log = work / "capture.log"
    with capture_log.open("w") as log:
        capture = sp.Popen([
            "ffmpeg", "-nostdin", "-hide_banner", "-y", "-f", "x11grab",
            "-framerate", str(FPS), "-video_size", "1024x768", "-draw_mouse", "1",
            "-i", f":{display}.0", "-an", "-c:v", "ffv1", "-threads", "4",
            work / "screen.mkv",
        ], stderr=log, stdout=sp.DEVNULL)
        try:
            for _ in range(60):
                found = re.search(r"Duration: N/A, start: (\d+\.\d+)", capture_log.read_text())
                if found:
                    break
                if capture.poll() is not None:
                    raise RuntimeError(f"Screen capture failed. See {capture_log}")
                time.sleep(0.1)
            else:
                raise RuntimeError(f"Screen capture did not start. See {capture_log}")
            source_time = float(found[1])
            origin = time.monotonic() + 1.35
            start_frame = round((time.time() - source_time + 1.35) * FPS)
            for frame, command in events:
                time.sleep(max(0, origin + frame / FPS - time.monotonic()))
                if capture.poll() is not None:
                    raise RuntimeError(f"Screen capture stopped. See {capture_log}")
                drive(command, shots)
                print(f"{frame / FPS:6.2f}  {command}", flush=True)
            time.sleep(max(0, origin + end / FPS + 0.75 - time.monotonic()))
        finally:
            if capture.poll() is None:
                capture.send_signal(signal.SIGINT)
            capture.wait(timeout=15)
    (work / "source-frame.txt").write_text(f"{start_frame}\n")


def ffmpeg(*args, **kwargs):
    return sp.run(["ffmpeg", "-nostdin", "-hide_banner", "-y", *args], check=True, **kwargs)


def video_filter(view):
    scale = "scale=1920:1080:force_original_aspect_ratio=decrease:flags=lanczos:out_color_matrix=bt709"
    fit = f"{scale},pad=1920:1080:(ow-iw)/2:(oh-ih)/2,setsar=1"
    rate = f"fps={FPS}:start_time=0"
    if view == "full":
        return f"{rate},{fit}"
    x, y, width, height = view.split(",")
    return f"{rate},crop={width}:{height}:{x}:{y},{fit}"


def edit(work, output, end, views, lead_in, join):
    source_starts = {work: int((work / "source-frame.txt").read_text())}
    if lead_in is not None:
        lead_in = lead_in.resolve()
        source_starts[lead_in] = int((lead_in / "source-frame.txt").read_text())
        join_view = next(view for frame, view in reversed(views) if frame <= join)
        views = sorted(dict([*views, (join, join_view)]).items())
    segments = []
    afters = [start for start, _ in views[1:]] + [end]
    for index, ((start, view), stop) in enumerate(zip(views, afters, strict=True)):
        path = work / f"part-{index:02}.mp4"
        source = lead_in if lead_in is not None and start < join else work
        first_frame = source_starts[source]
        ffmpeg("-loglevel", "error", "-filter_threads", "3",
               "-ss", f"{(first_frame + start) / FPS:.6f}", "-i", source / "screen.mkv",
               "-vf", video_filter(view), "-frames:v", str(stop - start), "-c:v", "libx264",
               "-threads", "4", "-preset", "fast", "-crf", "15", "-pix_fmt", "yuv420p",
               "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
               "-video_track_timescale", "30000", "-movie_timescale", "30000", path)
        segments.append(path.name)
        print(f"{start / FPS:6.2f}–{stop / FPS:6.2f}  {view}", flush=True)
    concat = work / "parts.ffconcat"
    concat.write_text("ffconcat version 1.0\n" +
                      "".join(f"file '{name}'\n" for name in segments))
    target = "loudnorm=I=-16.5:LRA=7:TP=-2"
    measure = ffmpeg("-i", work / "narration.wav", "-af", f"{target}:print_format=json",
                     "-f", "null", "-", capture_output=True, text=True)
    report = json.loads(measure.stderr[measure.stderr.rindex("{"):measure.stderr.rindex("}") + 1])
    normalization = (
        f"{target}:measured_I={report['input_i']}:measured_LRA={report['input_lra']}"
        f":measured_TP={report['input_tp']}:measured_thresh={report['input_thresh']}"
        f":offset={report['target_offset']}:linear=true"
    )
    ffmpeg("-loglevel", "warning", "-f", "concat", "-i", concat,
           "-i", work / "narration.wav", "-map", "0:v:0", "-map", "1:a:0",
           "-c:v", "copy", "-af", normalization, "-c:a", "aac", "-b:a", "128k",
           "-ar", "48000", "-movie_timescale", "30000", "-movflags", "+faststart", output)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("stage", choices=("voice", "record", "edit"))
    cli.add_argument("--work", required=True, type=Path)
    cli.add_argument("--display", type=int, help="Assigned hidden X display number")
    cli.add_argument("--out", type=Path, default=FILM / "garment-designer.mp4")
    cli.add_argument("--lead-in", type=Path,
                     help="Complete take to use through the joined layout, before Generate")
    args = cli.parse_args()
    work = args.work.resolve()
    work.mkdir(parents=True, exist_ok=True)
    cues = read_cues()
    end, events, views, voices = get_timeline(cues)
    if args.stage == "voice":
        make_voice(work, voices, end)
    elif args.stage == "record":
        if args.display is None or args.display < 10:
            cli.error("record requires the assigned hidden --display of at least two digits")
        record(work, args.display, end, events)
    else:
        lead_cues = takewhile(lambda cue: cue[0] != "06a", cues)
        join = sum(round(duration * FPS) for _, duration, _, _, _ in lead_cues)
        edit(work, args.out, end, views, args.lead_in, join)


if __name__ == "__main__":
    main()
