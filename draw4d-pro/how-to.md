# Starting and driving Draw4D-Pro 1.0 (FS-UAE in the box)

FS-UAE, Kickstart 3.1, A1200, 8 MiB fast memory. Scripts in `tools/`.

## Set up
1. `W=~/work/draw4d-pro`. Copy `start.sh stop.sh drive.py amiga.fs-uae` to `$W/amiga/`; `fresh.sh save.sh load.sh sheet.sh` to `$W/`.
2. `$W/amiga/sys/`: the files of disk 1, `dctv.library` also in `libs/`, an empty `Drawings/`, `startup-sequence` as `s/startup-sequence`.
3. From the workshop folder (display number is yours):

       tools/box timeout 60 env LABEL=Draw4D-Pro bash $W/amiga/start.sh 161
       tools/box timeout 100 python3 $W/amiga/drive.py 161 '@stack 40000' Return '@Draw4D-Pro:Draw4D-Pro' Return sleep:30 shot:a
       tools/box timeout 30 bash $W/amiga/stop.sh

The volume must be called `Draw4D-Pro`. On a busy machine wait 30 s after starting, 3-8 s after a click.

## Driving
- Menus: `drag:3:TITLEX,48:X,Y`. Title X: Project 150, Tools 225, Paths 295, Light/Texture 400, Text 525, Defaults 610,
  Preferences 720. Items are about 10.7 px apart, first at y 65. Look at an open menu: `225,48 down:3 225,48 shot:m 700,700 up:3`.
- Requester "OK" at top left: `135,112,1`.
- Save/Load requester: `160,120,1` = Results:, `330,268,1` = name field, `365,286,1` SAVE, `150,286,1` LOAD.
- Make A Rectangle ACCEPT `550,397,1`. View Angle dialog: X field `555,299`, Z field `555,336`, ACCEPT `565,361`.
- Render screen (lo-res): menu `drag:3:100,48:157,Y` (Save IFF 203, 24 Bit 267, Return 331); Preferences title x 470.
  Its requester: Results: `197,202,1`, name `565,498,1`, SAVE `670,539,1`.
- `fresh.sh` = New, default rectangle, fixed 3D view. `save.sh NAME`, `load.sh NAME SHOT`. `load.sh` can miss the
  "Continue?" requester: look at the picture, click `135,112,1` and go on by hand.
- Typing while no text field is active runs shortcuts (a stray `t` gave "No Fonts are loaded").

## On a very busy host (explore agent 2)
Use `tools/d2.py` (longer holds, `stable` = wait for the screen to stop changing) and the shell functions in
`tools/lib.sh` (`load`, `saveas`, `selall`, `try ICON X Y`, `attr`). Copy d2.py to `$W/amiga/`, lib.sh to `$W/`, and
`. $HOME/work/draw4d-pro/lib.sh` in a script. Put `tools/box timeout 590` in front; 3-4 operations fit.
Weak point: `load` often clicks OK before "Continue?" is there, so its picture shows the requester and the previous
drawing; the next call answers it. Look at the title bar before trusting a picture.

## Agent 3 (idle host): faster scripts
`tools/d3.py` (d2.py with short holds), `tools/lib3.sh` (`load`, `saveas`, `selall`, `xyz`, `dis`), `load.py`, `dismiss.py`
(closes a top-left requester), `find.py` (finds and clicks a dialog's ACCEPT). Copy d3.py to `$W/amiga/`, the rest to `$W/`.
Disk 2 as a third drive: `start.sh 161 --hard_drive_2=$W/amiga/disk2 --hard_drive_2_label=Disk2 --hard_drive_2_priority=-128`.
The requester's device list is then Ram Disk, Disk2, Results, and Results: is at `160,130,1` (not 160,120).

## Writer's stage
`tools/probe.py` (click each icon, report what changed) and `tools/tools.py` (load, save, compare points) work with d3.py.
A load takes about 20 s, so fit two or three load-operate-save rounds in 170 s; keep longer runs out of one call.
Right button on an icon opens a requester that stays until answered. To select one polygon click exactly on a corner.
