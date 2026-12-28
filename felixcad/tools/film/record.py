"""Record the live FelixCAD take and log the speech timings for the edit."""
import argparse
import json
from pathlib import Path
import re
import signal
import subprocess
import time
import wave

from controls import DISPLAY, frame, point
from narrate import script
from take import ACTIONS


def wait_until(target):
    time.sleep(max(0, target - time.time()))


def play_cue(cue, lines, origin, log):
    start = time.time() - origin
    beats = []
    for index, (line, actions) in enumerate(zip(lines, ACTIONS[cue], strict=True), 1):
        wav = Path("voice") / f"{cue}-{index}.wav"
        with wave.open(str(wav), "rb") as voice:
            duration = voice.getnframes() / voice.getframerate()
        begin = time.time() + 0.12
        beats.append({"wav": str(wav), "start": begin - origin, "duration": duration,
                      "text": line})
        print(f"{cue}.{index} {begin - origin:6.2f}s {line}", flush=True)
        for offset, action, *arguments in actions:
            wait_until(begin + offset)
            action(*arguments)
        wait_until(max(begin + duration + 0.24, time.time() + 0.23))
    time.sleep(2.65 if cue in {"00", "14"} else 1.50 if cue in {"03", "05", "11"} else 0.65)
    log.append({"cue": cue, "start": start, "end": time.time() - origin, "beats": beats})


def capture(directory, section):
    directory.mkdir(parents=True)
    log = []
    source = directory / "screen.mkv"
    stderr_path = directory / "ffmpeg.log"
    with stderr_path.open("wb") as stderr:
        process = subprocess.Popen([
            "ffmpeg", "-hide_banner", "-nostdin", "-nostats",
            "-thread_queue_size", "128", "-f", "x11grab", "-draw_mouse", "1",
            "-framerate", "30", "-video_size", "1280x800", "-i", DISPLAY,
            "-filter_threads", "2", "-c:v", "libx264", "-threads", "4",
            "-preset", "ultrafast", "-crf", "12", "-pix_fmt", "yuv444p",
            "-fps_mode", "cfr", str(source)
        ], stderr=stderr)
        try:
            for _ in range(120):
                if process.poll() is not None:
                    raise RuntimeError(stderr_path.read_text())
                match = re.search(r"start: (\d+\.\d+)", stderr_path.read_text())
                if match:
                    origin = float(match[1])
                    break
                time.sleep(0.12)
            else:
                raise RuntimeError(f"No first frame timestamp in {stderr_path}")
            if abs(origin - time.time()) > 15:
                raise RuntimeError(f"Capture timestamp {origin} does not match the session clock")
            point(47 if section == "build" else 73, 64)
            time.sleep(0.45)
            cues = dict(script())
            order = [f"{number:02}" for number in range(1, 14)] if section == "build" else ["14", "00"]
            for cue in order:
                play_cue(cue, cues[cue], origin, log)
                frame(directory / f"cue-{cue}.png")
                (directory / "timeline.json").write_text(json.dumps(log, indent=2))
            time.sleep(0.45)
        finally:
            process.send_signal(signal.SIGINT)
            process.wait(timeout=15)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("take", type=Path)
    parser.add_argument("--section", choices=["build", "reopen"], required=True)
    args = parser.parse_args()
    capture(args.take, args.section)
