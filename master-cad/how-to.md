# Master CAD 1.00: how to run it (all in tools/box; display :124; work folder ~/work/master-cad)

Scripts are in `tools/` here (copies of `../try/`, without home paths; `prepare.sh` notes the workshop path in `$W/ws.path`).

    tools/box bash programs/master-cad/new/notes/tools/prepare.sh     # once, empty work folder: builds st/ (drive C) from the zip
    # then, from a script run with tools/box:
    cd ~/work/master-cad; bash scripts/start.sh             # Hatari 2.6.1, EmuTOS 1.3, ST 4 MB mono; wait 45 s
    bash scripts/start.sh OUTPUT.PRG   # the print program;   start.sh desktop   # plain GEM desktop
    bash scripts/restart.sh ; bash scripts/stop.sh                    # stop.sh stops only our Hatari and Xvfb

Helpers (`. scripts/lib.sh`): `c X Y` click, `p X Y` point, `r` right click, `s NAME` screenshot to shots/, `menu TITLE_X ITEM_X ITEM_Y`,
`k KEY`, `t TEXT`, `cc X Y` Control-click, `bs N`, `new` (File > New + CONTINUE), `saveas NAME`, `openf NAME`, `sheet OUT a.png b.png`.
`new` must only be used when the drawing is not empty (else its second click lands on the drawing).

- Screen: pixel = (320 + 20 x, 200 - 20 y) at zoom 100.
- Menu title x: Desk 39, File 87, Control 147, View 207, Planes 263, Tools 323, Mode 375, Select 431, Process 499, 3-D 555. Items start at y 31, 16 apart
  (Tools: Line 31, Rectangle 47, Polygon(circle) 63, Polyline 95, Polygon 111, CW 127, CCW 143, Text 171, Dim 187;
  File: New 31, Open 47, Save as 111, Save Screen 155; Process: Move 47, Copy 95, Rotate 111, Export 223, Delete 239).
- 3-D bar: VIEWPOINT 147, VIEWMODE 250, PROJECTION 340, 2-D 405 (item OPEN at y 46).
- Waits: a redraw or save can take several seconds; `drive.py` now waits up to 6 s for the pointer position, and clicks during a redraw are lost.
- OUTPUT.PRG: hold the button 1.2 s on the icon picture (`xdotool mousedown 1 sleep 1.2 mouseup 1`), not on its caption.
- Plot output: `plotter.out` in the work folder (serial port). Printer: `printer.out`.

## For scripted test drawings (31 Dec)
- Typed points: Control-click, click the field (X, Y at about 155,376 / 155,393; DX, DY at 262), Esc, type, OK (350,394).
  A minus sign needs the keypad key (`KP_Subtract`); `-` arrives as `/`.
- The name box, the `TEXT:` box and number fields keep their last content: send Escape before typing.
- Save as over a file asks `Replace existing contents` (OK at 273,234). New (CONTINUE 278,259) and Open on a drawing
  with something in it warn first; do New before Open. Delete's CONTINUE is at 247,273.
- A save is finished when the file is `8 + 12*npoints + 20*nelements` bytes long; a big one takes many seconds, and
  `hatari-option --fast-forward true` through the FIFO shortens the wait.
- Mode > Planes box toggles CUT / HI-CONTAIN / LOW-CONTAIN; File > New switches back to CUT only, so set them after New.
