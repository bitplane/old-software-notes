# Running it (MAME apple2gs in the box)
Scripts in tools/; working copy ~/work/dyoh-land (display :256). ROMs as in the workshop note apple2.md.
run/boot.2mg = Interiors disk 1, run/land.2mg = copy of the program disk (originals kept in disks/).
- `tools/box timeout 170 bash $W/scripts/boot.sh [PRINTFILE]` (path as seen in the box, $HOME/tmp/...).
- `d.sh STEP...` wakes MAME, drives (drive.py), pauses it. `mk.sh NAME STEP...`, `fin.sh NAME STEP...`. `stop.sh`.
- Menu titles y=51: File 120, Edit 195, Adjust 285, Text 383, Objects 470, Options 605. View buttons (63,473) etc.
- **Loading is slow on a busy machine**: the double-click on LANDSCAPE can be lost if the Finder is still drawing (check
  the screenshot says the program is up before driving; the icon moves as files are added: then click it and press ⌘O).
  The program needs a minute or more. Palettes need `fast, w 3, slow` before a click.

## Better: emulated time (up.sh, q.sh, eng.lua, dn.sh)
`up.sh` starts MAME without a window, about 8 times real speed; `q.sh STEPFILE [TIMEOUT]` runs steps (c, dc, d, p, r, m, w, k, oa, t, s,
rec, mark, stop: see eng.lua) timed in the machine's own frames, so a busy computer can't upset them; `dn.sh` stops it and writes the disks.
