#!/usr/bin/env python3
"""Record and assemble the PolyWog film. Run with REPO and WORK as arguments."""

import argparse
import json
import os
from pathlib import Path
import re
import signal
import subprocess as sp
import threading
import time
import wave

from shots import BUILD, INTRO, REOPEN, SHOTS


FPS = 30
RATE = 22050
# Source rectangles in the 1024x768 capture, as width, height, x, y.
CROPS = {
    "full": (916, 732, 54, 18),
    "hero": (916, 572, 54, 18),
    "dimension": (432, 244, 296, 272),
    "frequency": (480, 270, 272, 254),
    "counts": (320, 180, 56, 586),
    "round": (666, 536, 276, 50),
    "console": (592, 334, 376, 414),
    "rim": (666, 376, 276, 49),
    "span": (480, 270, 504, 20),
}


def run(*command, **kwargs):
    return sp.run(command, check=True, **kwargs)


def voice(work, repo):
    for shot in SHOTS:
        run(repo / "shared/voice/speak", work / f"{shot.name}.wav", shot.words, "1.04")
    headings = {
        "01a": "01 — Finished cloche",
        "02a": "02 — Starting solid",
        "03a": "03 — Front, Zoom All and Fake3D",
        "04a": "04 — Frequency Tesselation",
        "05a": "05 — Normalize all vertices",
        "06a": "06 — Erase the lower half",
        "07a": "07 — Flatten the rim",
        "08a": "08 — Measure the span",
        "09a": "09 — Name and save",
        "10a": "10 — Reopen",
    }
    script = []
    for shot in SHOTS:
        if shot.name in headings:
            script.extend(("", f"[{headings[shot.name]}]"))
        script.append(shot.words)
    (work / "script.txt").write_text("\n".join(script).strip() + "\n")


def take(work, driver, display, name, shots):
    target = work / f"{name}.mkv"
    with (work / f"{name}.ffmpeg.log").open("w") as logs:
        record = sp.Popen([
            "ffmpeg", "-hide_banner", "-loglevel", "warning", "-y",
            "-nostdin", "-stats_period", "0.1", "-progress", "pipe:1",
            "-f", "x11grab", "-video_size", "1024x768", "-framerate", str(FPS),
            "-draw_mouse", "0", "-i", display, "-an", "-c:v", "libx264rgb",
            "-crf", "0", "-preset", "ultrafast", "-tune", "zerolatency",
            "-threads", "2", str(target),
        ], stdout=sp.PIPE, stderr=logs, text=True)
        env = dict(os.environ, DISPLAY=display)
        manifest = {}
        drain = None
        try:
            timestamp = 0
            for line in record.stdout:
                key, _, value = line.strip().partition("=")
                if key == "out_time_us" and value.isdigit():
                    timestamp = int(value) / 1_000_000
                if key == "progress" and value == "continue":
                    origin = time.monotonic() - max(0, timestamp - 1 / FPS)
                    break
            else:
                raise RuntimeError(f"Capture failed. See {logs.name}")

            def drain_progress():
                for _ in record.stdout:
                    pass

            drain = threading.Thread(target=drain_progress, daemon=True)
            drain.start()

            def frame():
                return round((time.monotonic() - origin) * FPS)

            for shot in shots:
                if record.poll() is not None:
                    raise RuntimeError(f"Capture stopped. See {logs.name}")
                start = frame()
                onset = 0.42
                with wave.open(str(work / f"{shot.name}.wav"), "rb") as audio:
                    speech_end = onset + audio.getnframes() / audio.getframerate()
                t0 = time.monotonic()
                if shot.actions:
                    time.sleep(shot.action_at)
                    run("python3", driver, *shot.actions.split(), env=env)
                actions_end = time.monotonic() - t0
                if actions_end > speech_end + 1:
                    onset += min(2.0, (actions_end - speech_end) * 0.55)
                    speech_end = onset + audio.getnframes() / audio.getframerate()
                length = max(speech_end, actions_end) + shot.tail
                time.sleep(max(0, t0 + length - time.monotonic()))
                end = frame()
                manifest[shot.name] = [start, end, onset]
                (work / f"{name}.partial.json").write_text(json.dumps(manifest, indent=2) + "\n")
                print(f"{shot.name}  {start / FPS:6.2f}–{end / FPS:6.2f}  "
                      f"speech {speech_end:.2f}  actions {actions_end:.2f}", flush=True)
            time.sleep(0.4)
        finally:
            if record.poll() is None:
                record.send_signal(signal.SIGINT)
            try:
                record.wait(timeout=5)
            except sp.TimeoutExpired:
                record.kill()
                record.wait()
            if drain is not None:
                drain.join(timeout=5)
    (work / f"{name}.json").write_text(json.dumps(manifest, indent=2) + "\n")


def assemble(work, output):
    manifests = {
        name: json.loads((work / f"{name}.json").read_text())
        for name in ("build", "reopen")
    }
    videos = []
    with wave.open(str(work / "narration.wav"), "wb") as narration:
        narration.setparams((1, 2, RATE, 0, "NONE", "not compressed"))
        for shot in SHOTS:
            take_name = "build" if shot in BUILD else "reopen"
            start, end, onset = manifests[take_name][shot.name]
            frames = end - start
            crop = ":".join(map(str, CROPS[shot.view]))
            filters = (f"crop={crop}:exact=1,scale=1920:1080:"
                       "force_original_aspect_ratio=decrease:force_divisible_by=2:"
                       "flags=lanczos,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,setsar=1")
            if shot.hold_from:
                source, offset = shot.hold_from
                start = manifests[take_name][source][0] + round(offset * FPS)
                filters = f"trim=end_frame=1,{filters},tpad=stop_mode=clone:stop={frames - 1}"
            clip = work / f"{shot.name}.mp4"
            run("ffmpeg", "-v", "error", "-y", "-ss", f"{start / FPS:.9f}",
                "-i", work / f"{take_name}.mkv", "-vf", filters, "-filter_threads", "2",
                "-an", "-frames:v", str(frames), "-r", str(FPS), "-c:v", "libx264",
                "-threads", "4", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p",
                "-video_track_timescale", "30000", clip)
            videos.append(f"file '{clip.name}'")
            total = round(frames * RATE / FPS)
            lead = round(onset * RATE)
            with wave.open(str(work / f"{shot.name}.wav"), "rb") as audio:
                if (audio.getnchannels(), audio.getsampwidth(), audio.getframerate()) != (1, 2, RATE):
                    raise ValueError("Unexpected narrator audio format.")
                narration.writeframes(b"\0\0" * lead)
                narration.writeframes(audio.readframes(audio.getnframes()))
                narration.writeframes(b"\0\0" * (total - lead - audio.getnframes()))

    (work / "clips.txt").write_text("\n".join(videos) + "\n")
    # Match other workshop films at roughly -16.5 LUFS.
    loudnorm = "loudnorm=I=-16.5:TP=-2:LRA=8"
    measured = run("ffmpeg", "-hide_banner", "-i", work / "narration.wav",
                   "-af", f"highpass=f=65,{loudnorm}:print_format=json",
                   "-f", "null", "-", capture_output=True, text=True).stderr
    levels = json.loads(re.search(r"\{\s*\"input_i\".*?\}", measured, re.S).group())
    for field in ("i", "tp", "lra", "thresh"):
        loudnorm += f":measured_{field}={levels[f'input_{field}']}"
    loudnorm += f":offset={levels['target_offset']}:linear=true"
    run("ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "1", "-i", work / "clips.txt",
        "-i", work / "narration.wav", "-map", "0:v:0", "-map", "1:a:0", "-map_metadata", "-1",
        "-c:v", "copy", "-af", f"highpass=f=65,{loudnorm}", "-c:a", "aac", "-b:a", "128k",
        "-ar", "48000", "-movflags", "+faststart", output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["voice", "build", "reopen", "assemble"])
    parser.add_argument("repo", type=Path)
    parser.add_argument("work", type=Path)
    parser.add_argument("--display", default=os.environ.get("DISPLAY", ""))
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    stages = args.work.resolve() / "takes"
    stages.mkdir(parents=True, exist_ok=True)
    driver = args.repo / "programs/polywog/new/film/plan/drive.py"
    if args.command == "voice":
        voice(stages, args.repo)
    elif args.command == "assemble":
        assemble(stages, args.output or stages / "polywog.mp4")
    else:
        if not re.fullmatch(r":[1-9][0-9]{2,4}", args.display):
            parser.error("Specify an assigned hidden display, such as :1265.")
        shots = BUILD if args.command == "build" else REOPEN + INTRO
        take(stages, driver, args.display, args.command, shots)


if __name__ == "__main__":
    main()
