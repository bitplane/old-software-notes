"""Draw at the pace of the script and optionally record the hidden DOS screen."""
from contextlib import contextmanager
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import time
import wave

import bc
from actions import ACTIONS, SAVE

ROOT = Path(__file__).resolve().parent.parent
STARTUP = 1.5
FPS = 30
LEAD = .35

# Offsets from the start of each line for menus or operations that follow
# the first phrase. All remaining operations begin with the line.
CUES = {
    "b2": 1.4, "c1": .7, "c31": 1.8, "c5": .9,
    "d1": 2.2, "d2": .75, "e2": .3, "e3": 1.15,
    "f2": .9, "f51": .7, "f7": .75,
}

def rounded(seconds):
    return round(seconds * FPS) / FPS

def hold(until, recorder=None):
    while time.monotonic() < until:
        if recorder and recorder.poll() is not None:
            raise RuntimeError("screen capture exited")
        time.sleep(min(.25, max(0, until - time.monotonic())))

@contextmanager
def recorder(name, enabled):
    if not enabled:
        yield None
        return
    log = (ROOT / "raw" / f"{name}.log").open("w")
    command = [
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "warning",
        "-filter_threads", "1", "-f", "x11grab", "-draw_mouse", "0",
        "-framerate", str(FPS), "-video_size", "1280x960",
        "-i", os.environ["DISPLAY"], "-vf", "scale=640:480:flags=neighbor",
        "-c:v", "libx264rgb", "-crf", "0", "-preset", "ultrafast",
        "-threads", "2", str(ROOT / "raw" / f"{name}.mkv"),
    ]
    process = subprocess.Popen(command, stdin=subprocess.DEVNULL, stdout=log, stderr=log)
    try:
        hold(time.monotonic() + STARTUP, process)
        yield process
    finally:
        if process.poll() is None:
            process.send_signal(signal.SIGINT)
            try:
                process.wait(timeout=12)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait(timeout=3)
        log.close()

def lines():
    for row in (ROOT / "plan" / "script.txt").read_text().splitlines():
        if not row or row.startswith("#"):
            continue
        chapter, ident, _, extra = row.split("|")
        with wave.open(str(ROOT / "voice" / f"{ident}.wav")) as speech:
            seconds = speech.getnframes() / speech.getframerate()
        yield chapter, ident, seconds, float(extra)

def run_line(line, process, zero):
    chapter, ident, seconds, extra = line
    started = time.monotonic()
    if process and process.poll() is not None:
        raise RuntimeError("screen capture exited")
    bc.do(*ACTIONS[ident])
    bc.shot(ident)
    hold(time.monotonic() + .23, process)
    duration = rounded(time.monotonic() - started)
    print(f"{chapter:22s} {ident:4s} {duration:5.2f}s", flush=True)
    return dict(chapter=chapter, id=ident, length=duration,
                source=rounded(STARTUP + started - zero), lead=CUES.get(ident, 0),
                extra=extra, audio=LEAD, voice=seconds)

def main(mode):
    if mode not in ("rehearse", "record"):
        raise SystemExit("usage: take.py rehearse|record")
    record = mode == "record"
    script = list(lines())
    timeline = []
    with recorder("drawing", record) as process:
        begin = time.monotonic()
        for line in script[1:-1]:
            timeline.append(run_line(line, process, begin))
        hold(time.monotonic() + .5, process)
    # The file picker shows a directory. Pick the new name out of shot.
    bc.do(*SAVE)
    bc.do("m:28,435")
    drawing = ROOT / "c" / "BCAD" / "BRACKET.BDF"
    if not drawing.is_file() or drawing.stat().st_size < 300:
        raise RuntimeError("bCAD did not write the bracket drawing")
    bc.shot("saved-screen")
    from picture import picture
    picture(ROOT / "shots/saved-screen.png", ROOT / "shots/picture.png")
    for line, at in [(script[0], 0), (script[-1], len(timeline) + 1)]:
        chapter, ident, seconds, extra = line
        timeline.insert(at, dict(chapter=chapter, id=ident, length=0.0,
                                 lead=0.0, extra=extra, audio=LEAD, voice=seconds))
    (ROOT / "raw" / f"{mode}.json").write_text(json.dumps(timeline, indent=2) + "\n")

if __name__ == "__main__":
    main(sys.argv[1])
