# Running PageRender3D v1.0 (Amiga, 1989)

FS-UAE 3.2.35 in the workshop box, A1200, Kickstart 3.1, 8 MiB fast memory. No key, manual word or clock.
`Page3D_68881` (disk 2) is for a maths chip and was never run.

## Start, drive, stop (from the workshop folder)

    bash programs/pagerender-3d/new/notes/tools/prepare.sh      # builds $HOME/work/pagerender-3d/amiga
    J=~/work/pagerender-3d/amiga
    tools/box timeout 60 env LABEL=Page3D bash $J/start.sh 162  # your own display number; LABEL needed for the Lib menu
    tools/box timeout 90 python3 $J/drive.py 162 '@load Results:box1' Return sleep:3 shot:a
    tools/box timeout 30 bash $J/stop.sh

SYS: is disk 1; our startup-sequence is `stack 20000`, `cd SYS:`, `Page3D` (no Workbench). Up in under 12 s.
`amiga/results/` on the host is `Results:`; drop text files there and `load Results:name`. Delete the `.uaem`
files before delivering.

## Driving

- **The command line is the easy way.** The `3D>` console at bottom right takes the keyboard without a click:
  `'@load Results:tri' Return`. Most menu items have a command (see explored.md). Its replies scroll in
  that two-to-three line window, so take a shot after each command that matters.
- Menus (right button): `500,56 down:3` wakes the bar, move to a title, then an item, `up:3`.
  **Releasing over an item runs it**: move to a harmless spot first when only looking.
- Coordinates given to `drive.py` are host screen positions; the pointer tip lands about 7 px left, 2 px above.
- A requester's name field keeps the last name: click it, then 14 each of `BackSpace` and `Delete`.
- Long command sequences: put `drive.py` lines in a shell script (`seq.sh` in tools/ loads files and saves them back).
  Keep a box call under 180 s or run it in the background.
- Second session: `start.sh` now takes `LABEL` (volume name of the boot drive; default SYS). The computer was busy:
  sleep 3-8 s after anything that redraws; after a menu choice the first typed letters can be lost.
- The program's current drawer is `RAM:`: give `Page3D:name` or `Results:name` when saving.
- A script longer than about 110 s goes to the background unless the tool call has a longer timeout.
