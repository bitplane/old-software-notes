# AGeo-CAD 0.78b in the box

Amiga, FS-UAE (A1200, Kickstart 3.1, 8 MiB fast), Workbench 3.1 files from `programs/maxoncad/setup/sys`.
From the workshop folder:

    bash programs/ageo-cad/new/notes/tools/setup.sh                         # once; needs an empty work folder
    tools/box timeout 150 bash programs/ageo-cad/new/notes/tools/run.sh 157
    tools/box timeout 30 bash ~/work/ageo-cad/amiga/stop.sh

The scripts as they stand here were run from a fresh `setup.sh` (29 Dec): no change needed.
On a very busy computer the helpers' short sleeps are too short and typing can double letters ("Resssults");
add `sleep:` steps and check a picture after typing.

`setup.sh` refuses if `amiga/sys` already exists (move the old `amiga/` aside first).
Helpers, run inside the box from the `amiga/` folder (display in `D`, default 157):
`load.sh NAME`, `save.sh NAME`, `add.sh X,Y,Z ...`, `menu.sh X,Y ...`, `drive.py DISPLAY STEP...`.
Saved files appear in `amiga/results/` (the drive `Results:`), each with a `.uaem` beside it (don't deliver those).

## Driving
- Right Amiga shortcuts: `amiga:l s d e z i h p` work (p opened **Program** options). `amiga:n`/`amiga:m` go to
  Workbench instead of the program: use the menu for New (`menu.sh 118,71`; no "are you sure" question).
- The pointer lands 7 px left of and 2 px above the coordinates asked for. All numbers here are what to ask for.
- A file requester: Drawer field 347,230, `amiga:x` clears, type, Return; File field 347,256; OK 136,283.
- The Z-value window opens at screen y 225, x about 28 px left of the click: for a click asked at (cx,cy) the
  height field is at (cx+9,545) and the close gadget at (cx-16,235). Close it before the next point, or the
  next clicks miss.
- Info / error boxes ("Not Implemented yet", "Save failed") block the program until you click the picture
  button inside them (455,384).
- Interpolation of the default 400x300 m map takes about 2 to 3 minutes of real time.
- A menu item can land one above under load (Binary export gave Ascii at y 195; 196 worked).
- ADD Point stays on: a later stray click adds a point. Change tool first.
- Move Point: `drag:1:x1,y1:x2,y2`. More menu positions: Edit title 172,53 (Cut 177,73 Copy 177,90 Paste 177,108
  Erase 177,143 distance 197,177 area 197,194 point 197,212 UnSelect 189,247); Tools 209,53 (Move 239,230);
  Operations 271,53 (Profile 282,123); Settings 345,53 (Catalog ,125 Printer ,142 Scale ,159).
- After a crash or quit, Return then `@ageo-cad0.78b` in the Shell restarts it, with the same screen-mode steps as
  in `run.sh`.
- Tools items (x 239): Add Marker 130, Drill hole 164. Close gadget of dialogs 105,53; of the Heights and drill-log windows 105,68.
  Windows title 415,53 (Rullers 157, Grid 175), Works 470,53 (Underground log 106), Item Colours 361,175 under 345,53.
  Close every window before the next menu choice. Keep one box call under 180 s.
