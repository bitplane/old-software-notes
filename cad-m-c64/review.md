# What the guide rests on (29 December 2026)

VICE 3.9 x64sc, C64 ROMs, true 1541 emulation, the disk image in `original/` (a copy with six unrelated files removed).

## Followed exactly as written, in a freshly started program
The first-drawing walkthrough, keyboard only (arrows, Tab). All of it matched.

## Tried
`explored.md` (`[x]`). In the later pass, from a VICE snapshot with a drawing loaded (scripts `proof/s0*.sh` and pictures
`proof/sh*.png`, `proof/m1.png` in the work folder), each seen once there: ENCLOS, ALL (with DRAG), SKETCH (the unnamed top
line of DISPLAY), FOLLOW along the outline both ways, CENTER, F DRAG, T COOR, F COOR, F0COOR, `+` (on the big point; at the
centre after `-`), views RIGHT/UNDER/FRONT, PERS 1, SCRATCH, SAV&REP, EXIT, EX&CLR, `CAD` back, SHIFT+CLR/HOME, boot
choices 2, 3 (with its demo) and 4, a colour 3 polygon (flag e3; reloaded after a restart), NEWDISC, 

## From the manual or the program's own texts only
- CTRL fine steps: with left Ctrl held, the keypad joystick did not move the cursor at all. Not settled (try arrows + Tab).
- RUN/STOP: one short Esc during DIRECTY did not stop the listing. Not settled.
- The BASIC command table: no command of it was shown working in this pass. First try lost the comma of `LOAD"P",8` in
  `drive.sh` (fixed); the second showed an unchanged bitmap screen for every step, so the program did not run or could not be
  seen. `proof/p.bas` (one command per key press) is ready; start from a fresh `EXIT`.
- Printing the manual itself; RETURN TO LOADSTAR (black screen with this side alone); the enhanced program beyond its
  demo; FOLLOW with nothing flashing; ALL with no mode on; SAVE over an existing name; limits (252 polygons, memory);
  twisted polygons; CIRCLE `OUT OF BOUNDS`; a cylinder's 18 polygons; `UNENTERED POLYGON`.

## Seen only once: still to retry
- `2 FACE` on a facing polygon (the retry gave no result). Which point DELPNT and which polygon DELPLN removes.
- DRAG with COORDS; SLIDE, ROTATE, MAG, CLOCKWS (direction not checked); O ONLY with the `O` moved onto a point.
- The BASIC program in the guide.
- PERS 1 changed the readout from M 09 to M 08.

## For a reviewer
`tools/cadm.py` reads the test drawings, `abface` and `col3` included. For more than 15 points per polygon it finds
boundaries by guesswork (see `format.md`).
