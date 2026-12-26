#!/usr/bin/env python3
"""Launch, capture and shut down each take on its own private display."""
import argparse
from contextlib import contextmanager
import os
from pathlib import Path
import re
import signal
import subprocess
import time

from drive import CAD

DEFAULT_LAUNCHER = "programs/home-builders-cad/new/tools/start-workbench"


@contextmanager
def emulator(repo, work, display):
    command = [repo / DEFAULT_LAUNCHER, work, str(display)]
    process = subprocess.Popen(command, stdout=subprocess.PIPE, text=True)
    try:
        line = process.stdout.readline()
        match = re.fullmatch(r"DISPLAY=(:\d+) XAUTHORITY=(\S+)\n", line)
        if not match:
            raise RuntimeError(f"Workbench did not start: {line.strip()}")
        os.environ["DISPLAY"], auth = match.groups()
        os.environ["XAUTHORITY"] = auth
        time.sleep(9)
        window = subprocess.check_output(
            ["xdotool", "search", "--name", "FS-UAE"], text=True,
        ).splitlines()[0]
        subprocess.run(
            ["xdotool", "mousemove", "220", "130", "windowfocus", window], check=True,
        )
        yield
    finally:
        if process.poll() is None:
            process.terminate()
        process.wait(timeout=10)


@contextmanager
def capture(directory, label):
    video = directory / f"{label}.mkv"
    with (directory / f"{label}-capture.log").open("w") as log:
        command = [
            "ffmpeg", "-hide_banner", "-nostats", "-debug_ts", "-n",
            "-f", "x11grab", "-framerate", "30", "-draw_mouse", "0",
            "-video_size", "960x720", "-i", f"{os.environ['DISPLAY']}+160,90",
            "-c:v", "libx264", "-pix_fmt", "yuv444p", "-preset", "ultrafast",
            "-qp", "0", "-threads", "2", "-g", "30", video,
        ]
        process = subprocess.Popen(command, stderr=log)
        try:
            time.sleep(1.8)
            if process.poll() is not None:
                raise RuntimeError(f"Capture failed. See {log.name}")
            yield
        finally:
            if process.poll() is None:
                process.send_signal(signal.SIGINT)
            status = process.wait(timeout=12)
            if status not in (0, 255):
                raise RuntimeError(f"Capture ended with status {status}. See {log.name}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repository", type=Path)
    parser.add_argument("work", type=Path, help="Private absolute path, with no spaces")
    parser.add_argument("voice", type=Path)
    parser.add_argument("--take", choices=("draw", "verify", "price", "exports", "both"), default="both")
    parser.add_argument("--display", type=int, default=961, choices=range(960, 970))
    args = parser.parse_args()
    work = args.work.resolve()
    work.mkdir(parents=True, exist_ok=True)
    shots = work / "shots"

    if args.take in ("draw", "both"):
        with emulator(args.repository, work / "guest", args.display):
            with capture(work, "draw"), (work / "draw-cues.log").open("x") as events:
                CAD(shots, args.voice, events).compose("01a", "06a-save")
        projects = work / "guest/projects"
        for ext in ("COORDINATES", "TYPES", "CUSTOM", "TEXT"):
            if not (projects / f"FarmFinal.{ext}").is_file():
                raise RuntimeError("The save did not produce all four project files")

    if args.take in ("verify", "both"):
        with emulator(args.repository, work / "guest", args.display):
            # Set the working zoom before the cut from the saved plan.
            with (work / "verify-cues.log").open("x") as events:
                cad = CAD(shots, args.voice, events)
                cad.prepare_reopen()
                with capture(work, "verify"):
                    cad.compose("06a-open", "08")
                cad.export(work / "guest/projects")

    if args.take == "price":
        with emulator(args.repository, work / "guest", args.display):
            cad = CAD(shots)
            cad.prepare_reopen()
            cad.reopen()
            cad.menu(686, 82, [])
            time.sleep(1.1)
            cad.point(222, 296)
            cad.tap()
            time.sleep(1.8)
            cad.drag(537, 169)
            cad.quantities()
            with capture(work, "price"), (work / "price-cues.log").open("x") as events:
                cad.voice = args.voice
                cad.events = events
                cad.compose("07b", "08")

    if args.take == "exports":
        with emulator(args.repository, work / "guest", args.display):
            cad = CAD(shots)
            cad.prepare_reopen()
            cad.reopen()
            cad.export(work / "guest/projects")


if __name__ == "__main__":
    main()
