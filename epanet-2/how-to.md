# EPANET 2.00.12 under Wine, inside tools/box

Work folder `~/tmp/oldcad-box/oc-try-epanet-2` (inside the box also `~/work/epanet-2`). Display :135.
Scripts in `notes/tools/`: copy them to `WORK/scripts/`, set `WS` to the workshop folder (`export WS=...` at the top of a step file).

    tools/box bash WORK/scripts/x.sh      # Xvfb :135 1024x768 (no window manager; Wine draws a virtual desktop)
    tools/box bash WORK/scripts/init.sh   # once: Wine prefix without home links or Z:
    # once: copy original/en2setup_0.exe to prefix/drive_c/inst/, then
    tools/box bash WORK/scripts/run.sh wine 'C:\inst\en2setup_0.exe'   # Wise installer, all defaults
    tools/box bash WORK/scripts/start.sh  # C:\Program Files (x86)\EPANET2\Epanet2w.exe (pid in run.pid)

Drive it with a step file: `. WORK/scripts/lib.sh` gives `c x y [button]`, `dc x y`, `k KEYS...`, `t TEXT`, `s NAME [delay]` (screenshot to shots/NAME.png).
Stop: Alt+F, X in the program (or kill the pid in run.pid), then kill the pid in xvfb.pid.

## Driving notes (all seen; the first and third date from the earlier openbox setup)
- The window comes up maximised after the first run. Then the mouse does not reach the map (X,Y in the status bar stays still) until you click the restore button at (998,10) once.
- Toolbar (y=53): New 19, Open 39, Save 59, Print 80, Copy 105, Delete 125, Find 144, Run 172, Query 196, Graph 218, Table 236, Options 256; map bar: Select 332, Vertex 351, Region 370, Pan 390, Zoom In 410, Zoom Out 429, Full Extent 449, Junction 474, Reservoir 494, Tank 514, Pipe 534, Pump 554, Valve 574, Label 593.
- Dragging a window frame with xdotool can leave the mouse captured (clicks on the map stop working). Closing that window, or `xdotool mouseup 1`, cured it. Move by title bar with mousedown / sleep / move / sleep / mouseup; do not try to resize the Property Editor.
- Property Editor: single click another object to switch it. Click a value cell, then Down to scroll the rows.
- File dialogs take full paths (`C:\work\name.net`).
- Source drawing coordinates used for `demo.net`: see `testdata/README.md`.

## HLP text and resources
`tools/hlptext.py FILE.HLP > out.txt` (both help files convert cleanly; result in `notes/help/`).
`python3 -I tools/dfm.py Epanet2w.exe` lists every form, menu, button hint, radio and check box caption (`notes/help/forms.txt`).
- Use the Wine virtual desktop (`explorer /desktop=ep,1024x768`, already in start.sh). Without it, clicks in dialogs
  missed and the mouse capture trouble above happened; with it dialogs click normally (openbox not needed).
- Escape does not close the program's dialogs; click Cancel. Stopping: `kill $(cat run.pid)` ends the whole sandbox.
- With the virtual desktop, open the map tools after clicking the Network Map title bar (300,82).
- Alt+V, O did not bring up Map Options; use the toolbar Options button (256,53) with the map in front.
- demo.net was drawn with these screen clicks (virtual desktop or maximised): junctions (300,300) (450,300) (600,300)
  (450,450) (600,450), reservoir (150,300), tank (750,300), label (150,150). Vertex: with the pipe tool click (450,450).
