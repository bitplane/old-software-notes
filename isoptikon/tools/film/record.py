#!/usr/bin/env python3
"""Capture Isoptikon only, then drive the timed drawing."""
import os
from pathlib import Path
import queue
import subprocess
import threading
import time

ROOT = Path(__file__).resolve().parent.parent
os.chdir(ROOT)
DISPLAY = os.environ.get("ISO_CAPTURE_DISPLAY", ":751")
lines = queue.Queue()

def progress(source):
    for line in source:
        lines.put((time.monotonic(), line.strip()))

def capture():
    with (ROOT / "work/record.err").open("w") as errors:
        command = [
            "nice", "-n", "10", "ffmpeg", "-y", "-hide_banner", "-loglevel", "warning",
            "-stats_period", "0.20", "-progress", "pipe:1",
            "-f", "x11grab", "-framerate", "30", "-probesize", "262144",
            "-video_size", "768x576", "-i", f"{DISPLAY}+1,22",
            "-t", "480", "-an", "-c:v", "libx264", "-threads", "2", "-preset", "ultrafast",
            "-tune", "zerolatency", "-crf", "12", "-pix_fmt", "yuv444p", "work/drawing.mkv",
        ]
        recording = subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                     stderr=errors, text=True)
        threading.Thread(target=progress, args=(recording.stdout,), daemon=True).start()
        try:
            deadline = time.monotonic() + 15
            while time.monotonic() < deadline and recording.poll() is None:
                try:
                    seen, line = lines.get(timeout=.5)
                except queue.Empty:
                    continue
                if line.startswith("out_time_us=") and line.split("=", 1)[1].isdigit():
                    offset = int(line.split("=", 1)[1]) / 1_000_000
                    (ROOT / "work/capture-clock").write_text(f"{seen - offset:.6f}\n")
                    break
            else:
                raise RuntimeError("No frames from the hidden display")
            with (ROOT / "work/take.tsv").open("w") as cues:
                subprocess.run(["nice", "-n", "10", "python3", "-I", "scripts/play.py",
                                "Treadle Guard", "--audio"], stdout=cues, check=True, timeout=455)
            if recording.poll() is not None:
                raise RuntimeError("Capture ended during the drawing")
        finally:
            if recording.poll() is None:
                recording.stdin.write("q\n")
                recording.stdin.flush()
                recording.wait(timeout=12)
        if recording.returncode:
            raise RuntimeError(f"Screen capture exited with code {recording.returncode}")

if __name__ == "__main__":
    capture()
