#!/usr/bin/env python3
"""Rehearse the label and capture speech-timed takes from a private Hatari display."""

import argparse
from contextlib import contextmanager
import json
import math
import os
from pathlib import Path
import subprocess
import sys
import threading
import time
import wave

FILM = Path(__file__).resolve().parents[1]
WORKSHOP = FILM.parents[3]
PALETTE = (435, 211)
TOOLS = {"rectangle": (419, 125), "round": (451, 125),
         "ellipse": (451, 157), "text": (451, 285)}
FPS = 30
LEAD = 0.30


def lines():
    return dict(line.strip().split(" | ", 1)
                for line in (FILM / "script.txt").read_text().splitlines() if line.strip())


def duration(path):
    with wave.open(str(path), "rb") as wav:
        return wav.getnframes() / wav.getframerate()


def narrate(folder):
    folder.mkdir(parents=True, exist_ok=True)
    # Same model and WAV synthesis as shared/voice/speak, loaded once for the batch.
    voice_dir = WORKSHOP / "shared/voice"
    sys.path.insert(0, str(voice_dir / "voicelib/python3.14/site-packages"))
    import onnxruntime
    from piper_tts.config import PiperConfig, SynthesisConfig
    from piper_tts.voice import ESPEAK_DATA_DIR, PiperVoice

    model = voice_dir / "engine/narrator.onnx"
    config = PiperConfig.from_dict(json.loads(model.with_suffix(".onnx.json").read_text()))
    options = onnxruntime.SessionOptions()
    options.intra_op_num_threads = 2
    voice = PiperVoice(config=config, espeak_data_dir=Path(ESPEAK_DATA_DIR),
                       download_dir=folder, session=onnxruntime.InferenceSession(
                           str(model), sess_options=options, providers=["CPUExecutionProvider"]))
    settings = SynthesisConfig(length_scale=1.21)
    for cue, speech in lines().items():
        path = folder / f"{cue}.wav"
        with wave.open(str(path), "wb") as wav:
            voice.synthesize_wav(speech, wav, syn_config=settings)
        print(f"{cue}: {duration(path):.2f}s", flush=True)


class Mouse:
    def __init__(self, display, rehearsal):
        self.env = dict(os.environ, DISPLAY=display)
        self.rehearsal = rehearsal
        self.position = (0, 0)

    def command(self, *args):
        subprocess.run(["xdotool", *map(str, args)], env=self.env, check=True)

    def pause(self, seconds):
        time.sleep(min(seconds, 0.5) if self.rehearsal else seconds)

    def align(self):
        # Short motion events reach the Atari input queue without clipping the
        # delta. Sweep the whole width and height before using fixed positions.
        self.command("mousemove", 639, 399)
        time.sleep(0.45)
        self.position = (639, 399)
        for point in [(0, 0), (639, 399), (0, 0), (330, 360)]:
            self.move(*point, 1.25)
            time.sleep(0.20)

    def move(self, x, y, seconds=0.58):
        x0, y0 = self.position
        steps = max(1, round(seconds * (12 if self.rehearsal else 32)))
        start = time.monotonic()
        for i in range(1, steps + 1):
            u = i / steps
            ease = u * u * (3 - 2 * u)
            self.command("mousemove", round(x0 + (x - x0) * ease),
                         round(y0 + (y - y0) * ease))
            time.sleep(max(0, start + seconds * i / steps - time.monotonic()))
        self.position = (x, y)

    def click(self, button=1):
        # GEM must see both button states across Atari input polls.
        self.pause(0.10)
        self.command("mousedown", button, "sleep", "0.09", "mouseup", button)
        self.pause(0.18)

    def choose(self, x, y, item_x, item_y):
        # Enter the menu from below its own heading so no neighboring menu opens.
        self.move(x, 20)
        self.move(x, y, 0.23)
        self.pause(0.45)
        self.move(item_x, item_y, 0.55)
        self.click()
        self.pause(0.36)

    def grid(self):
        self.choose(135, 8, 153, 107)

    def font12(self):
        self.choose(350, 8, 351, 186)

    def font24(self):
        self.choose(350, 8, 400, 170)

    def bold(self):
        self.choose(350, 8, 359, 43)

    def tool(self, name):
        self.move(*PALETTE)
        self.click(3)
        self.pause(0.45)
        self.move(*TOOLS[name])
        self.click()

    def drag(self, start, end, seconds=1.30):
        self.move(*start)
        self.command("mousedown", 1)
        self.pause(0.12)
        self.move(*end, seconds)
        self.pause(0.12)
        self.command("mouseup", 1)
        self.pause(0.26)

    def confirm(self):
        self.click(3)
        self.pause(0.35)

    def shape(self, tool, start, end):
        self.tool(tool)
        self.drag(start, end, 0.94)
        self.confirm()

    def type_line(self, speech):
        self.command("type", "--delay", 145, speech)
        self.pause(0.30)

    def write(self, left, right, speech):
        self.shape("text", left, right)
        self.type_line(speech)
        self.confirm()

    def styles(self):
        self.choose(460, 8, 460, 27)
        self.pause(0.65)
        self.move(326, 141, 0.82)

    def save(self):
        self.choose(87, 8, 96, 74)
        self.pause(0.62)
        self.command("type", "--delay", 275, "EGGLABEL")
        self.pause(0.40)

    def save_ok(self):
        self.move(219, 360)
        self.click()
        self.pause(0.60)

    def load(self):
        self.choose(87, 8, 105, 26)
        self.pause(0.50)
        self.move(271, 240, 0.72)
        self.click()
        self.pause(0.64)

    def reopen(self):
        self.move(270, 213)
        self.click()
        self.pause(0.66)
        self.move(219, 360, 0.78)
        self.click()
        self.pause(1.0)


def choreography(m):
    return {
        "01a": [(0.05, m.move, 152, 276, 0.85), (0.69, m.move, 213, 148, 1.1)],
        "01b": [(0.10, m.move, 405, 251, 1.2), (0.71, m.move, 587, 340, 1.05)],
        "01c": [],
        "02a": [(0.16, m.grid)],
        "02b": [(0.11, m.font12)],
        "02c": [(0.10, m.move, 110, 88, 0.9), (0.57, m.move, 565, 316, 1.15)],
        "02d": [(0.09, m.tool, "round")],
        "02e": [(0.07, m.drag, (110, 88), (565, 316), 2.0), (0.75, m.confirm)],
        "02f": [(0.02, m.shape, "rectangle", (306, 239), (540, 285))],
        "03a": [(0.02, m.tool, "text"), (0.53, m.drag, (306, 157), (548, 191), 1.14)],
        "03b": [(0.09, m.confirm), (0.33, m.type_line, "PLEASE RETURN CARTON"), (0.76, m.confirm)],
        "03c": [(0.04, m.write, (145, 269), (257, 298), "ONE DOZEN")],
        "03d": [(0.03, m.write, (306, 215), (472, 238), "PACKED ON")],
        "04a": [(0.06, m.write, (306, 116), (540, 165), "FARM EGGS")],
        "04b": [(0.23, m.font24)],
        "04c": [(0.07, m.bold), (0.66, m.move, 482, 174, 0.6)],
        "05a": [(0.18, m.tool, "ellipse"), (0.68, m.move, 154, 185, 0.85)],
        "05b": [(0.06, m.drag, (154, 185), (175, 219), 1.3), (0.73, m.confirm)],
        "05c": [(0.03, m.shape, "ellipse", (199, 169), (222, 208))],
        "05d": [(0.03, m.shape, "ellipse", (244, 185), (265, 219))],
        "06a": [(0.01, m.shape, "round", (127, 200), (271, 253))],
        "06b": [(0.18, m.styles)],
        "06c": [(0.05, m.click), (0.72, m.move, 192, 216, 0.8)],
        "06d": [(0.06, m.move, 187, 151, 0.7), (0.63, m.move, 287, 250, 0.9)],
        "07a": [(0.03, m.save), (0.79, m.save_ok)],
        "07b": [(0.26, m.load)],
        "07c": [(0.04, m.reopen), (0.74, m.move, 587, 340, 0.65)],
        "08a": [(0.09, m.move, 422, 264, 0.9), (0.54, m.move, 550, 316, 1.0)],
        "08b": [(0.12, m.move, 587, 340, 1.05)],
    }


def wait_until(when):
    time.sleep(max(0, when - time.monotonic()))


def still(display, path):
    subprocess.run(["import", "-display", display, "-window", "root",
                    "-crop", "640x400+0+0", path], check=True)


@contextmanager
def capture(display, work, stem):
    with (work / f"{stem}.log").open("w") as log:
        command = [
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "warning",
            "-stats_period", "0.1", "-progress", "pipe:1", "-f", "x11grab",
            "-framerate", str(FPS), "-probesize", "262144", "-video_size", "640x400",
            "-draw_mouse", "0", "-i", f"{display}+0,0",
            "-c:v", "libx264rgb", "-threads", "2", "-preset", "ultrafast",
            "-tune", "zerolatency", "-crf", "0", work / f"{stem}.mkv",
        ]
        ff = subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                              stderr=log, text=True)
        try:
            while line := ff.stdout.readline():
                if line.startswith("out_time_us="):
                    value = line.strip().split("=", 1)[1]
                    if value != "N/A":
                        clock = time.monotonic() - int(value) / 1_000_000
                        break
            else:
                raise RuntimeError(f"Capture did not start. See {log.name}")
            # Drain progress messages for the full take.
            def drain():
                for _ in ff.stdout:
                    pass

            threading.Thread(target=drain, daemon=True).start()
            yield clock
        finally:
            if ff.poll() is None:
                ff.stdin.write("q\n")
                ff.stdin.flush()
                ff.wait(timeout=12)
            if ff.returncode:
                raise RuntimeError(f"Capture failed. See {log.name}")


def play(args):
    args.work.mkdir(parents=True, exist_ok=True)
    m = Mouse(args.display, args.rehearse)
    m.align()
    actions = choreography(m)
    ordered = list(lines())
    selected = ordered[3:] + ordered[:3]
    if args.part == "body":
        selected = ordered[3:]
    elif args.part == "opening":
        selected = ordered[:3]
        m.load()
        m.reopen()
        m.move(587, 340)
        time.sleep(1.0)
    if args.from_cue:
        selected = selected[selected.index(args.from_cue):]
    if args.to_cue:
        selected = selected[:selected.index(args.to_cue) + 1]
    if args.rehearse:
        for cue in selected:
            for _, action, *params in actions[cue]:
                action(*params)
            time.sleep(0.6)
            still(args.display, args.work / f"{cue}.png")
            print(cue, flush=True)
        return

    for part in ("body", "opening"):
        cues = [cue for cue in selected if (cue.startswith("01")) == (part == "opening")]
        if not cues:
            continue
        # The opening is shot after the saved drawing is back on the screen.
        if part == "opening":
            m.move(587, 340)
        with capture(args.display, args.work, part) as clock:
            start = math.ceil((time.monotonic() - clock + 0.60) * FPS) / FPS + clock
            with (args.work / f"{part}.tsv").open("w") as timing:
                for cue in cues:
                    read = duration(args.voices / f"{cue}.wav")
                    tail = 3.6 if cue == "08b" else 0.65
                    if cue in {"02c", "03b", "03c", "03d", "07c"}:
                        tail = 1.65
                    if cue == "03d":
                        tail = 2.2
                    frames = math.ceil((LEAD + read + tail) * FPS)
                    end = start + frames / FPS
                    print(f"{cue}\t{round((start - clock) * FPS)}\t{frames}",
                          file=timing, flush=True)
                    wait_until(start)
                    for at, action, *params in actions[cue]:
                        wait_until(start + LEAD + at * read)
                        action(*params)
                    if cue == "07c":
                        still(args.display, args.work / "egglabel.png")
                    if time.monotonic() > end:
                        raise RuntimeError(f"Actions ran long during {cue}")
                    wait_until(end)
                    print(cue, flush=True)
                    start = end
            time.sleep(0.40)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--voices", type=Path, required=True)
    parser.add_argument("--narrate", action="store_true")
    parser.add_argument("--display")
    parser.add_argument("--work", type=Path)
    parser.add_argument("--rehearse", action="store_true")
    parser.add_argument("--part", choices=["both", "body", "opening"], default="both")
    parser.add_argument("--from-cue")
    parser.add_argument("--to-cue")
    args = parser.parse_args()
    if args.narrate:
        narrate(args.voices)
    else:
        if not args.display or not args.work:
            parser.error("--display and --work are required for capture")
        play(args)


if __name__ == "__main__":
    main()
