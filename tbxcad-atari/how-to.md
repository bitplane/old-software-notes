# tbxCAD 2.23 demo (Atari ST): how to run and drive it

Everything runs in the box (`tools/box`). The scripts are in `notes/tools/`; their work folder is `~/work/tbxcad-atari` inside the box (`~/work/tbxcad-atari` outside). Hatari 2.6.1, mono ST, 4 MB, EmuTOS 1.4 US, C: is a host folder. The first start unpacks the folder `TBX` of the floppy image into C:.

```
tools/box env TBX_DISPLAY=177 bash programs/tbxcad-atari/new/notes/tools/start.sh        # the demo
tools/box env TBX_DISPLAY=177 bash programs/tbxcad-atari/new/notes/tools/start.sh dxf    # the DXF converter
tools/box env TBX_DISPLAY=177 bash .../d.sh home w:1 c:320,260 w:3 s:main                # close the start box, picture
tools/box env TBX_DISPLAY=177 bash .../convert.sh NAME1 NAME2                            # NAME.DXF -> NAME.TBX, one run each
tools/box env TBX_DISPLAY=177 bash .../stop.sh all
```

`TBX_DISPLAY` defaults to 177; `start.sh` refuses a display that it didn't start. It waits `TBX_BOOT` seconds (default 20) for the program. Put a timeout inside the box: `tools/box timeout 200 bash script.sh`.

## Driving
`d.sh` runs `drive.py` (commands listed at its top). Coordinates are pixels of the 640x400 Atari screen. Always send `home` once after a start. Pictures go to `run/shots/`.

Menu titles, at y=8: Desk x=35, Files 90, Tools 145, Edit 200, Setup 250, Extras 310, Display 380. A menu drops when the pointer is on its title (`m:145,8`); then click the entry. Entry y positions: 31, 47, 63, 79, ... in steps of 16; a separator line takes one step.

| menu (x of entries) | entries and y |
|---|---|
| Desk (60) | About 31, Accessories 47 |
| Files (80) | New 31, Save 47, Load 63, Block Load 79, Block Save 95, Save Settings 111, METAfile 143, Quit 159 |
| Tools (145) | Line 31, Rectangle 47, Polygon 63, Arc 79, Circle 95, Ellipse 111, Bezier 127, Fillet 143, Label 171, Dimension 187, Xhatch 203 |
| Edit (200) | Copy 31, Move 47, Move to Layer 63, Delete 79, Rotate 111, Mirror 127, Scale 143, Scale X 159, Scale Y 175, Project 191 |
| Setup (260) | Line Style 31, Grid Options 47, Layer Options 63 |
| Extras (340) | Zoom 31, Zoom All 47, Zoom Default 63, Vector Pan 79, Window Pan 95, Measure 111, Redraw 127, Undo 143, Calculator 159, Status 175, Purge System 191, High-Lite Entity 207 |
| Display (400) | Labels 31, Xhatch 47, Dims 63, Edge Panning 79 |

Many entries open a second menu at the pointer. Prompts are on the bottom line. The right button ends a command.

## Converter and file selector
Run one conversion per start of `TBX_DXF.PRG` (see the format notes). In the EmuTOS selector press Esc to clear the name field, type `NAME.DXF`, Return. Wait about 3 s after a selector appears before typing: keys typed while it draws are lost.

## Traps when driving (found 29 December 2026, second session)
- **The program moves the pointer back** after many pop-up choices (capture `WINDOW`, `PROCEED`, `CANCEL` of a copy, `Insert Label`, `Enter Xhatch`, closing the Status box): it returns to where the pop-up opened. `drive.py` moves by differences, so follow such a click with `at:X,Y` (the pop-up's origin). Not every pop-up does this (the circle menu didn't): when clicks land about 30 left and 10 up of the target, this is why.
- **`home` pans the view** once a drawing is on screen (edge panning). Use it only straight after the start.
- On a busy machine a pop-up can appear several seconds late, at wherever the pointer then is: wait 7 to 9 s after a menu click.
- `tools/lib.sh` has `boot`, `load NAME`, `cap Y` and `d`. Keep a script under 170 s: one boot each.
- `drive.py` `home` goes down, left, then up (it used to drop menus on the way). Edge panning must be off before `home` is used with a drawing on screen.
- Third session: pop-up menus follow the pointer, so `home` drags an open one to the top left corner; `tools/pop.py N` (run in the box, needs `run/tpl.png`, a crop of the words `Main Menu` from a picture) then picks entry N. Never use `home` while the program waits for a point (`X:` `Y:` shown): pushing the pointer to an edge scrolls the view even with Edge Panning Off. After `Enter Xhatch`, `WINDOW`, `Insert Label` and a Measure choice the pointer is back where the pop-up opened: tell `drive.py` with `at:X,Y` (the menu entry clicked). A script that drives only that way (no `home`) stayed in step.
