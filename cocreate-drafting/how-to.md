# Starting and driving ME10 11.00 (CoCreate OneSpace Drafting) in the box

Work folder `~/work/cocreate-drafting` (inside the box `~/work/cocreate-drafting`): `wine/` prefix (installed program), `shots/`.
Scripts in `new/notes/tools/` (settings in `env.sh`: `ME_DISPLAY` default 196, `ME_WORK`, `WORKSHOP`). The second explorer uses a copy of the folder on display 200.

    cd WORKSHOP   # the folder with programs/ and tools/
    B=$PWD/tools/box ; T=$PWD/programs/cocreate-drafting/new/notes/tools
    $B timeout 90 bash -c "bash $T/start.sh; sleep 25; bash $T/shot.sh s0"     # Xvfb + openbox + ME10
    $B timeout 90 bash $T/cmd.sh NAME 'LINE TWO_PTS 0,0 100,80' 'END' '@600,400' '!Escape' 'sleep 2'
    $B timeout 60 bash $T/stop.sh                                              # EXIT, CONFIRM, stop display

- `cmd.sh NAME items...`: a plain item is typed into the command line and entered; `@x,y` clicks a screen pixel (a pick in the drawing), `@@x,y` only moves, `!Key` presses a key. Then `shots/NAME.png`.
- Window: 1280x960 display. Menu bar y=44 (File 28, Edit 58, Insert 92, View 131, Setup 168, Tools 207, Modules 251, Help 296). Side menu x=1217 (Geometry 110, Dimension 132, Hatch 154, Text 176, Pixmap 198, Symbols 220, Infos 242, Modify 264, Parts 286, Parametric 308, Hidden 330, Rev Check 352, Select 393, Construct 415, Delete 457, Cancel 479, End 501, Confirm 523, Undo 545, Redo 567, All 608, Fit 630, New 652). Command line: click (900,940). Prompt text is left of it at the bottom. Drawing area about x 8..1184, y 88..898.
- Needs `HKCU\Software\Wine\X11 Driver` `GrabPointer`=`N` (start.sh sets it), else menu items do nothing.
- Store from `C:\work` (the folder `wine/drive_c/work`): `STORE MI ALL "C:\work\name.mi"`. File > Save As crashed/hung in the save test: use the command.
- Leave with `EXIT` then `CONFIRM`.
- Before typing after a measure command, empty the command line (`xdotool key End`, then BackSpace many times; ctrl+a does not select all). An error box (`*** ...`) blocks clicks until OK (screen 638,505).
- `shot.sh` lists only windows, not success: look at the picture. A batch of ~200 typed lines takes over 3 minutes.
- `tools/make_testdata.sh` (run in the box with ME10 up) draws and stores the first 23 test drawings.
- Flyouts: click the group, then HOVER entries (mousemove, wait 1 s); clicking a parent entry or jumping diagonally closes it. `stop.sh` may leave an ME10 of an earlier start running if a dialog is open: check with ps and kill your own ids.
- Put a `timeout` inside the box on every run; runs over 3 minutes go to the background.

