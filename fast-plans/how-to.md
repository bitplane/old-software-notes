# Running Fast Plans 6.1 demo

Everything runs in `tools/box`, the program in `tools/sandbox` (no network), Wine 11, display :119.
`W=~/work/fast-plans` (your work folder); copy `tools/*.sh` to `$W/scripts/`.

## Install (once)
    mkdir -p $W/{scripts,shots,inst}; copy original/fastplans/x/* to $W/inst
    tools/box bash $W/scripts/start-x.sh                  # Xvfb, openbox, a sandbox session that stays up
    tools/box bash $W/scripts/run.sh 'wineboot -i; wineserver -w'
    rm $W/wineprefix/dosdevices/z:                        # and check drive_c/users has no links
    cp -r $W/inst $W/wineprefix/drive_c/inst
    tools/box bash $W/scripts/run.sh 'cd $WINEPREFIX/drive_c/inst; setsid wine SETUP.EXE >/dev/null 2>&1 & sleep 8'
InstallShield: Return through the pages (Resume if "Exit Setup" appears), Finish.

## Start, drive, stop
    tools/box bash $W/scripts/start-x.sh                  # prints pids, saved in $W/*.pid
    tools/box bash $W/scripts/go.sh                       # starts fp61.exe, closes the help window, window at 0,0
    tools/box bash $W/scripts/act.sh NAME 'mousemove 14 11 click 1'     # xdotool steps, then shots/NAME.png
    tools/box bash -c 'cd '$W'; kill $(cat sandbox.pid openbox.pid xvfb.pid)'   # stop, by id only
Exit the program from File > Exit (an ordering notice comes first).

Menu x positions at y=11: File 14, Views 51, Zoom 92, Edit 128, Tools 164, Walls & Base 221,
Design Rooms 304, Other 368, Customise 421, Libraries 482, Help 528.

## Driving with `tools/lib.sh`
Source it in a step script (it is sourced from `$W/scripts/`): `k` keys, `t` type, `c x y` click, `mv_ x y`, `shot NAME`,
`sheet OUT NAMES...`, `drag`, menu helpers, `newd NAME` (new metric solid-brick drawing), `wall Right 6000`,
`opend NAME` (File > Open), `fresh NAME` (copy of `$W/keep/base-8x5-solid230.DB0`, opened), `keepf NAME`.
Dialog positions are for the 1024x768 screen with the window placed by `go.sh`.

- After a crash: `tools/box bash $W/scripts/run.sh 'wineserver -k; wineserver -w'`, then `go.sh`.
- File menu item y: New 30, Open 46, Save 64, Save As 80, Rotate 98, BMP 116, Auto Save 142, Print 168, Exit 210.
- Move the pointer after a dialog closes before pressing Enter; the program only sees the position when it moves.

## Program folder (`C:\Fast Plans61`)
`fp61.exe`, `fphelp.chm` and `FPWHLP.HLP` (help), `readme.txt`, `cfg\` (settings), `libs\` (symbols), `dwgs\` (drawings).
`python3 -I tools/res.py fp61.exe` lists the menus, dialogs and status strings. `7z x fphelp.chm` gives the help as HTML.

## Drawing the test set (`tools/lib.sh` + `g.sh`, `g2.sh`, `w.sh`)
`w.sh` sources `g.sh` and has helpers for walls (`wnew`, `box`), internal walls (`iwall`), manual dimensions (`dim`), fixed
rooms (`froom`), windows (`win`) and placing a library symbol (`sym`). `reopen.sh` restarts the program and opens every file
listed in `$W/map.txt` (`shortname longname`), checking the title bar before each picture.
- Wall-type radios in the "external wall" box (screen y at x 434): custom 310, cavity 329, solid brick 348, veneer 366, 100 walling 423.
- Feet and inches "measurement" box: four fields, Tab between them (feet, inches, top and bottom of the fraction).
- Libraries > ADD: drag round the objects, type the name over the old one, pick the group.
