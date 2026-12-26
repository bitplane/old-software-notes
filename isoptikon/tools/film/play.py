#!/usr/bin/env python3
"""Play the planned drawing with one timing cue per narration line."""
import argparse
from contextlib import contextmanager
from pathlib import Path
import runpy
import time
import wave

ROOT = Path(__file__).resolve().parent.parent
ACT = runpy.run_path(str(ROOT / "scripts/actions.py"))
G = ACT["drag"].__globals__
G["PACED"] = True

def call(name, *args):
    return ACT[name](*args)

def cue(name, *args):
    return lambda: call(name, *args)

def drag(start, end):
    return cue("drag", start, end)

def trace(coords, seconds=.9):
    return cue("trace", coords, seconds)

def arc(center, start, end):
    return cue("arc", center, start, end)

def box(start, end, text):
    return cue("typed_box", start, end, text)

def chain(*functions):
    def perform():
        for function in functions:
            function()
    return perform

def tool(name):
    return cue("tool", name)

def pen(which, color):
    return cue("palette", which, color)

def shade(color):
    return pen("line", color)

def mark(name):
    print(f"MARK\t{name}\t{time.monotonic() - START:.3f}", flush=True)

def shot(name):
    return lambda: call("still", ROOT / "shots" / f"{RUN}-{name}.png")

P, L, M, H = (ACT[key] for key in ("PIVOT", "LOW", "MID", "HIGH"))
CORNER_NE, CORNER_NW = (5.5, 3.5), (-5.5, 3.5)
CORNER_SE, CORNER_SW = (5.5, -3.5), (-5.5, -3.5)

def hole(coords):
    return drag(coords, (coords[0] + .3, coords[1]))

def finish_text():
    call("clear")
    call("palette", "text", "black")
    call("font", 16)
    call("click", 21, 116)
    call("typed_box", (-6.05, 2.88), (-1.25, 1.5), "TREADLE GUARD")
    call("font", 12)

def remove_mid():
    call("tool", "arrow")
    call("at", (2.275, .675))
    call("press", "Delete")
    call("clear")

def save_scene():
    mark("save-dialog-start")
    call("save", f"{ARGS.name}.iso", lambda: mark("save-dialog-visible"))
    mark("save-dialog-end")
    shot("finished")()

def circle_data():
    call("measure_circle")
    if not call("window_exists", "^Object data", 0.8):
        raise RuntimeError("Object data did not open")
    shot("data")()

CUES = {
    "a01": [],
    "a02": [(0.16, cue("setup_first"))],
    "a03": [(0.00, cue("setup_origin")), (0.52, trace((0, 0), .8)),
            (0.69, cue("toggle_axes")), (0.86, cue("matching_off"))],
    "a04": [(0.00, chain(cue("clear"), shade("navy"), pen("fill", "none"), cue("width", 2))),
            (0.52, cue("outline"))],
    "a05": [(0.08, tool("circle")), (.36, hole(CORNER_NW)), (.70, hole(CORNER_NE))],
    "a06": [(0.08, hole(CORNER_SE)), (.38, hole(CORNER_SW)),
            (.68, cue("clear_pivot")), (.91, shot("plate"))],
    "b01": [(0.04, tool("circle")), (.28, drag(P, (-2.7, .4))),
            (.65, trace((-.55, .4), 1.5))],
    "b02": [(0.06, tool("segment")), (.43, trace(P, .9)), (.62, drag(P, L))],
    "b03": [(0.10, trace(P, 1.3)), (.53, drag(P, M)), (.83, trace(M, .9))],
    "b04": [(0.05, trace(P, 1.2)), (.46, drag(P, H)), (.84, shot("positions"))],
    "b05": [(0.00, tool("circle")), (.12, cue("pin", L)), (.38, cue("pin", M)),
            (.67, cue("pin", H))],
    "b06": [(0.00, chain(cue("clear"), shade("red"))), (.24, tool("through")),
            (.72, trace(L, 1.6))],
    "b07": [(0.09, drag(L, M)), (.55, drag((.5, 2), H)), (.87, shot("circle"))],
    "b08": [(0.03, circle_data), (.76, cue("press", "Escape"))],
    "b09": [(0.00, cue("remove_circle")), (.30, cue("clear_pivot")),
            (.48, tool("arc")), (.68, arc(P, L, H)), (.91, shot("sweep"))],
    "c01": [(0.08, trace(L, 1.1)), (.32, trace((1.8, -1.15), 1.2)),
            (.56, trace(M, 1.2)), (.83, cue("finish_lines"))],
    "c02": [(0.05, tool("arc")), (.37, arc(P, (.6, -2.3), (.6, 3.1))),
            (.78, trace((1.5, .4), 1.15))],
    "c03": [(0.11, trace(P, 1.2)), (.33, arc(P, (1.4, -2.9), (1.4, 3.7))),
            (.79, trace((2.5, .4), 1.05))],
    "c04": [(0.08, trace(H, 1.0)), (.23, tool("half")), (.52, drag((.6, 3.1), (1.4, 3.7))),
            (.83, trace((.7, 3.8), 1.1))],
    "c05": [(0.02, trace(L, 1.0)), (.37, drag((1.4, -2.9), (.6, -2.3))),
            (.75, chain(cue("clear"), shot("slot")))],
    "c06": [(0.06, remove_mid), (.64, cue("start_dims"))],
    "d01": [(0.18, drag((1.5, .4), (2.5, .4))),
            (.58, trace((1.5, .4), 1.3)), (.83, trace((2.5, .4), 1.05))],
    "d02": [(0.04, drag((1.40, .3), (1.60, .5))),
            (.18, drag((2.40, .3), (2.60, .5))),
            (.37, chain(cue("clear"), pen("text", "brick"), cue("font", 26), cue("click", 21, 116))),
            (.72, box((2.73, 0.95), (6.12, -1.075), "10 mm"))],
    "d03": [(0.06, trace((2.64, .37), 1.4)), (.44, finish_text)],
    "d04": [(0.02, trace((6.4, 4.44), 1.3)), (.28, trace(CORNER_NE, 1.0)),
            (.52, trace(P, 1.1)), (.78, trace(L, 1.15))],
    "d05": [(0.01, save_scene), (.49, trace((2.55, .4), 1.2)),
            (.79, trace(H, 1.05)), (.96, cue("move", 705, 509))],
}

def wait_until(target):
    while (remaining := target - time.monotonic()) > 0:
        call("require_app")
        time.sleep(min(remaining, 1.0))

@contextmanager
def timed(chapter, ident):
    start = time.monotonic()
    print(f"START\t{ident}\t{start - START:.3f}\t{chapter}", flush=True)
    yield start
    print(f"END\t{ident}\t{time.monotonic() - START:.3f}", flush=True)

def wav_length(name):
    with wave.open(str(ROOT / "work" / "wavs" / f"{name}.wav")) as wav:
        return wav.getnframes() / wav.getframerate()

def play():
    call("check_window")
    print("CLOCK\t" + str(START), flush=True)
    for line in (ROOT / "plan" / "script.txt").read_text().splitlines():
        if not line or line.startswith("#"):
            continue
        chapter, ident, words, extra = line.split("|", 3)
        period = 0.42 + float(extra)
        period += wav_length(ident) if ARGS.audio else (len(words.split()) * .41)
        with timed(chapter, ident) as start:
            for fraction, fn in CUES[ident]:
                wait_until(start + fraction * max(period - 1.5, 0))
                call("require_app")
                fn()
            wait_until(start + period)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("name", help="drawing name without the .iso extension")
    parser.add_argument("--audio", action="store_true")
    ARGS = parser.parse_args()
    RUN = "take" if ARGS.audio else "rehearse"
    START = time.monotonic()
    play()
