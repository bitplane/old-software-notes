# Running CAD System C+4

Work in `~/work/cad-system-plus4`; scripts are copied in `notes/tools/`. ROMs in `roms/`: the Plus/4
kernal, BASIC, 3plus1 and 1541 from VICE 3.9 `data/`. Program: `disk/cad.prg`, injected with `-autostartprgmode 1`;
data disk on drive 8. Display :265.

    tools/box timeout 60 bash .../scripts/start.sh            # starts and pauses xplus4
    tools/box timeout 170 bash .../scripts/d.sh ACTION...     # k:keys  s:seconds  p:shot  m:monitor command
    tools/box timeout 60 bash .../scripts/stop.sh [all]       # detach (flushes the disk) and quit

Keys go through the monitor's `keybuf` (none lost): `\x0d` RETURN, `\x11` down, `\x91` up, `\x20` space.
Pictures: monitor `screenshot "file" 2`. Menu item k (1-6) = k times `\x11`, then `\x0d`.
`gen.py NAME...` writes a script that types bodies from `bodies.py` and saves them; `pics.py` reopens and draws them.
Keep a box command under 180 s or it is moved to the background.

## One-run driver (used for `testdata/fine/`)
`tools/fine_go.sh make|open NAME...` (inside the box, `WORKSHOP` set) starts Xvfb and `xplus4`, types or loads the
drawings of `tools/fine_bodies.py` through `tools/fine_drive.py`, then quits. The driver runs in the sandbox, talks to
the VICE monitor and reads the text screen at $0C00 to know where the program is. Put the `fine_*` files and
`read_cadc4.py` in the work folder's `scripts/`. About 12 s a drawing.
