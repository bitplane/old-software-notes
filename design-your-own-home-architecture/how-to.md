# Running Design Your Own Home: Architecture (MAME apple2gs, in the box)

Scripts: `tools/` here; working copy with ROMs and disks in `~/work/apple2` (set `W` for another folder).
Emulator, ROMs, mouse and keys: see the workshop note `apple2.md` of 29 December 2026; the essentials:

1. ROMs: `$W/roms2/apple2gs.zip` (archive.org, mame-roms-non-merged, v0.284 to v0.285 update).
2. Disks: unzip `original/*Disk 1 of 6*` to `$W/run/arch1.2mg`; unzip Interiors' Disk 1 to `$W/run/boot.2mg`
   (Architecture's disks have no system; Interiors disk 1 boots GS/OS with a Finder). Use copies: saves go into the image.
3. `tools/box timeout 120 bash $W/scripts/arch.sh` boots and opens the DYOH.ARCHITECT window.
4. Start the program: `python3 -I scripts/drive.py "dc 118 165" fast "w 30" slow`.
5. Drive: `drive.py "c X Y" "d X1 Y1 X2 Y2" "p X Y" "r X Y" "k Alt_L+n" "t name" "s shot"` (screenshot pixels).
6. Stop: `scripts/stop.sh`. The disk image is written when MAME exits. Get files with `prodos.py IMAGE OUTDIR`.

Screen positions (screenshot pixels). Menu titles at y=51: apple 57, File 125, Edit 210, Adjust 297, Text 385,
Objects 468, Options 600. Tools at x=63: arrow 93, line 119, wall 147, rectangle 175, rounded 202, oval 229, arc 256,
polygon 283, scissors 312, stud 339, dimension 367, text 394. Pen widths at x=60: 436, 441, 452...; black swatch (322,442),
red (450,442), white (590,442). Drawing area starts at (135,128).

Keys: Alt_L is Open-Apple. Save is `k Alt_L+s` (opens Save As for a new drawing; type the name, Return).
New `k Alt_L+n`, Open `k Alt_L+o` (then arrows and Return), Cut `k Alt_L+x`, Info `k Alt_L+i`.

Second round: `tools/lib.sh` (source it: pauses MAME between scripts, `menu`, `saveas`, `opt`, `new` helpers).
Menu items are press on title, release on item (`menu TITLE_X ITEM_X ITEM_Y`). When the machine is busy a boot can take
over two minutes: check the screenshot before going on. Keep each script under about 100 s.

## Faster way (1 January 2027): emulated time, no window (`tools/data/`)

`up.sh` starts MAME with `-video none -nothrottle` and the step engine `eng.lua` (about 40 times real speed);
`run.sh STEPFILE [TIMEOUT]` runs steps (c dc d p r m w k oa t s, waits in emulated seconds), pauses MAME after;
`dn.sh` quits it, which writes the disk images. `start.sh` boots to an empty drawing. Screen positions are pixels of the
704x231 snapshot: a stored drawing pixel (v,h) is at x = 133+2h, y = 60+v. Menu titles at y=23.
Traps: a Save box, Font box or big file takes 30 emulated seconds the first time, and steps sent meanwhile are lost;
Save is dim on an empty drawing, so a name typed then places pieces (letter keys); the root of disk 1 holds 51
entries (`Directory full - error 73` after about 40 drawings); the Open box lists files and folders in one alphabetical
list; names typed as `Line.Red` show the same in the title bar after reopening; pattern, colour and scale settings
stay after File > New.
