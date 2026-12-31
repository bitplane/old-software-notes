# AllyCAD 3.6 Freeware: how to run and drive it (in tools/box)

Program: "AllyCAD 2D Production Draughting, Version 3.60 (Build 3) 04/01/2008, Copyright 1999 - 2007 Knowledge Base Software". Wine 11, no network.

## Start and stop
Work folder `~/work/allycad` (inside the box also `~/work/allycad`; set `ALLY_WORK` for x.sh, start.sh, stop.sh, d.sh if yours differs, but saveas.sh, reopen.sh and ret.sh name the folder). Copy `tools/*.sh` to `scripts/`, the installer to `unpack/`, make `shots/`. Run each with `tools/box bash <script>`:
1. `x.sh` - Xvfb :111 1024x768 and openbox (ids in scripts/x.pids).
2. `install.sh` - once: wine prefix and silent install.
3. `start.sh`, wait 18 s. Login box: Enter (Guest).
4. Quit: Alt+F4, Yes (479,417) to "Are you sure you want to exit this program?", then **No** to each "Drawing ... has changed. Do you wish to save it?" - check it has really gone (`ps`) before the next start.sh, which overwrites app.pid. Then `stop.sh`.

## Drive
`d.sh SHOT CMD...` (SHOT `-` = no screenshot): `"c X Y"` click with separate down/up (a plain xdotool click is often ignored), `"r X Y"`, `"k KEY"`, `"t TEXT"`, `"l TEXT"` (type + Enter), `"s N"`.
- **Command line** (box "Command :", click 180,73): takes macro commands (`LINE [0,0] [50,0] [#]`, `EXEC "C:\drawings\x.mac"`). A list of points ends with `[#]`; a bare `#` leaves the command waiting.
- Drawing by macro is exact and fast: `mkmac.py` writes the test drawings. `ret.sh N NAME` presses Enter on the "Macro file ... written" boxes. `MAKESYM` in a macro still asks for attributes and another name: press Enter twice.
- `saveas.sh TYPE_Y NAME [VERSION_Y]` - Save As DRG/DWG/DXF/CEX (see its header).
- `reopen.sh FILE...` - open and Zoom All each file (drawing window must be maximized: click 782,185 right after start).
- Ctrl+O, F12 and other keys do nothing useful while the command line has the focus: use the toolbar icons (New 49,102, Open 72,102, Save 95,102) or click in the drawing first.
- Zoom All: type `#zoom "A"`.
- After "Write everything ?" answer Yes (43,75) - these prompts are in the bar at the top, not in a window.
- A stray click near the top toolbar or on the right snap bar can switch on an angle lock (status "LOCK 330°") or move a toolbar; restart to clear.

## Where things are (inside the wine prefix)
- Program: `C:\Program Files (x86)\Knowledge Base Software\AllyFreeware36` (`Macro\`, `Toolkit\`, `Manuals\`, `CAD.chm`, `ReadMe.txt`).
- Menus, toolbars, key commands: `C:\users\Public\Documents\Knowledge Base Software\Users\Guest\CAD.men` (text); settings `CAD.ini` beside it.
- Symbols and examples: `...\Knowledge Base Software\Symbols`, `...\Examples`.
- Manuals as text: `pdftotext -layout` into scripts/ug.txt (User Guide) and scripts/ref.txt (Reference; macro command list around line 29000, macro language from 26400 and 31369).

## Added by the second explorer
- `reopen2.sh FILE...` (open, paper view, zoom window on the middle) and `reopen3.sh NAME...` (open NAME.DRG, Load Geom NAME.GEO); `mk2.py DRAWINGSDIR` writes `mod.mac`, `dim.mac`, `geo.mac`.
- Reopening a file that is already open in the session gave a blank view; restart first.
- Symbol icon 90,338; Cut/Copy/Paste icons 157/180/204,102; Undo/Redo 233/257,102; select 289,102.

## Added with the one-of-each drawings
The scripts are in `tools/fine/`; they work in `~/work/allycad` on display :1361. `gen.py PREFIX/drive_c` writes one macro per drawing (settings, drawing, save, every export), `make.sh NAME...` runs them, `fresh.sh` restarts the program, `reopen.py out OUTDIR NAME...` opens each again and takes its picture, `versions.sh` saves for the later AutoCAD versions.
- `DELALL "NO"` clears without saving. `DELALL "YES"` saves the current drawing first, over the file it came from.
- DELALL leaves the construction lines and the parent name: add `DELGEOM "YES"` and `PARENT "A"`.
- `STORE "file" [0,0] [#]` and `WRITEDOSALLY "file" [0,0] [#]` in Cartesian drawings; in surveyor's ones without the points.
- `WRITEANYFILE "file.cex" "Y" !` (or .dxf, .dwg) writes without dialogs; DXF and DWG are then release 12. Without arguments it asks, and the ending typed decides the kind.
- `DUMPDATA "*" "* *" "Y" "file"` lists everything with coordinates, and adds to a file that is there already.
- `UNITS 0` keeps the old symbol: `UNITS 1 " mm"` first, then `UNITS 0`.
- `SETANGFORMAT 1 2 3 0`, or an INSERT at 0 comes out at 270.
- `OPENDR` with a file name still showed the Open box here; the Open icon and a typed path works.
- Macro files need CR LF at the end of every line.
- The DXF/DWG import wizard: Next and Finish are both at (570,545).
