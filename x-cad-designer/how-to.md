# X-CAD Designer 1.0: how to run and drive it here

Amiga program, FS-UAE in the box: A1200, Kickstart 3.1, 8 MiB fast, **PAL** (NTSC cuts off the command line).
Scripts: `tools/` beside this file. Copy them all into `~/work/JOB/amiga/` (J below), then, from the
workshop folder:

    tools/box timeout 60 bash $J/setup.sh          # once: disk -> boot drive, volume XCadDesigner
    tools/box timeout 60 bash $J/run.sh 514        # your display number; picture in shots/start.png
    tools/box timeout 400 env T=390 bash $J/st.sh NAME STEP...   # display 514 is written in st.sh; T = limit, default 170 s
    tools/box timeout 60 bash $J/stop-all.sh       # at the end

`st.sh` continues the emulator, runs `drive.py`, takes `shots/NAME.png` and pauses it again. Steps: `@text` types,
`Return`, `ctrl+q`, `X,Y,1` click, `drag:1:X1,Y1:X2,Y2`, `sleep:N`, `shot:N` (the Amiga screen), `c:N` (command
line only), `C:N` (enlarged command window). `m.sh OUT N...` stacks command-line pictures.

## Typing
- After each space, X-CAD may open a panel or load an overlay, and **letters typed right then are lost**.
  `drive.py` waits 0.7 s after every space (`PAUSE=` to change). Give 2-3 s after Return.
- Long step lists: a call over 100 s moves to the background.
- `close drawing quit` opens an OK/CANCEL box: send `Return` again and wait before typing. Lost letters gave a
  17 x 22 in sheet. For `define`, `draw symbol`, `select viewport`: `'@define sheet ' sleep:3 '@iso a4 '`.

## Screen points (the `st.sh` clicks, 1024x768; the pointer lands 7 left and 2 above what you ask)
- File panel: Filename 505,494; OK 417,540; CANCEL 616,539. Option panel: Return 149,91; Quit 149,202.
- Text editor (`edit text`): OK 281,622.
- Bigger command window, to read long listings: `929,89,1` (menu strip to the back), `drag:1:400,586:400,306`,
  `drag:1:929,388:929,668`. Back again: `drag:1:929,668:929,388`, `drag:1:400,306:400,586`.
- Amiga menus: `drag:3:TITLEX,48:ITEMX,ITEMY` (right button).

## Files
- Drawings go to `DRAWINGS:` = `amiga/sys/drawings/`, directly on the host (with a `.uaem` file each).
- `amiga/results/` is `Results:`.

## Mouse points on an A4 sheet
Click `X,Y,1` gives sheet mm x = (X-7-95.7)*0.4235, y = (564.5-(Y-2))*0.4235. Option box: Return 149,91,
Next/Action 149,129, Rub Last 149,167, Quit 149,202. "Drawing will not be saved" OK 358,411 (wait for the box).
Keep a `st.sh` call under about 8 typed commands, or it passes 170 s.

## Many drawings without typing (data job, 1 Jan 2027)
The program runs `S:XcadDesigner-startup` line by line, drawing commands and positions included, with no lost
letters. `tools/drawings.py` is the list, `gen.py` writes the startup file, `make.sh make [NAME...]` boots, waits
and stops (115 drawings in about 10 minutes; `env IDLE=150` for `many`). Each drawing ends with
`close drawing name drawings:NAME`, which asks nothing unless the file exists. `verify.py` reopens them: one
button strip per drawing (`menus/mNNN`, button NEXT: HPGL plot, close, open the next, load the next strip), so one
click moves on; it presses OK on the plot box and pictures each. Put these beside the other scripts; display 527.
