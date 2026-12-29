# Running TurboDraw (DOS shareware, Daytron Electronics, 1988-90)

DOSBox-X, `machine=ega`, in the box. Scripts in `tools/`:

    export SHOP=/path/to/workshop
    tools/box bash $SHOP/programs/turbodraw/new/notes/tools/start.sh   # Xvfb :116, copies original/ to $W/run, runs DRAW.BAT
    tools/box bash $SHOP/programs/turbodraw/new/notes/tools/d.sh key 1 sleep 3 key Return sleep 3 key Escape
    ... d.sh p X Y (left click)  r X Y (right click)  key K  type TEXT  shot NAME  stop  stopx

Settings for `start.sh`: `W` (work folder), `HD` (C: drive folder), `N` (display), `CONF=print` (adds EPSON and HPGL
drivers), `CFG=file.cfg` (command script for EZCAD). X/Y are pixels in the 640x350 EGA screen.
`DRAW.BAT` shows a DOS menu: 1 Start drawing, 2 Run TBSYMB, 3 Configure, 4 Demonstration, 5 Print READ.ME.

## Driving
- Main menu (x=24): Draw y=20, Edit 34, Config 48, File 62, Style 76, Help 90, Library 104.
- Submenu items: y = 20 + 14*i (Edit/File/Style x=130; Config y = 38 for the second row, columns x=130/260/390).
- Draw icon grid: 7x7, column c at x=112+32c, row r at y=36+24r.
- Capital letter in a menu name selects it by key (`c` `r` `y` = Config, cleaR, Yes: empties the drawing).
- Line-type tools need **two** right clicks to leave (one ends the line, one leaves the tool); shape tools need one.
  An extra right click on the main menu picks up the last object ("auto-delete"): right click again deletes it.
- If the state is unclear, restart (`d.sh stop`, `start.sh`): a few seconds.
- Coordinates at bottom left: X in inches from the left, Y from the bottom. On A size at view 1:1, about 72 px/in
  across and 56 px/in down; screen point (64+72X, 56*(8.0-Y)).
## Added in the writing stage
- `start.sh` takes `EXTRA` = extra DOSBox-X config lines. To catch plot and print output:
  `EXTRA=$'[serial]\nserial1=file file:/path/ser.out\n[parallel]\nparallel1=file file:/path/lpt.out'`.
- Plot needs `INSTALL DRAW` first: 3 (plotter) 1, model, then 5 (port) 1. It rewrites LOAD.BAT and DRAW.BAT.
- `d.sh stopx` ends the Xvfb. After Print or write Tif send Return before the next click.

