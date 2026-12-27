#!/usr/bin/env python3
"""Record the IBM CAD framebuffer and its corresponding cue clock."""

import json
import os
from pathlib import Path
import re
import signal
import subprocess
import sys
import threading

mode = sys.argv[1]
if mode not in ("layout", "details", "preview"):
    raise SystemExit("record.py layout|details|preview")
display = os.environ["DISPLAY"]
if display not in {f":{i}" for i in range(1090, 1100)}:
    raise SystemExit("Use an assigned hidden display :1090 through :1099")

command = [
    "ffmpeg", "-hide_banner", "-nostdin", "-n", "-copyts",
    "-f", "x11grab", "-video_size", "640x480", "-framerate", "30",
    "-draw_mouse", "0", "-i", f"{display}.0",
    "-vf", "showinfo=checksum=0,setpts=PTS-STARTPTS",
    "-fps_mode", "cfr", "-c:v", "libx264rgb", "-preset", "ultrafast",
    "-crf", "0", "-threads", "2", f"{mode}.mkv",
]
with subprocess.Popen(command, stderr=subprocess.PIPE, text=True) as capture:
    with Path(f"{mode}-capture.log").open("w") as log:
        for line in capture.stderr:
            log.write(line)
            match = re.search(r"showinfo.*n:\s*0\s+pts:\s*(\d+)", line)
            if match:
                first_frame = int(match[1]) / 1_000_000
                break
        else:
            raise RuntimeError(f"Capture failed. See {log.name}.")

        def drain():
            for line in capture.stderr:
                log.write(line)

        reader = threading.Thread(target=drain)
        reader.start()
        try:
            script = Path(__file__).with_name("play.py")
            subprocess.run([sys.executable, script, mode, "--timing", f"{mode}-cues.jsonl"],
                           check=True)
        finally:
            capture.send_signal(signal.SIGINT)
            capture.wait(timeout=20)
            reader.join()
        Path(f"{mode}-capture.json").write_text(json.dumps({"first_frame": first_frame}) + "\n")
