# Master CAD 1.00: how to run it (all in tools/box; display :124; work folder ~/work/master-cad)

Scripts are in `tools/` here (copies of `../try/`, without home paths; `prepare.sh` notes the workshop path in `$W/ws.path`).

    tools/box bash programs/master-cad/new/notes/tools/prepare.sh     # once, empty work folder: builds st/ (drive C) from the zip
    # then, from a script run with tools/box:
    cd $HOME/work/master-cad; bash scripts/start.sh             # Hatari 2.6.1, EmuTOS 1.3, ST 4 MB mono; wait 45 s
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
