#!/usr/bin/env python3
"""Rehearse or record the timed Cascade DRAW recipe on a private display."""
import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import time
import wave

HERE = Path(__file__).resolve().parent
FPS = 30
LEAD = 0.18
PUNCTUATION = {
    "(": "Shift+9", ")": "Shift+0", "[": "bracketleft", "]": "bracketright",
    "<": "Shift+comma", ">": "Shift+period", "^": "Shift+6", ":": "Shift+semicolon",
    ",": "comma", ".": "period", "/": "slash", "-": "minus", "+": "Shift+equal",
    "*": "Shift+8", "_": "space", "~": "Return",
}


def script():
    parts = re.split(r"^\[(\d\d) (.+)\]\s*\n", (HERE / "script.txt").read_text(), flags=re.M)
    return {cue: (title, " ".join(line.split())) for cue, title, line in zip(parts[1::3], parts[2::3], parts[3::3])}


def narrate(speaker, output):
    output.mkdir(parents=True, exist_ok=True)
    for cue, (_, words) in script().items():
        subprocess.run([speaker, str(output / f"{cue}.wav"), words, "1.08"], check=True)


def recipe():
    for raw in (HERE / "take.recipe").read_text().splitlines():
        line = raw.strip()
        if line and not line.startswith("#"):
            yield line


def xdo(*args):
    return subprocess.check_output(["xdotool", *args], text=True, timeout=15, stderr=subprocess.PIPE).strip()


def keys(*names, hold=.068, gap=.053):
    commands = []
    for name in names:
        commands += ["keydown", name, "sleep", str(hold), "keyup", name, "sleep", str(gap)]
    xdo(*commands)


def stroke(text):
    keys(*(PUNCTUATION.get(char, f"Shift+{char.lower()}" if char.isupper() else char) for char in text))


def action(line):
    op, *args = line.split()
    if op in {"key", ":keys"}:
        keys(*args)
    elif op == "cursor":
        keys(*args, hold=.11, gap=.40)
    elif op in {"shot", ":shot"}:
        subprocess.run(["bash", str(HERE / "ui.sh"), "shot", *args], check=True, timeout=8)
    elif op == ":pause":
        time.sleep(float(args[0]))
    else:
        for entry in (op, *args):
            stroke(entry)


def until(deadline):
    time.sleep(max(0, deadline - time.time()))


def geometry(win):
    result = xdo("getwindowgeometry", "--shell", win)
    fields = dict(line.split("=", 1) for line in result.splitlines() if "=" in line)
    return tuple(int(fields[key]) for key in ("X", "Y", "WIDTH", "HEIGHT"))


def verify_context(win, framing):
    width, height = (720, 400) if framing == "menu" else (640, 480)
    actual = geometry(win)
    if actual != (0, 0, width, height):
        raise RuntimeError(f"Expected {framing} at the capture origin, got {actual}")


def replay(work, win, clock, rehearsing, from_cue):
    entries = []
    shot = None
    spoken = script()
    with (work / "capture.jsonl").open("w") as timeline:
        def begin():
            if shot["start"] is None:
                verify_context(win, shot["framing"])
                shot["start"] = time.time()

        def finish():
            if shot is None:
                return
            begin()
            if not rehearsing and shot["cue"] < from_cue:
                return
            if not rehearsing:
                with wave.open(str(work / "wavs" / f"{shot['cue']}.wav")) as clip:
                    audio_duration = clip.getnframes() / clip.getframerate()
                until(shot["start"] + max(audio_duration + LEAD + .37, .8))
                until(time.time() + .40)
            if rehearsing:
                action(f"shot cue-{shot['cue']}")
            else:
                shot["end"] = time.time() - clock
                shot["start"] -= clock
                timeline.write(json.dumps(shot) + "\n")
                timeline.flush()
        for line in recipe():
            if line.startswith("@"):
                finish()
                cue, framing = line[1:].split()
                entries.append(cue)
                title = spoken[cue][0]
                print(f"{cue} {title}", flush=True)
                shot = {"cue": cue, "title": title, "framing": framing, "start": None}
            elif line.startswith("!"):
                if not shot or shot["start"] is not None:
                    raise ValueError(f"Preparation must precede timed actions: {line}")
                action(line[1:].strip())
            else:
                delay, operation = line.split(":", 1)
                begin()
                if not rehearsing and shot["cue"] >= from_cue:
                    until(shot["start"] + float(delay))
                action(operation.strip())
        finish()
    if entries != list(spoken)[2:]:
        raise ValueError("Recording cues do not match the script")


def capture(work):
    with (work / "ffmpeg.log").open("wb") as log:
        return subprocess.Popen([
            "nice", "-n", "10", "ffmpeg", "-y", "-hide_banner", "-nostats", "-loglevel", "info",
            "-thread_queue_size", "32", "-probesize", "32", "-f", "x11grab",
            "-framerate", str(FPS), "-video_size", "720x480", "-draw_mouse", "0",
            "-i", f"{os.environ['DISPLAY']}+0,0", "-an", "-c:v", "libx264",
            "-tune", "zerolatency", "-preset", "ultrafast", "-threads", "2",
            "-g", str(FPS), "-crf", "10", "-pix_fmt", "yuv444p", str(work / "take.mkv"),
        ], stdin=subprocess.PIPE, stderr=log, stdout=subprocess.DEVNULL)


def capture_clock(work, recording):
    for _ in range(100):
        match = re.search(r"Duration: N/A, start: (\d+\.\d+)", (work / "ffmpeg.log").read_text())
        if match:
            return float(match[1])
        if recording.poll() is not None:
            break
        time.sleep(.10)
    raise RuntimeError("Capture did not start. See ffmpeg.log.")


def find_window(launcher):
    for _ in range(75):
        if launcher.poll() is not None:
            break
        try:
            win = xdo("search", "--name", "^Cascade DRAW - DOSBox-X").splitlines()[-1]
            xdo("windowmove", win, "0", "0")
            if geometry(win) == (0, 0, 720, 400):
                xdo("windowfocus", win)
                return win
        except (subprocess.CalledProcessError, IndexError, subprocess.TimeoutExpired):
            pass
        time.sleep(.20)
    raise RuntimeError("Cascade DRAW did not reach the logon window. See emulator.log.")


def run(work, setup, display, rehearsing, from_cue):
    os.chdir(work)
    if (setup / f"Xauthority.{display}").exists():
        raise ValueError("Start with a fresh setup copy for a fresh take")
    os.environ.update(DISPLAY=f":{display}", XAUTHORITY=str(setup / f"Xauthority.{display}"))
    with (work / "emulator.log").open("wb") as log:
        launcher = subprocess.Popen(["bash", "./start.sh", str(display), "1800"], cwd=setup,
                                    stdout=log, stderr=subprocess.STDOUT)
    recording = None
    try:
        win = find_window(launcher)
        time.sleep(.7)
        if not rehearsing:
            recording = capture(work)
        clock = capture_clock(work, recording) if recording else 0
        replay(work, win, clock, rehearsing, from_cue)
        if recording:
            time.sleep(.35)
            recording.communicate(b"q\n", timeout=12)
            if recording.returncode:
                raise RuntimeError("Capture failed. See ffmpeg.log.")
        action("key Escape")
        action(":pause .5")
        action("94")
        action(":pause .45")
        action("17")
        try:
            launcher.wait(timeout=1.2)
        except subprocess.TimeoutExpired:
            action("17")
            launcher.wait(timeout=12)
        subprocess.run(["python3", str(HERE / "fat12.py"), str(setup / "WORK.IMG"), str(work)], check=True)
    finally:
        if recording and recording.poll() is None:
            recording.terminate()
            recording.wait(timeout=12)
        if launcher.poll() is None:
            launcher.terminate()
            launcher.wait(timeout=12)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for mode in ("rehearse", "record"):
        command = commands.add_parser(mode)
        command.add_argument("work", type=Path)
        command.add_argument("setup", type=Path)
        command.add_argument("display", type=int, choices=range(890, 900))
        command.add_argument("--from-cue", default="03", choices=list(script())[2:],
                             help="Run the earlier cues at rehearsal speed and capture from this cue")
    speech = commands.add_parser("narrate")
    speech.add_argument("speaker", type=Path)
    speech.add_argument("work", type=Path)
    args = parser.parse_args()
    work = args.work.resolve()
    work.mkdir(parents=True, exist_ok=True)
    if args.command == "narrate":
        narrate(args.speaker.resolve(), work / "wavs")
    else:
        run(work, args.setup.resolve(), args.display, args.command == "rehearse", args.from_cue)


if __name__ == "__main__":
    main()
