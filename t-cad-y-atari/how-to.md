# T-CAD-Y (Atari ST): how to start, drive and stop it

## Repair of the disk image (needed by anyone with this image)
Image: `Floppyshop Art 3486 (19xx)(Floppyshop).st`, 737280 bytes, SHA-256 `0d02ed801c7b538b76551ecf520750a9c2a68c10b4b90023fa9704da56b97be2`.
As preserved it does not run: it stops with `Error # -033`. The program opens files named `T<FF>CAD<FF>Y.OOO` (the character with code FF hex),
but the two FF bytes in the directory entries read `_` (5F hex). On a **copy**, change four bytes from `5F` to `FF`:

| file offset | hex | is |
|---|---|---|
| 10017 | 0x2721 | 2nd character of `T_CAD_Y.OOO` |
| 10021 | 0x2725 | 6th character of `T_CAD_Y.OOO` |
| 10049 | 0x2741 | 2nd character of `T_CAD_Y.PEX` |
| 10053 | 0x2745 | 6th character of `T_CAD_Y.PEX` |

```
for o in 10017 10021 10049 10053; do printf '\\xff' | dd of=copy.st bs=1 seek=$o conv=notrunc; done
```
(Both entries are in the folder `T_CAD_Y` on the disk. `T_CAD_Y.PRG` keeps its `_`.) `tools/start.sh` does this itself.

## Start, drive, stop
```
tools/box bash programs/t-cad-y-atari/new/notes/tools/start.sh        # Hatari on :136; "desk" as argument = GEM desktop only
tools/box bash programs/t-cad-y-atari/new/notes/tools/d.sh home w:8 k:space w:6 s:main     # leave the title screen
tools/box bash programs/t-cad-y-atari/new/notes/tools/stop.sh all
```
Hatari, colour ST, **medium resolution** (garbled in mono), 4 MB, EmuTOS 1.4 US. A: = repaired floppy copy, C: = `$TCAD_WORK/c`.
Screenshots go to `$TCAD_WORK/run/shots`. `TCAD_WORK` defaults to `~/work/t-cad-y-atari`.

## Driving (`d.sh` commands; positions are pixels of the 640x400 screenshot)
- `i:MENU,N[,b]` picks entry N (0 = first) of `desk grid draw meas config more mat`; `b` = with both buttons. `save:name.tex` saves to C:.
- Load: `i:config,3 w:2 c:392,194 w:1 t:name.tex k:Return w:4` (the file selector starts at A: every time; c:392,194 is drive C).
- `c:x,y` left click, `c:x,y,3` right click, `b:x,y` both (right first), `k:Return`, `t:text`, `s:name` screenshot.
- The program polls slowly: clicks are held 0.2 s after a 0.25 s pause; leave `w:1` between points. Grid redraws take several seconds (`w:5`).
- Screen to sheet pixel: sheet x = screen x - 1, sheet y = screen y / 2 - 10.
- DRAW menu places: 29 and 30 are empty entries 10 and 11, so INVERT=12, PAT=13, UNDO=14, S FILL=15, F/shape=16. MAT: PRINT=21, END=22.
- COP/MOV and Tur: move the pointer between the two corner clicks. The menu bar and clock stop while a tool is running.
- From the desktop (`start.sh desk`): a double click did not open anything; select the icon, then File > Open (m:87,9 c:90,26).
- `tools/tex_read.py` now makes the `-o` folder if it is missing.
