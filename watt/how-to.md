# Running WATT 0.71 (Wine 11, in the box)
Work folder `~/tmp/oldcad-box/oc-learn-watt` (inside the box `$HOME/tmp/oc-learn-watt`), display :181. Copy `tools/x.sh run.sh start.sh lib.sh` to its `scripts/`.
1. Unzip `original/watt071.zip`, copy `watt071.exe` to the work folder. `tools/box timeout 90 bash $W/scripts/x.sh`, then run `run.sh wine $W/watt071.exe` (new prefix `$W/pfx`): Next, Yes, any name/company, Next to the end, Finish; close the folder window.
2. `tools/box timeout 90 bash $W/scripts/start.sh`. Three dialogs: expired (No, about 679,527), help file not found (No, 676,516), registration (Later, 446,533).
3. Maximise: `xdotool windowsize W 1270 920 windowmove W 0 0`. Canvas: origin 731,371; 2.5 mm per pixel before zooming.
Traps: a modal dialog drops behind the main window between xdotool calls: use `top` from lib.sh. The Open box has an empty title, so `others` misses it: close it with Escape. After Help items the window shrinks: maximise again.
Stop: File > Exit, then kill the Xvfb and openbox ids in `xvfb.pid`, `openbox.pid`.
`check.py` recomputes the example mechanism; `res.py Watt.exe` lists menus/forms; `winhlp.py WATTHELP.HLP out.txt` gets the help text.
Set `SHOP` to the workshop folder before `run.sh` or `start.sh` (export it in the script you call them from).
