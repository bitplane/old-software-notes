#!/usr/bin/env python3
"""Prepare the photographed Terrain drawing and its plots for the test corpus."""
import argparse
from pathlib import Path
import re
import shutil
import subprocess


def distribute_terrain(source, output):
    output.mkdir(parents=True, exist_ok=True)
    ter = (source / "LANE.TER").read_bytes()
    directory = b'C:\\FILM\\'
    if ter.count(directory) != 1:
        raise ValueError("Expected one Terrain save-directory field for the film guest.")
    (output / "LANE.TER").write_bytes(ter.replace(directory, b"\0" * len(directory)))
    shutil.copyfile(source / "LANE.TLT", output / "LANE.TLT")


def distribute_exports(source, output):
    files = source / "C" / "FILM"
    raw = (files / "LANE.PS").read_bytes()
    # The single path in the Windows driver output is the page's footer.
    # Use the font's natural advance for the shortened footer and its backing box.
    footer = (
        rb"[0-9]+ 47 77 171 255 255 255 1 OB\r\n"
        rb"77 171 [0-9]+ \(C:\\\\FILM\\\\LANE\.TER\) [0-9]+ SB"
    )
    replacement = (
        b"(LANE.TER) stringwidth pop abs 47 77 171 255 255 255 1 OB\r\n"
        b"77 171 (LANE.TER) dup stringwidth pop abs exch 1 index SB"
    )
    ps, count = re.subn(footer, replacement, raw)
    if count != 1:
        raise ValueError("Expected one guest pathname in the Apple LaserWriter page footer.")
    (output / "LANE.PS").write_bytes(ps)
    shutil.copyfile(files / "LANE.ILT", output / "LANE.ILT")
    for name in ["cold-reopen", "layout-applied"]:
        shutil.copyfile(source / "shots" / f"{name}.png", output / f"{name}.png")
    rendered = subprocess.run(
        ["gs", "-q", "-dSAFER", "-dBATCH", "-dNOPAUSE", "-sDEVICE=pnggray",
         "-dTextAlphaBits=4", "-dGraphicsAlphaBits=4", "-r144", "-sOutputFile=-", "-"],
        input=ps.strip(b"\x04"), stdout=subprocess.PIPE, check=True,
    )
    (output / "plot.png").write_bytes(rendered.stdout)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["terrain", "exports"])
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    if args.action == "terrain":
        distribute_terrain(args.source, args.output)
    else:
        distribute_exports(args.source, args.output)


if __name__ == "__main__":
    main()
