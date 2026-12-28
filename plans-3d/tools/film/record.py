#!/usr/bin/env python3
"""Record each chapter live from the Plans 3D window and save the film's drawings."""

import argparse
import json
import signal
import subprocess
from pathlib import Path
from time import monotonic, sleep

from controls import Plans
from cues import SCENES

BLOCK = [(654, 70), (688, 94), (760, 94), (760, 158)]
HIDE = [(654, 70), (702, 190), (825, 190), (845, 206)]
PAPER = [(185, 70), (195, 184), (340, 184), (326, 222)]
NEAR = (349, 820)
FAR = (1104, 503)


class Take:
    def __init__(self, ui, name, folder, scene):
        self.ui = ui
        self.name = name
        self.folder = folder
        self.scene = scene
        self.duration = SCENES[name][0]
        self.cuts = [(0, "app")]

    def at(self, seconds):
        sleep(max(0, self.start + seconds - monotonic()))

    def frame(self, crop):
        self.cuts.append((round(monotonic() - self.start, 3), crop))

    def shot(self, name):
        self.ui.screen().save(self.folder / f"{name}.png")

    def menu(self, points, crop):
        self.ui.move(*points[0])
        self.ui.xdo("mousedown", 3)
        try:
            # Only include the top of the screen while the menu covers the banner.
            sleep(.23)
            self.frame(crop)
            for point in points[1:]:
                self.ui.move(*point)
                sleep(.4)
            sleep(.82)
            self.frame("app")
            sleep(.17)
        finally:
            self.ui.xdo("mouseup", 3)
        sleep(.32)

    def record(self):
        self.folder.mkdir(exist_ok=True)
        raw = self.folder / self.name
        with raw.with_suffix(".log").open("w") as log:
            self.start = monotonic()
            capture = subprocess.Popen([
                "ffmpeg", "-hide_banner", "-loglevel", "warning", "-nostdin", "-y",
                "-f", "x11grab", "-draw_mouse", "0", "-framerate", "30",
                "-video_size", "1280x960", "-i", self.ui.display,
                "-an", "-c:v", "libx264rgb", "-preset", "ultrafast",
                "-crf", "0", "-threads", "3", str(raw.with_suffix(".mkv")),
            ], stdout=log, stderr=log)
            try:
                self.at(.6)
                self.scene(self)
                self.at(self.duration + .7)
            finally:
                if capture.poll() is None:
                    capture.send_signal(signal.SIGINT)
                capture.wait(timeout=15)
        if capture.returncode not in (0, 255):
            raise RuntimeError(f"Screen capture failed for {self.name}")
        raw.with_suffix(".json").write_text(json.dumps(self.cuts, indent=2) + "\n")
        print(f"Captured {self.name}", flush=True)


def sills(t):
    p = t.ui
    t.at(2.0)
    t.menu(BLOCK, "menu-3d")
    t.at(7.9)
    p.key("Escape")
    t.frame("block")
    for when, y, value in [(11.4, 330, "6"), (13.6, 349, "32"),
                           (16.0, 368, "6"), (22.0, 588, "2")]:
        t.at(when)
        p.click(670, y)
        p.clear()
        p.type(value)
    t.shot("sill-values")
    t.at(26.9)
    p.move(489, 686)
    t.at(28.0)
    p.click(489, 686)
    t.frame("app")
    p.move(340, 210)
    t.at(30.2)
    p.key("f")
    t.at(35)
    t.frame("command")
    p.key("Return")
    p.clear()
    p.type("Block3D 66,2,0 6,32,6", 228)
    t.at(46.4)
    p.key("Return")
    t.frame("app")
    t.at(48)
    p.key("f")
    t.at(51.2)
    p.move(224, 485)
    t.shot("sill-left")
    t.at(57.0)
    p.move(1118, 485)
    t.shot("sill-right")
    t.at(65.0)
    p.move(671, 485)
    t.at(73.5)
    p.move(985, 485)


def stringers(t):
    p = t.ui
    t.at(4.2)
    p.move(340, 205)
    t.frame("command")
    p.key("Return")
    p.clear()
    p.type("SetView3D 220 55 68", 260)
    t.at(14.5)
    p.key("Return")
    t.frame("app")
    t.at(15.7)
    p.key("f")
    t.at(22.1)
    p.command("Block3D 0,4,6 72,4,6", 186, .7)
    p.key("f")
    t.at(33.2)
    p.command("Block3D 0,28,6 72,4,6", 205, .7)
    t.at(42.6)
    p.move(641, 672)
    t.shot("stringers")


def deck(t):
    p = t.ui
    t.at(1.7)
    p.move(341, 206)
    t.frame("command")
    p.key("Return")
    p.clear()
    p.type("Block3D 0.25,0,12 8.5,36,2", 220)
    t.at(15)
    t.frame("app")
    p.key("Return")
    t.at(16.3)
    p.key("f")
    for board, when in enumerate([18.8, 26.5, 31.7, 36.8, 41.9, 47.0, 51.9], 1):
        t.at(when)
        p.command(f"Block3D {9*board}.25,0,12 8.5,36,2", 103, .42)
    t.at(55.7)
    p.move(615, 516)
    p.move(765, 464)
    p.move(937, 408)
    t.shot("deck")


def hidden_lines(t):
    p = t.ui
    t.at(1.2)
    p.move(722, 530)
    t.at(7.1)
    t.menu(HIDE, "menu-3d")
    t.at(19.3)
    t.shot("projection")
    p.move(754, 483)
    t.at(28.0)
    p.key("Tab")
    t.shot("tab-wire")
    t.at(35.5)
    p.key("Tab")
    t.shot("tab-flat")


def requester(p, filename, replace_name=False):
    if replace_name:
        # The Amiga file gadget can reopen with the previous name to the right of the caret.
        sleep(.85)
        p.click(344, 322)
        p.xdo("key", "--delay", 55, *["Delete"] * 22, *["BackSpace"] * 6)
    else:
        p.clear()
    p.type(f"Drawings:{filename}", 105)
    p.key("Return")
    sleep(.32)
    p.click(245, 358)


def paper(t):
    p = t.ui
    t.at(2.6)
    t.menu(PAPER, "menu-project")
    t.frame("paper")
    t.at(9.3)
    p.click(773, 612)
    t.at(13.4)
    p.click(637, 589)  # First activate the Type field, then advance it.
    p.click(637, 589)
    t.shot("eps-settings")
    t.at(16.7)
    p.click(545, 612)
    sleep(.7)
    t.frame("file")
    t.at(19.5)
    requester(p, "Footbridge.eps")
    t.frame("app")
    t.shot("exported-eps")
    t.at(37.1)
    p.move(*NEAR)
    t.at(40.0)
    p.move(614, 630)
    t.at(42.5)
    p.move(724, 495)
    p.move(914, 414)


def opener(t):
    p = t.ui
    t.cuts = [(0, "canvas")]
    t.at(2.0)
    p.move(*NEAR)
    t.at(5.0)
    p.move(*FAR)
    t.at(13.7)
    p.move(862, 405)
    t.at(20.7)
    p.move(557, 551)


def rexx(exchange, lines):
    temp = exchange / ".commands"
    if (exchange / "run.go").exists():
        raise RuntimeError("The previous Plans command file is still active")
    temp.write_text("\n".join(lines) + "\n")
    temp.replace(exchange / "run.go")
    deadline = monotonic() + 15
    while (exchange / "run.go").exists() and monotonic() < deadline:
        sleep(.25)
    if (exchange / "run.go").exists():
        raise RuntimeError("Plans did not finish the ARexx requests")
    log = (exchange / "run.log").read_text().splitlines()
    if len(log) != len(lines) or any(not line.startswith("0 ") for line in log):
        raise RuntimeError(f"Plans returned {log}")


def extra_exports(p, exchange):
    for extension in ("ai", "ps"):
        p.menu(PAPER)
        p.click(637, 589)
        p.screen().save(exchange.parent / f"{extension}-settings.png")
        p.click(545, 612)
        requester(p, f"Footbridge.{extension}", replace_name=True)
        sleep(1.5)
    p.move(1050, 847)
    rexx(exchange, ["SaveScreen Drawings:Footbridge.iff"])
    p.key("Tab")
    p.move(1050, 847)
    rexx(exchange, ["SaveScreen Drawings:Footbridge-wire.iff"])
    p.key("Tab")
    headers = {
        "Footbridge.eps": b"%!PS-Adobe-2.0 EPSF-2.0",
        "Footbridge.ai": b"%!PS-Adobe-2.0 EPSF-1.2",
        "Footbridge.ps": b"%!PS-Adobe-2.0\n",
        "Footbridge.iff": b"FORM",
        "Footbridge-wire.iff": b"FORM",
    }
    for name, header in headers.items():
        if not (exchange / name).read_bytes().startswith(header):
            raise RuntimeError(f"Unexpected Plans output format in {name}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path)
    parser.add_argument("display", type=int)
    parser.add_argument("--ready", action="store_true", help="startup notices already dismissed")
    parser.add_argument("--scenes", nargs="+", choices=SCENES)
    parser.add_argument("--exports", action="store_true", help="write the remaining formats after the selected scenes")
    args = parser.parse_args()
    ui = Plans(f":{args.display}")
    exchange = args.work / f"plans-film-{args.display}" / "exchange"
    folder = args.work / "takes"
    if not args.ready:
        ui.dismiss()
    for name, action in [
        ("02-sills", sills), ("03-stringers", stringers), ("04-deck", deck),
        ("05-hidden-lines", hidden_lines), ("06-paper", paper), ("01-bridge", opener),
    ]:
        if args.scenes is None or name in args.scenes:
            Take(ui, name, folder, action).record()
    if args.scenes is None or args.exports:
        extra_exports(ui, exchange)


if __name__ == "__main__":
    main()
