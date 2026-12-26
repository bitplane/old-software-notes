#!/usr/bin/env python3
"""Export both picture formats and check them in Isoptikon."""
import argparse
from pathlib import Path
import runpy
import time

ROOT = Path(__file__).resolve().parent.parent
A = runpy.run_path(str(ROOT / "scripts/actions.py"))
G = A["drag"].__globals__
OUT = A["OUT"]
NAME = "Treadle Guard"

def call(name, *args, **kwargs):
    return A[name](*args, **kwargs)

def discard_changes():
    if call("window_exists", "^Isoptikon$", 0.7):
        call("press", "n")

def dialog_path(name):
    call("press", "End", "shift+Home")
    call("type_text", "C:\\film-out\\" + name)
    call("press", "Return")

def open_drawing():
    call("press", "ctrl+o")
    discard_changes()
    if not call("window_exists", "^Open"):
        raise RuntimeError("Open dialog missing")
    dialog_path(NAME + ".iso")
    if not call("window_exists", "Treadle Guard.iso - Isoptikon"):
        raise RuntimeError("The original drawing did not reopen")
    time.sleep(.4)

def export_origin():
    left, top, w, h = 9, 132, 700, 390
    for shift in (0, 22, -12, 12, -8):
        if shift:
            call("x", "mousemove", 725, 320, "mousedown", 1, "sleep", .15,
                 "mousemove", 725, 320 + shift, "sleep", .20, "mouseup", 1)
            time.sleep(.35)
        pixels = call("run", "import", "-window", "root", "-crop",
                      f"{w}x{h}+{left}+{top}", "-depth", "8", "rgb:-", capture_output=True).stdout
        for j in range(h):
            row = pixels[3*j*w:3*(j+1)*w]
            points = [i for i in range(w) if row[3*i] < 30 and row[3*i+1] < 30
                      and 70 < row[3*i+2] < 175]
            if len(points) >= 510:
                x = left + (points[0]+points[-1]+1)//2
                y = top + j + 181
                if 323 <= y <= 338:
                    G["ORIGIN"] = (x, y)
                    print(f"Export origin {x}, {y}", flush=True)
                    return
                break
    raise RuntimeError("Could not fit the export frame inside the canvas")

def export(extension, row, name=None):
    call("clear")
    export_origin()
    call("menu", "Drawing", row)
    call("drag", (-6.70, 4.70), (6.70, -4.70))
    save_picture(extension, name)

def save_picture(extension, name=None):
    call("menu", "Drawing", 364)
    if not call("window_exists", "^Save As"):
        raise RuntimeError("Export dialog missing")
    name = (name or NAME) + "." + extension
    dialog_path(name)
    path = OUT / name
    for _ in range(20):
        call("require_app")
        if path.exists() and path.stat().st_size:
            return
        time.sleep(.15)
    raise RuntimeError(f"No {extension} export")

def import_picture(extension):
    call("menu", "Drawing", 348)
    if not call("window_exists", "^Open"):
        raise RuntimeError("Import Picture dialog missing")
    dialog_path(NAME + "." + extension)
    time.sleep(.65)
    call("tool", "arrow")
    x1, y1, x2, y2 = (200, 300, 335, 340) if extension == "emf" else (470, 450, 195, 218)
    call("click", x1, y1)
    time.sleep(.65)
    call("x", "mousedown", 1, "sleep", .15, "mousemove", x2, y2, "sleep", .35, "mouseup", 1)
    call("clear")
    call("still", ROOT / "shots" / f"reopened-{extension}.png")
    scratch = "Imported " + extension.upper() + " Check.iso"
    if not (OUT / scratch).exists():
        call("save", scratch)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("stage", choices=["emf", "bmp", "import-emf", "import-bmp", "reopen", "candidates"])
    parser.add_argument("--origin", type=int, nargs=2, default=(355, 329))
    args = parser.parse_args()
    G["ORIGIN"] = tuple(args.origin)
    call("check_window")
    if args.stage.startswith("import-"):
        import_picture(args.stage.split("-")[1])
        return
    if not call("window_exists", "Treadle Guard.iso - Isoptikon", 0.10):
        open_drawing()
    if args.stage in {"emf", "bmp"}:
        export(args.stage, {"emf": 331, "bmp": 314}[args.stage])
    elif args.stage == "candidates":
        export("emf", 331, "Candidate 1")
        for n in range(2, 9):
            save_picture("emf", f"Candidate {n}")
    else:
        call("still", ROOT / "shots" / "reopened-iso.png")


if __name__ == "__main__":
    main()
