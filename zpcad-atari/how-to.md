# Running and driving ZPCAD V1.00 ST

Work folder `~/work/zpcad-atari` (inside the box `~/work/zpcad-atari`). Copy `tools/*` into its `scripts/`.

- Start: `tools/box bash ~/work/zpcad-atari/scripts/start.sh` : Xvfb :129, Hatari (ST, 4 MB, mono 640x400, EmuTOS 1.4 us), drive C = `WORK/st`, autostarts `C:\ZPCAD\ZPCAD.PRG`. First run unpacks the program from PD disk 398.
- Stop: `.../scripts/stop.sh` (`stop.sh all` also stops Xvfb).
- Drive: `tools/box bash .../scripts/g.sh STEP...` (go.py). STEP = `X,Y` (left click; Atari screen pixels), `rX,Y` right click, `mX,Y` move,
  `t:TEXT` type, `k:Return`, `w:SECONDS`, `down`, `up`, `s:NAME` picture to `shots/NAME.png`, `sweep`.
  The pointer is found by nudging it and comparing two screen grabs; this works in drawing, menus and forms.
  After `sweep`, write `320 200` to `position-129` if the file is missing.
- `save.sh NAME 'CMD'...`: empties the drawing, types the commands, saves `NAME.ZNG`. `set.sh` makes the whole test set.
- Manual texts: `unpack.sh` (disks), `lha x DOC_1.TOS` / `DOC_2.TOS` (self-extracting LZH; DOC_2 holds LaTeX DVI files in `tex/inputs/{zp,cr,menu,index}`),
  `catdvi -e 1 -s -U x.dvi > raw-{zp,cr,menu,index}.txt`, then `fixtex.py` (umlauts). Already done: `WORK/doc/manual-zp.txt`
  (user manual, "Referenz Handbuch"), `manual-cr.txt` (command language reference), `manual-menu.txt`, `manual-index.txt`,
  `doc/buttons.txt` (built-in help of every button), `scripts/help.txt` (built-in help of every command and variable, from `ZPCAD.ZPS/zphelp.zps`).

## The easy way: the command line

Just type a command and Return; it goes to the bottom line. `LINE(-400,-200,400,200)`, `CIRCLE(0,0,250)`, `ALLDELETE()`, `NORTHSEA()` (asks, Return = JA).
Every button has a command name (see `explored.md`), so most functions can be called without the pointer.
Screen is about x -750..750, y -500..500, origin in the middle, y up. Angles in radians.

## Screen positions (pixels)

Main panel, columns x = 584, 600, 616, 630. Rows y = 24, 56, 72, 88 (ALL), 104. y = 136: I/O (616), HELP (630).
y = 168: PLOT, layers, hatch, command sets (EXT CMD). y = 184: construction, line attributes, text, affine transformation.
Construction menu rows: 216, 232 (mouse input), 264, 280 (POINT), 312, 328 (LINE), 360 (ELLARC), 392 (TRIM).

I/O form: LADEN 468,120; HINZULADEN 468,152; SPEICHERN 468,184; SPEICHERN ALS 468,216; AUSSCHNITT 468,248; RS232C PARAMETER 472,288; ENDE 472,320.
Save: `616,136 468,216 t:NAME k:Return` (file selector), `k:Return` ("PFAD ÜBERNEHMEN?" JA), `k:Return` (ENDE).
Leave the program: type `EXIT` Return.

## Reopening and text export
In `g.sh`: load `KLARTEXT.ZBS` into set C (`616,136 150,160 468,120 k:Escape t:KLARTEXT k:Return`, `k:Return`), `t:CR_SET=2 k:Return`, then `bash scripts/reopen.sh NAME...`.
Quirk: every other load fails (the file selector ignores the keys when freshly opened, and stays open); run the same name again and it works.
`kl.sh` stops stray driving scripts. Put `timeout` inside the box: `tools/box timeout 560 bash ...`.
`set.sh`'s SHADE needs a wait of about 8 s after `SHADE()` (the one kept was made by hand that way).

## Added (second pass)
- `tools/go2.py` (run by `g2.sh`) adds `C` (calibrate in crosshair mode), `o` and `@x,y` / `~x,y` / `!x,y` raw clicks and moves. Use `~` with `down`/`up` for window selection.
- `gen.py SPEC OUT` turns a short list of world-coordinate actions into a `g2.sh` script (pixel = 287.5+X/2.727, 200-Y/2.727).
- Crosshair mode: arrows, Shift+arrows, Insert = left, Esc = right. Return did not click.
- The I/O form remembers the selected row: click 150,112 (ZEICHNUNG) before 468,216, or ENTFERNEN may unload a command set.
- Run box calls under 180 s; KL_WRITE/KL_READ need about 30 s before the next click.

## Finish pass (29 Dec)
- On a busy machine give each click 3 s or more; open the form with `616,136` in the same step list as the row click, and look at a picture after every form.
- Do not click 600,24 to park the pointer: it is ZOOM IN, and every later panel click is lost.
- Plot files: `PFAD ÜBERNEHMEN?` comes only after the stroke sorting; wait 30 s before pressing Return.
- Scripts longer than 180 s go to the background; keep the inner `timeout` below 600.
- The C-- editor: `#` Return, `xdotool key alt+h`, `ctrl+x`.

## Added (test drawing set, 31 Dec)
- Several statements on one command line work (`ALLDELETE();RMPOINTS();NORTHSEA()`); `ALLSELECT();SHADE()` on one line gave no hatching: type them apart.
- `TRDETAIL()` leaves you inside the detail: `CLOSEDETAIL()` before saving.
- Do not cache the pointer offset: forms move the pointer. Locate it again before every click.
- Keys held shorter than about 0.05 s get lost or stick when the machine is loaded (a stuck `c` fills the command line): restart the program.
- After a load type `REDRAW()`. If the file selector ignores the keys, send Esc, the name and Return again while it is still open.
