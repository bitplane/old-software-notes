# Running and driving DYOH Interiors

MAME 0.285 `apple2gs`, in the box. Work folder `W` (default `$HOME/work/dyoh-int`, a box path) with `scripts/`
(copy of `notes/tools/`), `roms/` and `roms2/` (see `try.md` of the save test / the Apple II kit: apple2e, a2diskiing,
d2fdc, apple2gs), `run/d1.2mg`, `run/test.2mg`, `shots/`, `cfg/`. Display :255 (in drive.py and start.sh).

- `python3 -I scripts/blank800.py disk2.2mg run/test.2mg`: empty data disk (GS/OS rejected a disk built from nothing,
  so it empties a copy of the program's data disk).
- `tools/box timeout 170 bash $W/scripts/go.sh`: boot, open the disk, start INTERIORS, pause MAME.
- `tools/box timeout 170 bash $W/scripts/d.sh STEP...`: resume, run drive.py steps, pause.
- `tools/box timeout 30 bash $W/scripts/stop.sh`: quit MAME (writes the disks) by its saved process id.

Steps: `c X Y`, `dc`, `d X1 Y1 X2 Y2`, `t text`, `k Alt_L+n` (Open-Apple), `k BackSpace`, `s name`, `w secs`,
`mn MENU ITEM` (names in drive.py, e.g. `mn file saveas`). X Y are pixels of the 704x528 screenshot.
Traps: give file dialogs `w 7` before typing or the first letters are lost; a greyed item chosen from a menu brings an
alert that swallows the next steps (Ok is near 352 309).

## Better: emulated time (auto.lua)
`fresh.sh` starts MAME without a window and the program in it; `r.sh NAME < steps` runs steps and makes a contact sheet. Everything
goes by the emulated clock, so a busy computer changes nothing. `save`/`load` keep machine states: only while the disk is idle
(wait 15 s after any disk work), or the machine hangs. The program takes up to 75 s to launch. Coordinates are 640 x 400.
