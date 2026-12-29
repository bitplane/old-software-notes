# Running Pythagoras 10.21 Spanish demo in the box

Wine 11, prefix `pfx` in the work folder `$HOME/work/pythagoras-cad` (inside the box; outside it is `~/work/pythagoras-cad`).
Scripts: notes/tools/ (env.sh holds the display number, default 173, and the folder). Copy them to `<work>/tools/`. Run from the workshop:

    B=tools/box; T=$HOME/work/pythagoras-cad/tools
    $B timeout 120 bash $T/start.sh 30                  # Xvfb, openbox, program; lists windows, shots/start.png
    $B timeout 120 bash $T/act.sh SHOT "click 514 420" "sleep 2" "click 734 17"   # OK the printer box, maximise
    $B timeout 120 bash $T/act.sh SHOT "key ctrl+n" "type x" "key Return"
    $B timeout 30 bash $T/wins.sh
    $B timeout 60 bash $T/stop.sh
    $B timeout 180 bash $T/hover.sh                     # tooltips of all icons into shots/tips.png

A new prefix: notes above in ../try.md (try/setup.sh, then the installer: WinZip Setup, InstallShield Siguiente x3, Finalizar).
Import files go in `pfx/drive_c/draw/` (the program's start folder, so file dialogs open there).

- Menus by click: Archivos (27,33); Importar (42,190); its items (360,190 list), (360,207 DXF/DWG).
- Dialogs answer to Return (default button), Tab and space, and clicks.
- Clip window: see "Traps" in explored.md. act.sh removes it before each click.
- The computer was busy: allow 1-2 s after clicks, 8-10 s after an import.
- res.py (`python3 -I res.py pythagoras.exe menu|dialog|string`) prints the program's menus, dialogs and strings.
- act.sh also has `drag X1 Y1 X2 Y2` (zoom window, pan).
- After ^N etc. use the arrow tool (15,328) before ^A. Ver y Diseñar, then the digit, switches drawing. Positions of every command: explored.md, "For the writer".

- Better than act.sh's window unmapping: `wine reg add "HKCU\\Software\\Wine\\X11 Driver" /v GrabPointer /d N /f` (run through tools/sandbox while the display is up and the program closed).
  Set in this work folder's prefix; plain clicks then work after dialogs.
