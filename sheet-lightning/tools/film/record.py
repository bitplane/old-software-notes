#!/usr/bin/env python3
"""Replay and capture Sheet Lightning on the assigned hidden display."""

import argparse
import csv
import os
from pathlib import Path
import re
import shlex
import shutil
import signal
import subprocess
import sys
import time
import wave


HERE = Path(__file__).resolve().parent


def cues():
    for line in (HERE / "cues.txt").read_text().splitlines():
        if line and not line.startswith("#"):
            cue, picture, seconds, actions, speech = map(str.strip, line.split("|", 4))
            yield cue, picture, float(seconds), shlex.split(actions), speech


def wait_ready(process, condition, description, timeout=20):
    by = time.monotonic() + timeout
    while time.monotonic() < by:
        result = condition()
        if result:
            return result
        if process.poll() is not None:
            raise RuntimeError(f"{description} exited with status {process.returncode}")
        time.sleep(0.15)
    raise RuntimeError(f"Timed out waiting for {description}")


def stop(process, sig=signal.SIGTERM):
    if process and process.poll() is None:
        process.send_signal(sig)
        try:
            process.wait(timeout=8)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait()


def narration(work, workshop):
    sound = work / "voice"
    sound.mkdir(exist_ok=True)
    for cue, _, _, _, speech in cues():
        output = sound / f"{cue}.wav"
        if not output.exists():
            subprocess.run([workshop / "shared/voice/speak", output, speech, "1.12"],
                           check=True, stdout=subprocess.DEVNULL)
        with wave.open(str(output)) as wav:
            print(f"{cue:15} {wav.getnframes()/wav.getframerate():6.2f}", flush=True)


def capture(work, workshop, display, fast=False, resume=None, from_cue="body-flat", through_cue="output"):
    os.environ.update(SL_WORK=str(work), SL_DISPLAY=display, DISPLAY=display)
    replay = workshop / "programs/sheet-lightning/new/film/plan/replay.sh"

    def run(*args):
        return subprocess.run([replay, *args], check=True)

    if not (work / "c").is_dir():
        run("init", workshop)
    sheet = work / "c/SHEET"
    if any(sheet.glob("SEED*")):
        raise RuntimeError("Start with a freshly initialized private DOS copy")
    if resume:
        stock = work / "stock"
        stock.mkdir(exist_ok=True)
        for src in sheet.glob("*.GRD"):
            src.rename(stock / src.name)
        if (sheet / "manual").exists():
            (sheet / "manual").rename(stock / "manual")
        shutil.copyfile(resume / "c/SHEET/SEED136.GRD", sheet / "SEED136.GRD")
        if not (work / "voice").exists():
            (work / "voice").symlink_to(resume / "voice", target_is_directory=True)
        patch = (HERE / "pointer-to.py").read_text()
        helper = work / "sl.py"
        text = helper.read_text()
        start, end = text.index("def to("), text.index("PAGES=")
        helper.write_text(text[:start] + patch + "\n" + text[end:])

    launcher = recorder = None
    with (work / "launcher.log").open("wb") as dos_log, (work / "record.log").open("wb") as raw_log:
        try:
            launcher = subprocess.Popen([replay, "start"], stdout=dos_log, stderr=subprocess.STDOUT)

            def window_ready():
                search = subprocess.run(["xdotool", "search", "--onlyvisible", "--name",
                                         "^DOS - DOSBox-X"], capture_output=True)
                return search.returncode == 0

            wait_ready(launcher, window_ready, "DOSBox-X")
            time.sleep(2)
            run("desk")
            if resume:
                run("keys", "k:alt+f", "k:l", "w:.8", "s:load-selector",
                    "a:103,168", "w:.7", "a:170,343", "w:1", "s:reopened",
                    "k:alt+s", "k:Down Down Down Down Down Return", "w:.8",
                    "cut:u", "c:V3D", "k:Escape", "s:reopened-cut")
                if from_cue == "spout-flat":
                    run("keys", "c:FLAT", "w:1.25", "k:Return", "w:1.8", "s:body-flat")
            recorder = subprocess.Popen([
                "ffmpeg", "-y", "-nostdin", "-hide_banner", "-nostats",
                "-f", "x11grab", "-draw_mouse", "0", "-video_size", "1280x960",
                "-framerate", "30", "-i", f"{display}+0,0",
                "-filter_threads", "2", "-vf", "scale=640:480:flags=neighbor,format=yuv444p",
                "-c:v", "libx264", "-threads", "3", "-preset", "ultrafast", "-crf", "10",
                "-g", "30", "-an", work / "desk.mkv"
            ], stdout=subprocess.DEVNULL, stderr=raw_log)

            def capture_start():
                return re.search(r"start: ([\d.]+)", (work / "record.log").read_text())

            epoch = float(wait_ready(recorder, capture_start, "capture").group(1))
            with (work / "take.tsv").open("w", newline="") as timeline:
                writer = csv.writer(timeline, delimiter="\t")
                writer.writerow(("cue", "start", "action_end", "end"))
                enabled = not resume
                for cue, _, seconds, actions, _ in cues():
                    if cue == from_cue:
                        enabled = True
                    if not enabled or actions == ["-"]:
                        continue
                    if fast:
                        actions = [f"w:{min(float(x[2:]), .55)}" if x.startswith("w:") else x
                                   for x in actions]
                    else:
                        voice = work / "voice" / f"{cue}.wav"
                        with wave.open(str(voice)) as wav:
                            seconds = max(seconds, wav.getnframes()/wav.getframerate() + 1.25)
                    start = time.time()
                    print(f"{cue:15} {start - epoch:6.2f}", flush=True)
                    run("keys", *actions)
                    action_end = time.time()
                    time.sleep(max(1 if fast else 1.1,
                                   (0 if fast else seconds) - (action_end - start)))
                    writer.writerow((cue, f"{start-epoch:.3f}",
                                     f"{action_end-epoch:.3f}", f"{time.time()-epoch:.3f}"))
                    timeline.flush()
                    if cue == through_cue:
                        break
            stop(recorder, signal.SIGINT)
            recorder = None
            if through_cue == "output":
                run("keys", "k:Return", "w:.75", "k:space", "w:.8",
                    "out:4,SEEDF.DXF", "out:3,SEEDM.DXF")
        finally:
            stop(recorder, signal.SIGINT)
            stop(launcher)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["narrate", "rehearse", "record"])
    parser.add_argument("work", type=Path)
    parser.add_argument("workshop", type=Path)
    parser.add_argument("--display", default=":971")
    parser.add_argument("--resume", type=Path, help="Pick up at FLAT using this take's SEED136.GRD")
    parser.add_argument("--from-cue", default="body-flat")
    parser.add_argument("--through-cue", default="output")
    args = parser.parse_args()
    work, workshop = args.work.resolve(), args.workshop.resolve()
    work.mkdir(parents=True, exist_ok=True)
    if args.mode == "narrate":
        narration(work, workshop)
    else:
        if not re.fullmatch(r":97[0-9]", args.display):
            sys.exit("Use an assigned hidden display from :970 to :979")
        capture(work, workshop, args.display, fast=args.mode == "rehearse",
                resume=args.resume.resolve() if args.resume else None, from_cue=args.from_cue, through_cue=args.through_cue)
