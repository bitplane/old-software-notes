#!/usr/bin/env python3
"""Drive and record the live DeedPlot session on the assigned hidden display."""
import argparse
from contextlib import contextmanager
import math
import os
from pathlib import Path
import re
import shutil
import signal
import subprocess
import threading
import time
import wave

import controls as dos

FPS = 30
VOICE_LEAD = .30
FILM = Path(__file__).resolve().parent.parent

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("display", type=int)
    parser.add_argument("work", type=Path)
    parser.add_argument("--archive", type=Path)
    parser.add_argument("--saved-take", type=Path,
                        help="reopen the PLTs from an existing take for printer and map pickups")
    parser.add_argument("--rehearsal", action="store_true")
    args = parser.parse_args()
    work = args.work.resolve()
    work.mkdir(parents=True, exist_ok=True)
    if (work / "dos").exists():
        parser.error("use a fresh work directory for each take")
    dos.DISPLAY = f":{args.display}"
    command = [str(FILM / "plan/launch.sh"), str(args.display), str(work)]
    if args.archive:
        command.append(str(args.archive.resolve()))
    with (work / "launch.log").open("w") as log:
        launch = subprocess.Popen(
            command, stdout=log, stderr=subprocess.STDOUT, start_new_session=True,
        )
        try:
            wait_for_window(launch)
            if args.saved_take:
                pickups(work, args.saved_take.resolve())
            else:
                record(work, args.rehearsal)
        finally:
            if launch.poll() is None:
                launch.send_signal(signal.SIGTERM)
            try:
                launch.wait(timeout=5)
            except subprocess.TimeoutExpired:
                os.killpg(launch.pid, signal.SIGKILL)
                launch.wait(timeout=5)

def window_height():
    result = subprocess.run(
        ["xwininfo", "-root", "-tree"], capture_output=True, text=True,
        env={**os.environ, "DISPLAY": dos.DISPLAY},
    )
    match = re.search(r'DOSBox-X.*"dosbox-x"\)  640x(400|480)\+80\+100', result.stdout)
    return int(match[1]) if match else 0

def wait_for_window(launch):
    for _ in range(100):
        if launch.poll() is not None:
            raise RuntimeError("DOSBox-X launcher exited during startup")
        if window_height() == 400:
            time.sleep(.55)
            return
        time.sleep(.1)
    raise RuntimeError("DOSBox-X window did not appear at the capture position")

def live_video(dest, frames, started):
    command = [
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "rawvideo",
        "-pixel_format", "rgb24", "-video_size", "640x480", "-framerate", str(FPS),
        "-i", "-", "-an", "-c:v", "libx264rgb", "-crf", "0", "-preset", "ultrafast",
        "-threads", "2", str(dest),
    ]
    with subprocess.Popen(command, stdin=subprocess.PIPE) as encoder:
        deadline = time.monotonic()
        started.append(deadline)
        for i in range(frames):
            time.sleep(max(0, deadline + i / FPS - time.monotonic()))
            encoder.stdin.write(dos.screen().tobytes())
        encoder.stdin.close()
        if encoder.wait():
            raise RuntimeError(f"Capture encoder failed for {dest}")

class Take:
    def __init__(self, work, rehearsal):
        self.work = work
        self.rehearsal = rehearsal
        self.clock = 0
        self.shots = work / "shots"
        self.shots.mkdir()
        self.live = work / "live"
        self.live.mkdir()

    @contextmanager
    def scene(self, name):
        print(name, flush=True)
        if self.rehearsal:
            yield
            dos.still(self.shots / f"{name}.png")
            return
        with wave.open(str(FILM / "wavs" / f"{name}.wav")) as voice:
            seconds = voice.getnframes() / voice.getframerate()
        frames = math.ceil((seconds + VOICE_LEAD + .55) * FPS)
        started = []
        camera = threading.Thread(
            target=live_video, args=(self.live / f"{name}.mkv", frames, started),
        )
        camera.start()
        while not started and camera.is_alive():
            time.sleep(.01)
        if not started:
            raise RuntimeError(f"Capture failed to start for {name}")
        self.clock = started[0]
        yield
        if time.monotonic() > self.clock + frames / FPS:
            raise RuntimeError(f"Action ran past the cut in {name}")
        camera.join()
        dos.still(self.shots / f"{name}.png")

    def at(self, second):
        if not self.rehearsal:
            time.sleep(max(0, self.clock + second - time.monotonic()))

    def field(self, value):
        dos.field(value, 42 if self.rehearsal else 87)

    def still(self, name, height=400):
        dos.still(self.shots / f"{name}.png", height)

    def map_result(self, name):
        # During the mode change the window goes black. Find the first full
        # plot by its right boundary and capture before the animated notice.
        until = time.monotonic() + 5
        edge = (639, 280)
        while time.monotonic() < until:
            frame = dos.screen()
            if max(frame.getpixel(edge)) > 100:
                frame.save(self.shots / f"{name}.png")
                return
            time.sleep(.015)
        raise RuntimeError(f"Map frame did not appear for {name}")

    def leave_map(self):
        for _ in range(75):
            if window_height() == 400:
                time.sleep(.2)
                return
            dos.key("Return", delay=.45)
        raise RuntimeError("DeedPlot did not return to text mode")

def record(work, rehearsal):
    take = Take(work, rehearsal)
    scene, at, field = take.scene, take.at, take.field
    key = dos.key
    dos.startup()

    with scene("02-menu"):
        pass
    with scene("03-start"):
        at(.45); key("s")
        at(1.5); key("n")
        at(3.0); key("y")
        at(4.15); key("Return")
        at(5.8); field("Mill yard fence")
        at(8.0); field("Gate post")
        at(12.2); key("n")
    with scene("04-east"):
        at(2.5); key("Return", "Return")
        at(5.4); field("90")
        at(7.3); field("240")
        at(9.15); field("South fence")
    with scene("05-north"):
        at(.45); key("Return", "Return")
        at(2.2); field("0")
        at(4.2); field("120")
        at(5.55); field("East fence")
    with scene("06-stone"):
        at(.65); key("Return", "Return")
        at(2.7); field("N 36/52/11 W")
        at(12.2); field("100")
        at(14.1); field("Stone wall")
    with scene("07-west"):
        at(.6); key("Return", "Return")
        at(3.0); field("270")
        at(4.05); field("180")
        at(5.1); field("North fence")
    with scene("08-south"):
        at(.65); key("Return", "Return")
        at(1.75); field("180")
        at(3.25); field("180")
        at(6.2); field("Back to gate")
    with scene("09-save"):
        at(1.2); field("q")
        at(3.45); key("w")
        at(5.5); field("MILLGAP")
    with scene("10-map"):
        at(.45); key("m")
    key("n", delay=0)
    take.map_result("gap-live")
    take.leave_map()

    with scene("13-close"):
        at(.45); key("c")
        at(2.85); key("Return")
        at(5.4); key("Return")
        at(7.8); key("Return")
    with scene("14-error"):
        take.still("gap-misclosure")
    key("n")

    with scene("15-display"):
        at(.50); key("d")
        at(2.4); key("y", "n", "y")
        at(5.1); key("n")
    with scene("16-discrepancy"):
        for _ in range(6):
            key("Return", delay=.35)
        take.still("gap-call-list")
    key("Return", "n")

    # Start clean so the previous calls and automatic station counters
    # do not carry through into the saved corrected file.
    key("q", delay=.55)
    dos.field("deedplt0", 60)
    time.sleep(.7)
    dos.startup()
    dos.begin(32)
    for row in dos.CALLS:
        dos.call(*row, 32)
    key("Return", "Return")
    dos.field("180", 42)
    with scene("17-reenter"):
        at(7.3); field("200")
        at(8.7); field("Back to gate")
        at(10.5); field("q")
    with scene("18-write"):
        at(.45); key("w")
        at(4.1); field("MILLYARD")
    with scene("19-zero"):
        at(.5); key("c")
        at(2.15); key("Return")
        at(3.25); key("Return")
        at(4.3); key("Return")
        take.still("yard-misclosure")
    with scene("20-area"):
        at(3.2); key("y")
        at(5.1); key("y")
        at(8.1); key("y")
        take.still("yard-area")

    with scene("21-reopen"):
        at(1.8); key("Return", "t", "y")
        at(5.75); key("r")
        at(6.5); field("MILLYARD")
    with scene("22-list"):
        at(.55); key("l")
        at(2.1); key("n")
        at(4.0); key("n")
        at(5.7)
        for _ in range(6):
            key("Return", delay=.35)
    with scene("23-coordinates"):
        take.still("yard-coordinate-list")
    key("Return")
    key("m", "n", delay=0)
    take.map_result("yard-reopened")
    take.leave_map()

    printer_and_gap(take)

def pickups(work, saved):
    take = Take(work, rehearsal=True)
    for name in ("MILLYARD.PLT", "MILLGAP.PLT"):
        shutil.copyfile(saved / "dos" / name, work / "dos" / name)
    dos.startup()
    dos.read("MILLYARD")
    dos.key("m", "n", delay=0)
    take.map_result("yard-reopened")
    take.leave_map()
    printer_and_gap(take)

def printer_and_gap(take):
    print("Printer outputs", flush=True)
    key = dos.key
    work = take.work
    key("d", "y", "n", "y", "y")
    move_print(work, "MILLYARD-CALLS.PRN")
    key("l", "n", "y")
    move_print(work, "MILLYARD-COORDS.PRN")
    key("Return", "m", "y", "y", "n")
    dos.field("40")
    take.still("yard-print-settings")
    key("Return", delay=0)
    take.map_result("yard-print-preview")
    take.leave_map()
    move_print(work, "MILLYARD-MAP.PRN")

    # Reopen the short take as well for its test-data evidence.
    key("t", "y")
    dos.read("MILLGAP")
    key("m", "n", delay=0)
    take.map_result("gap-reopened")
    take.leave_map()

    key("q", delay=.48)
    dos.field("exit")

def move_print(work, filename):
    time.sleep(2.1)
    source = work / "deed.prn"
    if not source.is_file() or source.stat().st_size == 0:
        raise RuntimeError(f"No parallel-port output for {filename}")
    shutil.move(source, work / filename)

if __name__ == "__main__":
    main()
