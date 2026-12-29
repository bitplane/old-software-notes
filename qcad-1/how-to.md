# Running QCad 1.4.7 (Debian woody i386)

QCad and its libraries live in a small woody root folder (`root/` in the work folder) run with bwrap, inside the box.
tools/sandbox can't hold it (bwrap inside bwrap fails); start.sh's own bwrap has no network and no home folder.
Scripts in `tools/`; work folder W defaults to ~/work/qcad-1, display N to 137.

    tools/box bash .../notes/tools/fetch.sh     # once: downloads woody libraries, unpacks QCad into $W/root
    tools/box bash .../notes/tools/start.sh     # Xvfb + openbox + QCad; screenshot in $W/run/shot.png
    tools/box bash .../notes/tools/d.sh 'click X Y' 'key ctrl+s' ...
    tools/box bash .../notes/tools/stop.sh all

Drawings: /draw inside = $W/draw. Settings: $W/home/.qcad/qcad.conf. First run: "Initial Setup Dialog", press Ok.

## Driving it (1024x768, window maximized; maximize button if not: (680,59) small window, (998,28) when offset)
- Right-click on the drawing = one step back (ends a chain, then leaves the tool, then up to the main palette). Escape
  did not do this from xdotool.
- Main palette: points (17,93), lines (49,93), arcs (17,124), circles (49,124), text (17,156), dimensions (49,156),
  hatch (17,188), measure (49,188), select (17,220), edit (49,220). Sub-palette tools are on the same grid.
- While a tool waits for a point the palette shows the snap buttons; X/Y entry is (49,220). Then `pt X Y [fieldY]` in
  d.sh types a point: fieldY is where "X pos." is: 87 normally, 110 if the panel has one extra row (radius, angle), 136
  for arcs and dimensions. Typing alone places nothing: the click that follows places it. Choose X/Y again for each tool
  (`tool GX GY TX TY` does group, tool, X/Y).
- Drawing to screen, A4 page as a new document shows it: x = 266 + 1.905*X, y = 680 - 1.905*Y (for picking objects).
- Clicks in dialogs: `dlg DX DY` clicks relative to the active window.
- Toolbar: colour (592,63), width (637,63), style (680,63); in each, Home then Down n then Return picks entry n.
