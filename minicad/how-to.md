# MiniCAD 7 demo (Windows, 1997): how to run it here

Diehl Graphsoft, demo from a magazine cover disc. Runs in Wine 11.0 in the box. Not tried in Windows 98.

## The one trick: show it a small machine
As installed it dies at start-up: "Runtime Error! Program: C:\MC7Demo\MINICAD.EXE abnormal program
termination". Cause (disassembly): its Mac-style memory manager asks for free memory, the answer on a
big machine does not fit a signed 32-bit number, it concludes there is none, a `NewHandle(256)` returns
NULL and it crashes on it. Changing the Windows version or colour depth does not help. `tools/lowmem.so`
(from `lowmem.c`, built by `start.sh`) makes Wine report 256 MB (`sysinfo()` and `/proc/meminfo`).
No program file is changed. On a real PC or VM with little memory (not tried) it should not be needed.

## Install (once)
Work folder `W` = `~/work/minicad` (in the box: `~/work/minicad`).
Copy `original/.` to `W/disc/`, then in the box, with display 175 up (`steps/xstart.sh`):

    WINEPREFIX=$HOME/work/minicad/prefix tools/sandbox --display 175 $HOME/work/minicad -- \
      bash -c 'wineboot -i; wineserver -w; cd disc && wine SETUP.EXE; wineserver -w'

InstallShield runs without trouble: Next, Next (readme), Name "Demo" / Company "Demo", Typical,
folder `C:\MC7Demo\` (34 MB), untick "view the ReadMe", Finish. It asks for no key or serial number.
QuickDraw 3D (`QDINSTAL`) was not installed; the program runs without it.

## Start, drive, stop
Copy `notes/tools/{xstart.sh,start.sh,d.sh,lowmem.c,meminfo}` to `W/steps/`, and write the workshop folder
(the one with `tools/sandbox`) into `W/steps/shop`. The first agent left all of this in place.

    tools/box timeout 90 bash ~/work/minicad/steps/start.sh
    tools/box timeout 90 bash ~/work/minicad/steps/d.sh SHOT c:18,41 s:3 ...

- `start.sh` restarts the program (it kills only its own sandbox), waits 30 s and clicks OK on the
  start-up message and sets the window to fill the screen. `start.sh 'C:\path\file.mcd'` passes a file to
  open (not tried).
- `d.sh SHOT actions`: `c:x,y` click, `dc:` double click, `r:` right click, `m:` move, `drag:x1,y1,x2,y2`,
  `k:key`, `t:text`, `s:seconds`, `snap:name`. Screenshots land in `W/shots/`.
- Stop: `kill $(cat W/sandbox.pid)`, then `openbox.pid`, `xvfb.pid` (all inside the box).

## What you meet
- Every start: box "Initialization Error": "We're unable to initialize printer information because there
  is no default printer selected. Please select a default printer in the Printer Control Panel." OK, and on.
- The window opens small; `start.sh` resizes it (`xdotool windowsize`). The drawing window inside is left
  unmaximized (x 190-758, y 22-540). Close the Resources palette with its X (258,37). Free drawing area
  with the other palettes where they are: about x 310-720, y 110-500.
- Menus at y=11: File 15, Edit 46, Tool 79, Organize 125, Page 175, Text 213, Model 252, View 293,
  Window 338, Help 382. (In `screens/file-menu.png` and `export-greyed.png` the window is still small.)
- Ctrl+O opens the file box; type a full path (`C:\MC7Demo\...\ASSEMBLY.MCD`) and Return. The printer
  message comes again: click OK (512,427).
- Dialogs ignore Escape; Return presses OK.
- After the first click of a two-click tool, menus stay shut until the object is finished.
- **Trap:** after maximizing the drawing window and dragging a palette by its title bar, the program stopped
  answering clicks (seen once, restart needed). Do not drag palettes with xdotool.
- Give it time: `d.sh` waits 1.5 s after a click; add `s:3` or so after anything that opens a window.

## Reading its own files
`menus.py Overlays/7STANDRD.OVL [menus|tools]` lists a workspace's menus or tools; `rsrc.py FILE [TYPE [ID]]`
dumps the Mac-style resources of `.OVL` and `MINICAD.RSR`; `hlp.py MINICAD.HLP > help.txt` gives the whole
help (649 topics, 4,558 lines). Run them with `python3 -I`. A copy of the help text is in `W/help.txt`.

## Added by the second explore agent: several commands per script
- `tools/restart.sh` (copy to `W/`): runs `steps/start.sh`, closes Resources, Attributes and Obj Info, and moves
  the 2D, Constraints and 3D palettes right of the drawing with `xdotool windowmove` (by their sizes 65x265,
  65x111, 65x133). The whole drawing window and mode bar are then free. Takes about 50 s.
- `tools/lib.sh` (copy to `W/`, source it from a step script): `c X Y`, `dc`, `k`, `t`, `drag`, `fly X Y TOX`
  (flyout), `full NAME` / `crop NAME` (screenshot), `sheetc NAME` (montage into `W/shots2/`; `mkdir` it once),
  `arrow`, `reset` (delete all and recentre).
- Palette places after `restart.sh`: 2D tools x 805 / 835, rows 81...301 as before; Constraints x 803 / 833,
  rows 420, 442, 464, 486. Drawing area x 25-740, y 115-515; at 100 %, 72 pixels = 1".
- Window > Tools > Dimensioning: click 338,11, move to 370,34, click 530,34. The new palette is 65x89; moved to
  900,430 its buttons are at x 917 / 947, y 462, 484, 506.
- Flyouts: item k places after the current one is at button x + 6 + 27k (see `explored.md` for the order).
- Menus at y 11: Tool items x 114 (Hatch y 138, Add Surface 196, Clip 214, Intersect 230); Organize items x 138
  (Create Symbol 204, Classes 176); File > Import: 15,11 then 40,194, then x 271-277 (DXF/DWG y 194, Text
  Format y 296). The DXF units question: Convert at 460,400.
- **Do not leave a click-click shape unfinished** when the script moves to a palette: the drawing autoscrolls
  away. Restarting is the quickest cure.
- `tools/mk_imports.py` writes our `mc-in.dxf` and `mc-in.txt` into `./imp/` (copy to `drive_c/imp/`).

## Added by the third explore agent
- My prefix (`W/prefix`) has `HKCU\Software\Wine\X11 Driver` GrabPointer=N. It did not change how drags behave:
  **click, move, click** for Fillet, Extend, Mirror axis and the like.
- `tools/restart-objinfo.sh` (copy to `W/` as `r14.sh`): `restart.sh`, then Ctrl+I and Obj Info to 870,450.
  `tools/lib3.sh`: `T col row` (2D palette button), `F col row k` (flyout), `line`, `rect`, `oval`, `selall`, `wipe`.
- Flyout order rotates with the tool on the button: pick by screenshot when unsure.
- Mode bar buttons are at y 84, settings usually the last one.
- Window > Attributes: click 338,11 then 357,73; `xdotool windowmove` it to 870,30.

## Added by the fourth explore agent
- `tools/lib4.sh` (copy to `W/`, source it; it sources `lib3.sh`): `grab`, `sm` (montage into `shots2/`), `win`
  (list windows), `res` (open Resources below the drawing), `closedlg NAME`, `dlgx` (close the newest dialog
  with its X).
- Ctrl+R did nothing when the data bar had the focus; click in the drawing first.
- A new or opened worksheet raises the printer message again (OK at 514,427). Do not type a formula into a
  cell unless you are ready to restart.

## Added by the finishing/writing stage
- Scripts in `~/work/minicad-3d/f/` (display 175): `start.sh` (restart and lay out, about 60 s),
  `l.sh` (helpers), `setup.sh` (1:48 house settings).
- A double-click the wall tool takes: move there, wait 2 s, then two `mousedown; sleep .08; mouseup; sleep .08`.
- Dimension, roof axis: click, move, click. The "Set Z Height" box of Extruded Rectangle appears late.

## Added by the proof stage
- Scripts in `W/p/` (`h.sh` helpers, `setup.sh` = restart + scale, grid, layer height, wall tool). Full screen 1024x768.
- With grid 1' at 1:48 and the drawing window maximized: corners (-8,-6) and (8,6) are clicks at 201,391 and 489,175.
- Wall chain: 4 corners, the first corner again, then `key x`. No double-click.
- Door: `key a` (grid snap off), symbol tool (56,191), click twice between the wall's lines (e.g. 390,400), `key x`.
- MiniPascal Editor's OK/Cancel ignored 0.15 s clicks; `mousedown; sleep 0.6; mouseup` works.
- An open View menu or a modal editor silently swallows later keys and clicks: screenshot before going on.
