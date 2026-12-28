"""Reopen the two filmed FLX files in a fresh FelixCAD session and capture proof."""
from pathlib import Path
import subprocess

from controls import entry, frame, pause, point
from take import COVER, HANDHOLD, close_drawing, open_named


def require_open(path):
    windows = subprocess.check_output(["wmctrl", "-l"], text=True)
    if f"[{path} | 0]" not in windows:
        raise RuntimeError(f"FelixCAD did not open {path}")


def proofs(output):
    output.mkdir(parents=True, exist_ok=True)
    open_named(COVER)
    require_open(COVER)
    point(240, 758)
    entry("REDRAW")
    pause(0.4)
    frame(output / "trough-cover.png")
    close_drawing()

    open_named(HANDHOLD)
    require_open(HANDHOLD)
    entry("ZOOMWIN", "-85,-42", "85,42")
    point(240, 758)
    entry("REDRAW")
    pause(0.4)
    frame(output / "trough-handhold.png")
    close_drawing()


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    proofs(parser.parse_args().output)
