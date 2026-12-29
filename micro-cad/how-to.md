# Running and driving MicroCAD 2.0

1. Work folder `$HOME/tmp/oc-try-micro-cad` (inside the box) with `c/` = `original/microcad/mcad20.zip` unpacked
   (MICROCAD.DOC must sit beside the EXE) and `shots/`.
2. `tools/box bash <workshop>/programs/micro-cad/new/notes/tools/start.sh` (DOSBox-X in the sandbox, display :117;
   settings `D`, `B`, `W`, `ARGS`, `CYCLES`). Logo movie: click, then click again.
3. `tools/box bash .../drive.sh ACTION...`, program pixel coordinates, icons by name:
   `i:line g:200,200,400,300 i:erase,r s:shot`. See the head of the script. The program screen sits at X 80,100.
4. `tools/box bash .../restart.sh [ARGS]` stops our DOSBox-X by its saved pid and starts again.

Exit: `i:dos c` (the second click passes the licence text) gives the DOS prompt; `t:"MICROCAD =D01.DXF" k:Return`
starts it again there. Stop DOSBox-X by the pid in `dosbox.pid`; Xvfb by `xvfb.pid`.
The DXF is written when you leave the program, not at each save.
