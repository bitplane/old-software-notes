# Home Designer: explored (29-30 December 2026, x128, joystick)

Early ROMs (see how-to.md) unless marked "late ROMs". Screenshots: work folder `shots/`.

## Start and configuration
- [x] Menu 1-6; 1 (to BASIC), 2 and 5 run. After configuration `MENU` shows 1-5. Track 1 sector 0 of the disk is a C128 boot sector (`RUN"HOME DESIGNER"`); `c1541 -validate` frees it (83 to 84 blocks free), no other change to the disk.
- [x] Configuration: all 8 values; printer and plotter lists by cursor keys; letters at `SELECT 1 THROUGH 8?` give `?REDO FROM START`.
- [ ] 4 plot, 6 fix second drive: from the programs' texts only.

## Menu option lists (click the word; m_*.png)
- [x] CHA: TEXT HEI, TEXT WID, LAYER, PARAMETER. ZOOM: ALL, WIN, ACR. SEL: TEX ON, TEX OFF, TEX HEI, TEX WIDTH, LAYER, VIEW, CIRCLE, SPEED, DEVICE. INC: ALL. TRI and DIV: INTERSECT. INSERT: LINE, LIN HOR, LIN HOR L(EN), LIN VER, LIN VER L(EN), LIBRARY, CIR RAD, ARC, BOX. DEL, OFF, DIS: no list, the word waits for RETURN.
- [x] `HELP`: `??` (early ROMs).

## Commands
- [x] `NEW` empties at once; `NEW ALL` leaves the drawing (late ROMs).
- [x] `INS LIN`, `LIN HOR`, `LIN VER`, `HOR LEN 5`, `VER LEN 3` (late ROMs), `BOX`, `ARC`.
- [x] `VER`, `STA`, `REP`, `SEL LAY 2`; `DIR` lists drive 8.
- [x] `TRA`, `TRA COPY` (copy: late ROMs); `ROT 90`; `MIR`: `ENT`, pick, `;`, points, RETURN.
- [x] Do nothing, each on its own fresh start, two tries, before and after `REP` (q3.png): `DEL` (menu word; crosshair on line then typed) `ENT` and back to `#`; `OFF 3` (typed; menu word + ` 3`); `TRI INT`, `DIV INT` (typed; menu TRIM/DIVIDE then INTERSECT); `CHA LAY 2` (typed; menu); `INS CIR RAD 3` (typed; menu). `STA` unchanged.
- [x] Also: `DEL` typed on the real keyboard instead of VICE keybuf, `DEL ENT`: same. NTSC (`-ntsc`): `DEL`, `DIS`, `OFF 3`, `DIV INT` same. `DEL ACR`: `??`. Drives 1571: same.
- [x] Not the cause: the `.O` files are all on the disk, not empty, and named in MAIN's start-up list; no overlays; command words in MAIN (at offset 32852): ins tra del zoo rot sel rep off tri div mir ver cha dis inc exc pac sta dir fil / copy / all win acr ... / int, text hei, text wid, lay, par / lin..box. Compiled with "BASIC 128 v1.03, T. Helbig" (not disassembled).

## Saving (drive types 1541 and 1571)
- [x] Save, restart, load, REP: guide's first drawing with its box, `FIRST` closed, two lines and one circle (c1-c3, 1541).
- [x] After `LOA FIRST`: `FIL TWO`, `FIL THREE` both closed (1571, p3.closed.d64).
- [x] New drawing, `FIL`, `FIL` without a `LOA`: fails both times. 1541: screen blank, emulator stuck (s70, a6). 1571: `??` to everything (s75, e1). Second file not closed or not there.
- [x] c1541 shows a just-saved file as `*SEQ` 0 blocks until VICE writes the image back: detach the disk before listing.

## Test drawings, view, library, print (30 Dec, evening)
- [x] `;` must be typed without RETURN: `;` + RETURN left TRA, ROT, MIR with nothing changed.
- [x] vline, box, arc, layer2, moved, rotated, mirrored, circle: one fresh start each, saved closed, contents checked with hd_read (testdata).
- [ ] Reopened: only vline and box (shots/r_*.png). Loading eight in one session broke after the second or third `LOA`: `??` to everything (all.png). The other six still need a load each on a fresh start.
- [x] New drawing, `FIL aa`, `NEW`, `LOA aa`, `FIL bb`: both closed (q0).
- [x] Printer program: `FILENAME (? FOR DIR)?`, settings screen, `ARE THESE SATISFACTORY (Y/N)?`; RETURN does not answer it, so nothing was printed (p0-p7).
- [ ] ZOOM forms, SEL VIE, EXC/INC, NEW LAY, SEL TEX, `INS LIB box`, `INS LIB XFER`: typed only after the session was already answering `??`, so NOT tested. A file named `lay ` appeared on drive 9 in that session, origin unknown.
