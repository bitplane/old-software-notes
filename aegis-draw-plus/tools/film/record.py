#!/usr/bin/env python3
"""Record the assigned hidden display during the narrated replay."""
import argparse
import os
from pathlib import Path
import queue
import subprocess
import threading
import time
import wave

HERE = Path(__file__).resolve().parent


def script():
    cue_sheet = HERE / "script.txt"
    if not cue_sheet.exists():
        cue_sheet = HERE.parent / "script.txt"
    for line in cue_sheet.read_text().splitlines():
        if line.startswith("#") or not line.strip():
            continue
        number, view, seconds, narration = line.split("|", 3)
        yield number, view, float(seconds), narration.strip()


def capture_clock(pipe, progress):
    for line in pipe:
        if line.startswith("out_time_us="):
            value = line.partition("=")[2].strip()
            if value.isdigit():
                progress.put(time.monotonic() - int(value) / 1_000_000)


def record(args):
    session = args.session.resolve()
    output = args.output.resolve()
    environment = dict(os.environ, DISPLAY=f":{args.display}",
                       XAUTHORITY=str(session / "run" / f"Xauthority-{args.display}"))
    takes = [take for take in script() if (int(take[0]) <= 2) == (args.part == "opening")]
    if args.takes:
        first, last = args.takes
        takes = [take for take in takes if first <= int(take[0]) <= last]
    name = args.name or args.part
    frames = output / "frames"
    frames.mkdir(exist_ok=True)
    command = ["nice", "ffmpeg", "-y", "-hide_banner", "-loglevel", "warning",
               "-stats_period", "0.10", "-progress", "pipe:1", "-f", "x11grab",
               "-framerate", "30", "-probesize", "32", "-analyzeduration", "0",
               "-video_size", "960x720", "-draw_mouse", "0", "-i", f":{args.display}",
               "-an", "-c:v", "libx264rgb", "-threads", "2", "-preset", "ultrafast",
               "-tune", "zerolatency", "-crf", "0", str(output / f"{name}.mkv")]
    with ((output / f"{name}.err").open("w") as errors,
          (output / f"{name}.tsv").open("w") as timeline):
        capture = subprocess.Popen(command, env=environment, cwd=session, text=True,
                                   stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=errors)
        progress = queue.Queue()
        threading.Thread(target=capture_clock, args=(capture.stdout, progress), daemon=True).start()
        try:
            origin = progress.get(timeout=12)
            for take, view, seconds, _ in takes:
                with wave.open(str(output / "voice" / f"{take}.wav")) as voice:
                    spoken = voice.getnframes() / voice.getframerate()
                start = time.monotonic()
                print(f"{take} {start - origin:.3f}", flush=True)
                subprocess.run([HERE / "actions.sh", take], cwd=session, env=environment, check=True)
                if take == "32" and args.reference:
                    actual = session / "guest" / "TOOLRACK"
                    if actual.read_bytes() != args.reference.read_bytes():
                        raise ValueError("The filmed native file differs from the rehearsed drawing")
                time.sleep(max(0, start + max(seconds, spoken + 1.0) - time.monotonic()))
                end = time.monotonic()
                print(f"{take}\t{view}\t{start - origin:.5f}\t{end - origin:.5f}",
                      file=timeline, flush=True)
                subprocess.run(["magick", "import", "-window", "root",
                                frames / f"{take}.png"], cwd=session, env=environment, check=True)
                if capture.poll() is not None:
                    raise RuntimeError("Capture ended before the take finished")
        finally:
            if capture.poll() is None:
                capture.stdin.write("q\n")
                capture.stdin.flush()
                try:
                    capture.wait(timeout=8)
                except subprocess.TimeoutExpired:
                    capture.kill()
                    capture.wait()
        if capture.returncode:
            raise RuntimeError(f"Capture exited with {capture.returncode}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("part", choices=["opening", "construction"])
    parser.add_argument("session", type=Path)
    parser.add_argument("display", type=int, choices=range(870, 880))
    parser.add_argument("output", type=Path)
    parser.add_argument("--reference", type=Path)
    parser.add_argument("--takes", nargs=2, type=int, metavar=("FIRST", "LAST"))
    parser.add_argument("--name")
    record(parser.parse_args())
