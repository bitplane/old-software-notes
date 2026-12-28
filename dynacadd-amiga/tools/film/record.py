#!/usr/bin/env python3
"""Record one or more cut points from the live Amiga at its original pixel size."""
import argparse
import os
from pathlib import Path
import subprocess
import time

BUILD = """params front iso plane edge shoulder close project first-cap second-cap
           caps copy-tool copy skid-boxes skid-project skid-caps wire hidden-settings
           hide paper circle deck labels title measure reveal""".split()
HERE = Path(__file__).resolve().parent


def record(stage, folder, display, capture_program):
    shot = folder / stage
    env = dict(os.environ, FILM_DISPLAY=display, DISPLAY=display)
    temporary = shot.with_suffix(".recording.mkv")
    with shot.with_suffix(".log").open("w") as log:
        capture = subprocess.Popen(["nice", "-n", "10", capture_program],
                                   stdout=subprocess.PIPE, stderr=log, env=env)
        recorder = subprocess.Popen([
            "nice", "-n", "10", "ffmpeg", "-y", "-loglevel", "warning", "-nostats",
            "-f", "rawvideo", "-pixel_format", "bgr0", "-video_size", "1024x820",
            "-framerate", "30", "-i", "pipe:0", "-an",
            "-c:v", "libx264", "-threads", "2", "-preset", "ultrafast",
            "-crf", "12", "-pix_fmt", "yuv444p", str(temporary),
        ], stdin=capture.stdout, stderr=log)
        capture.stdout.close()
        try:
            time.sleep(0.75)
            if recorder.poll() is not None or capture.poll() is not None:
                raise RuntimeError(f"Screen capture unavailable on {display}")
            subprocess.run([HERE / "draw.sh", stage], env=env, stdout=log, stderr=log, check=True)
            time.sleep(1)
            subprocess.run(["import", "-window", "root", str(shot.with_suffix(".png"))],
                           env=env, check=True)
        finally:
            if capture.poll() is None:
                capture.terminate()
            capture.wait(timeout=10)
            recorder.wait(timeout=15)
        if capture.returncode or recorder.returncode:
            raise RuntimeError(f"Capture failed for {stage}")
    temporary.replace(shot.with_suffix(".mkv"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("display")
    parser.add_argument("folder", type=Path)
    parser.add_argument("stages", nargs="+")
    args = parser.parse_args()
    if not args.display.startswith(":") or not args.display[1:].isdigit() or int(args.display[1:]) < 661:
        parser.error("Use the assigned private display")
    args.folder.mkdir(parents=True, exist_ok=True)
    capture_program = args.folder.resolve() / "capture-amiga"
    source = HERE / "capture.c"
    if not capture_program.exists() or source.stat().st_mtime > capture_program.stat().st_mtime:
        subprocess.run(["cc", "-O2", "-Wall", "-Wextra", str(source), "-lX11",
                        "-o", str(capture_program)], check=True)
    stages = BUILD if args.stages == ["build"] else args.stages
    for stage in stages:
        print(stage, flush=True)
        record(stage, args.folder, args.display, capture_program)


if __name__ == "__main__":
    main()
