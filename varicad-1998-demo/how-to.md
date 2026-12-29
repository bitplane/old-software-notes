# VariCAD demo 6.0-1.0 (1998): running it here
Scripts in notes/tools (J=~/tmp/oc-learn-varicad-9798, display 220, V=98; wine prefix J/p98). Run one in the box with a timeout: `V=98 notes/tools/x start.sh` (x has the work folder's paths built in).
unzipall.py installer -> J/inst98; display.sh; setup.sh; raise.sh (dialogs hide behind the installer background); start.sh; stop.sh [all].
Do NOT resize the window (contents do not follow); start.sh only moves it. Quit with kon. xdotool key F4 arrived as Alt+F4.
Dialogs open centred on the mouse: move it to 450,350 first. Click helpers: lib.sh. Sheet-to-screen on A3 after zfo: 1998 x=2+2.033X, y=687-2.033Y; 1997 x=2+2.053X, y=671-2.053Y.

## Driving (from the proofread)
- `tools/drive.sh "c X Y" "r X Y" "m X Y" "k KEY" "t TEXT" "y COMMAND" "w SEC" "s NAME"` continues the program, acts, shoots to $J/pf/NAME.png and pauses it (make $J/pf first).
- Xvfb needs `-extension MIT-SHM` (display.sh): with MIT-SHM the program once died with X_ShmPutImage on opening a menu.
- Submenus open on a click near the right end of the entry (by the arrow), not on hover.
- Snap keys: move the mouse onto the item and type the key; no click.
- After a visit to 3D the 2D screen can stay black; restart.
- On A3 after zfo: x = 2+2.033X, y = 687-2.033Y. New drawing (mouse first at 450,350): vyv, field 487,335; OK 525,497. zin: cfg folder 262,171; stand.ims 512,437; Ano 434,472; NAZEV 251,373; OK 380,632.
