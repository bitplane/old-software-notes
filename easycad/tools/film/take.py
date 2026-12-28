#!/usr/bin/env python3
"""Rehearse or record the gasket drawing in a fresh EasyCAD 4.50 guest."""
import argparse
from dataclasses import dataclass
import json
import os
from pathlib import Path
import signal
import subprocess
import time
import wave

from drive import Guest, HERE


@dataclass
class Beat:
    name: str
    text: str
    actions: tuple
    tail: float = 1.0


def beat(name, text, *actions, tail=1.0):
    return Beat(name, text, actions, tail)


# Each action is offset in seconds from the start of its spoken paragraph.
BEATS = [
    beat("intro", "This is EasyCAD, version four point five, for Windows three point one, from nineteen ninety-six. I'll start with a clean sheet.",
         (.2, "move", 150, 27)),
    beat("polygon", "Under Draw, go to Paths and Polys, then Polygon. That will join the last point back to the first for me.",
         (.25, "click", 150, 27), (2.0, "click", 290, 154),
         (3.3, "move", 345, 154), (4.3, "click", 345, 190)),
    beat("bottom", "The blank is eight inches wide and six high. I start half an inch in along the bottom. Across to seven and a half, then up half an inch as I reach the right side.",
         (4.9, "entry", ".5,0"), (7.1, "entry", "7.5,0"), (10.6, "entry", "8,.5")),
    beat("corners", "On up the side, over the next corner, and back along the top. Two points for each corner give me the same little forty-five degree cut.",
         (.55, "entry", "8,5.5"), (2.45, "entry", "7.5,6"), (4.6, "entry", ".5,6"),
         (6.6, "entry", "0,5.5"), (8.7, "entry", "0,.5")),
    beat("outline", "Enter closes the last cut. Zoom Window brings up the outline and leaves me room for the sizes I'll add later.",
         (.6, "entry", ""), (2.1, "entry", "ZWIN"), (3.9, "entry", "-2.25,-2"),
         (5.65, "entry", "10.25,8.3")),
    beat("ellipse", "For the opening, choose Ellipses, then Center and Axis Points. I'll use the same origin I used for the blank.",
         (.3, "click", 150, 27), (1.8, "click", 290, 136), (2.8, "click", 345, 136)),
    beat("axes", "Four over and three up puts the center in the middle. The long end is two and a half inches to the right. The short end is an inch and a half above the center.",
         (1.6, "entry", "4,3"), (5.0, "entry", "6.5,3"), (9.0, "entry", "4,4.5")),
    beat("oval", "There's the whole oval. Five inches wide and three high.",
         (.1, "move", 420, 250), (2.6, "move", 319, 191)),
    beat("circle", "The stud hole is half an inch across. Under Circles, pick Diameter and Center. EasyCAD asks for the diameter first.",
         (.15, "click", 150, 27), (2.8, "click", 290, 100),
         (3.8, "move", 345, 100), (4.3, "click", 390, 118), (6.0, "entry", ".5")),
    beat("seed", "The center is an inch from the left and an inch up. That's the one hole I'll draw by hand. Enter finishes the circle command.",
         (1.5, "entry", "1,1"), (5.8, "entry", ""), (7.1, "move", 221, 342)),
    beat("array", "On the Copy menu, pick Rectangular Array. Choose Each so I can give it just that little circle.",
         (.2, "click", 241, 27), (1.9, "click", 301, 143), (4.4, "click", 188, 213)),
    beat("pick", "I click the rim, then right click to finish picking. The circle goes gray when it's selected. Click Do It.",
         (.55, "pick", 208, 331), (2.55, "right"), (6.1, "click", 217, 267)),
    beat("rows", "Two columns and two rows, counting the one I drew. Give it the first center, then the center across the far diagonal.",
         (1.0, "entry", "2"), (2.3, "entry", "2"), (5.0, "entry", "1,1"),
         (7.4, "entry", "7,5")),
    beat("spacing", "That puts the other holes six inches over and four inches up. Those are the two spacings I'll check against the cover.",
         (.15, "move", 450, 331), (3.1, "move", 450, 170)),
    beat("style", "The four circles, the oval and the rim give me six closed outlines. I want to see the sheet that stays. I'll pick cyan and set up an entity style for the hatch.",
         (6.8, "click", 10, 302), (8.6, "move", 560, 230), (9.55, "click", 623, 230),
         (11.1, "click", 480, 231)),
    beat("fill", "Give the style a name. Keep Outline On, and turn Fill On. In the fill list, pick the open diagonal pattern.",
         (.5, "type", "Gasket Hatch"), (3.6, "click", 255, 177), (5.8, "click", 531, 147),
         (7.6, "click", 485, 290), (7.95, "relative", 0, 20)),
    beat("pen", "I'll set the outline to two pixels so it stands clear of the hatch. Accept the new style, then use it for the next entity.",
         (.5, "click", 173, 238), (1.5, "key", "Tab"), (2.1, "replace", "2"),
         (3.1, "move", 130, 238), (4.2, "move", 130, 374), (5.6, "click", 242, 374), (7.2, "click", 480, 168)),
    beat("multipoly", "Under Draw, pick MultiPoly. Select All, then Do It. EasyCAD treats the five inner outlines as holes in the sheet.",
         (.2, "click", 150, 27), (1.7, "click", 174, 298), (3.6, "click", 452, 213),
         (5.4, "click", 217, 267), tail=1.75),
    beat("cutouts", "You can see where the punch and the knife go. The hatch runs right up to the rim of each hole.",
         (.3, "move", 194, 169), (2.6, "move", 420, 251)),
    beat("notes", "The sizes go on a layer of their own. I'll go back to a plain white line, open Layers and make a new one called Notes.",
         (2.6, "entry", "SETSTYLE", "Solid Line", "COLOR", "15"),
         (6.7, "click", 623, 190), (8.25, "click", 473, 244), (9.2, "entry", "Notes")),
    beat("dimstyle", "Set Notes current. In Dimension Style I'll make a shop style with bigger type and two decimal places.",
         (.15, "click", 473, 211), (1.4, "click", 473, 153),
         (2.65, "click", 622, 250), (4.1, "click", 426, 232),
         (5.0, "type", "Shop"), (5.7, "key", *(["Tab"] * 7)),
         (6.7, "replace", ".33"), (7.65, "key", "Tab", "Tab", "Tab"),
         (8.35, "replace", "2"), (9.45, "relative", 65, 0),
         (10.0, "click", 531, 123), (11.2, "click", 424, 170)),
    beat("width", "Under Draw, Dimensions, choose Horizontal. Give it the two ends of the sheet, then a point below to set the line out of the way. Eight inches.",
         (.2, "click", 150, 27), (1.6, "click", 290, 244), (2.6, "click", 350, 244),
         (4.35, "entry", "0,.5"), (5.7, "entry", "8,.5"), (8.05, "entry", "4,-.83"),
         (9.1, "key", "Escape")),
    beat("height", "A vertical dimension outside the right edge gives me the overall height. Six inches, from the bottom to the top.",
         (.35, "entry", "DIMV"), (1.8, "entry", "7.5,0"), (3.0, "entry", "7.5,6"),
         (4.75, "entry", "9.12,3"), (5.85, "key", "Escape"), (6.3, "move", 544, 251)),
    beat("stud_width", "Up top I'll give it the two stud centers instead. Six inches across, center to center.",
         (.35, "entry", "DIMH"), (1.55, "entry", "1,5"), (2.65, "entry", "7,5"),
         (4.4, "entry", "4,6.72"), (5.45, "key", "Escape")),
    beat("stud_height", "Same idea up the left side. Four inches between the studs. That puts the stud sizes opposite the overall sizes.",
         (.35, "entry", "DIMV"), (1.4, "entry", "1,1"), (2.5, "entry", "1,5"),
         (4.35, "entry", "-1.2,3"), (5.45, "key", "Escape"), (6.3, "move", 131, 249)),
    beat("title", "Now a name across the top. Type the words in the text box, then give EasyCAD the point where the lettering should start.",
         (.25, "entry", "TSPECH", ".38", "TEXT"), (3.3, "entry", "CISTERN CLEANOUT GASKET"),
         (7.8, "entry", "0,7.5"), (8.9, "key", "Escape")),
    beat("oval_label", "I'll letter the oval size right inside the opening. A little smaller, in yellow, so I can find it quickly.",
         (.2, "entry", "TSPECH", ".28", "COLOR", "4", "TEXT"),
         (4.9, "entry", "5.00 x 3.00 OVAL"), (7.0, "entry", "2.68,2.83"), (8.25, "key", "Escape")),
    beat("shop_note", "Down below go the half-inch holes, the half-inch corner cuts and a word about inches. I'd check those marks with the cover laid right over the blank.",
         (.15, "entry", "COLOR", "15", "TEXT"),
         (3.2, "entry", "4 HOLES, 0.50 DIA.   CORNERS 0.50 x 45 DEG   INCHES"),
         (9.25, "entry", "0,-1.6"), (10.8, "key", "Escape")),
    beat("hide", "Make Standard the current layer again. Hide Notes for a minute, and there's the gasket by itself.",
         (.3, "entry", "SETLAYER", "Standard"), (3.9, "entry", "HIDE", "Notes"),
         (6.8, "move", 491, 370)),
    beat("show", "Four little holes, the big oval and four clipped corners. Show Notes again, and the same piece carries the sizes for the bench.",
         (.15, "move", 439, 330), (2.05, "move", 319, 265), (3.95, "move", 460, 365),
         (6.05, "entry", "SHOW", "Notes")),
    beat("save", "I'll use File, Save As. The type is EasyCAD Drawing. Call it Gasket.",
         (.2, "click", 20, 27), (1.9, "click", 56, 100), (5.1, "entry", "GASKET.ECW")),
    beat("new", "Start a fresh sheet, then open the saved drawing.",
         (.4, "click", 20, 27), (1.6, "click", 39, 47),
         (3.1, "click", 20, 27), (4.3, "click", 41, 65), (5.3, "entry", "GASKET.ECW")),
    beat("readback", "The hatch, the lettering and all four sizes came back. There's enough here to lay out a new gasket and try it on the cover.",
         (.4, "move", 318, 260), (2.1, "move", 134, 255), (4.2, "move", 503, 311),
         (7.0, "move", 574, 434), tail=2.3),
    beat("opening", "The cleanout cover on the cistern is sound. The gasket has split. I've got the cover on the bench, and the four studs are staying where they are. I'll draw the replacement from the sizes off the cover.",
         (.45, "move", 158, 161), (3.2, "move", 319, 218), (6.2, "move", 198, 171),
         (8.8, "move", 439, 171), (11.4, "move", 439, 331), (13.0, "move", 198, 331)),
]


def speak(workshop, output):
    output.mkdir(exist_ok=True)
    for item in BEATS:
        dest = output / f"{item.name}.wav"
        if not dest.exists() or dest.stat().st_size <= 44:
            speech = item.text.replace("EasyCAD", "Easy cad")
            subprocess.run([workshop / "shared/voice/speak", dest, speech, "1.08"], check=True)


def act(guest, operation, *args):
    if operation == "pick":
        guest.click(*args, pick=True)
    elif operation == "right":
        guest.click(button=3)
    elif operation == "type":
        guest.desk("type", "--clearmodifiers", "--delay", "85", "--", args[0])
    else:
        getattr(guest, operation)(*args)


def wait_until(t):
    time.sleep(max(0, t - time.monotonic()))


def perform(output, rehearse, begin_at, tempo):
    guest = Guest()
    guest.grab()
    if begin_at == "intro":
        guest.key("alt+space")
        guest.key("x")
    output.mkdir(exist_ok=True)
    capture = None
    log = {}
    if not rehearse:
        capture = subprocess.Popen([
            "ffmpeg", "-hide_banner", "-loglevel", "warning", "-nostats", "-stats_period", "20", "-y",
            "-f", "x11grab", "-framerate", "30", "-draw_mouse", "0",
            "-video_size", "640x480", "-analyzeduration", "0", "-probesize", "32", "-i", os.environ["DISPLAY"] + "+0,0",
            "-c:v", "libx264rgb", "-preset", "ultrafast", "-crf", "0", "-threads", "2",
            "-progress", "pipe:1", str(output / "take.mkv"),
        ], stdout=subprocess.PIPE, text=True)
        capture_frame = 0
        for line in capture.stdout:
            if line.startswith("frame="):
                capture_frame = int(line.split("=")[1])
            if line.startswith("progress=") and capture_frame:
                break
        else:
            raise RuntimeError("No capture frames received")
    zero = time.monotonic()
    if capture:
        (output / "capture-origin.txt").write_text(f"{(capture_frame - 1) / 30:.6f}\n")
    started = False
    try:
        for item in BEATS:
            if item.name == begin_at:
                started = True
            if not started:
                continue
            print(item.name, flush=True)
            start = time.monotonic()
            for offset, operation, *args in item.actions:
                if not rehearse:
                    wait_until(start + (.30 + offset) / tempo)
                act(guest, operation, *args)
            if not rehearse:
                with wave.open(str(output / "voice" / (item.name + ".wav"))) as voice:
                    spoken = voice.getnframes() / voice.getframerate()
                wait_until(start + (.30 + spoken + item.tail) / tempo)
            else:
                time.sleep(.22)
            guest.frame().save(output / (item.name + ".png"))
            log[item.name] = [start - zero, time.monotonic() - zero]
            (output / "timeline.json").write_text(json.dumps(log, indent=2) + "\n")
    except Exception:
        guest.frame().save(output / "interrupted.png")
        raise
    finally:
        if capture:
            capture.send_signal(signal.SIGINT)
            capture.communicate(timeout=15)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["voice", "rehearse", "record"])
    parser.add_argument("output", type=Path)
    parser.add_argument("--workshop", type=Path, default=HERE.parent.parent / "oldcad-data")
    parser.add_argument("--tempo", type=float, default=1.0)
    parser.add_argument("--from", dest="begin_at", default="intro")
    args = parser.parse_args()
    if args.mode == "voice":
        speak(args.workshop, args.output)
    else:
        perform(args.output, args.mode == "rehearse", args.begin_at, args.tempo)
