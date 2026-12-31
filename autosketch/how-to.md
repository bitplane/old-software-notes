# Running AutoSketch 5.01 in the box

The install below works (window, page, grid, rulers, coordinate readout: [picture](tools/working-window.png)). No drawing has been made or saved with it yet.

Work folder: `~/work/autosketch-data` (inside the box `~/work/autosketch-data`), display :230. A working Wine 11 prefix is in its `pfx/`; reuse it. Scripts: [tools/](tools), copied to `sh/` (and `cupsd.sh`, `Laser.ppd` to `cups/`).

## Install from scratch

1. Copy `programs/autosketch/original/*` to `disc/`.
2. `tools/box timeout 100 bash $W/sh/01-install.sh` starts Xvfb, openbox and `SETUP.EXE`. The `wineserver -w` in it matters: without it the sandbox closes when the 16-bit `SETUP.EXE` returns and kills the real installer half way. The result then says "This program has not been installed correctly", warns "Unable to print" and dies with "A fatal internal error" as soon as its window is enlarged.
3. Xvfb needs `-extension MIT-SHM` (the sandbox has its own IPC), or the installer dies with an X error.
4. Next; Name `Draft`, Company `Draft`, Serial from the PC Plus March 2000 disc page (`/view/35127/pcp161b.iso/full/auto.htm?details` on DiscMaster); OK; then Return through the pages (Typical). It ends by opening the read-me in Wordpad. It installs to `C:\Program Files (x86)\Autodesk\AutoSketch`.
5. `MFC42.DLL` is not installed: `python3 -I sh/is3.py disc/REDIST95.Z unz` (our own InstallShield 3 unpacker), then copy `unz/MFC42.DLL` beside `SKETCH.EXE`.
6. Printer: the box needs `cups-daemon` and `cups-client` (`tools/box sudo apt-get install -y ...`; they are not in `tools/container/Containerfile`). `cupsd.sh` runs a private server with a dummy "Laser" printer inside the sandbox, on a socket, then starts the program. The working test was with it; whether the finished install needs it at all is untested (the film's setup had no printer).

## Start and drive

- `tools/box timeout 90 bash $W/sh/02-start.sh 25` starts and pauses the program.
- `sh/run NAME` with shell lines on stdin resumes, runs them (`c X Y [button]`, `k KEY`, `t TEXT`, `shot NAME`), saves `shots/NAME.png` and pauses again.
- First start of a prefix: "Unable to load AutoSketch fonts from DRAFIX.FON ... disable?" Yes at (479,443). Start Up, OK at (603,543).
- The window starts small. Enlarge it with `xdotool windowsize $(xdotool search --name '^AutoSketch' | head -1) 1000 720`; a click on the maximize button did nothing.
- `tools/box timeout 60 bash $W/sh/00-stop.sh` stops everything.
- Pausing once printed `kill: Permission denied` for one process (probably a print server helper); the rest of the tree stops.

## Drawings still to make (into `../testdata/fine/`)

Compared `../testdata/README.md` with `../format.md`. There is no `features.md`.

Open questions of the format first, each as a pair that differs in one thing, from a base line (1,1)-(5,1):

1. Simple entity body: the 8 bytes before the layer name, 4 after it, 8 after the colour name, 41 between pen style and geometry. Pairs: colour, layer (a new named one), line style, line width.
2. `SxDbText` numbers: height 0.25/0.5, angle 0/90, justification, font, two lines.
3. `SxDbPoly`: open/closed, one segment bulged, one edge hidden, regular polygon, solid fill, hatch.
4. `Drawing Variables` (opaque): units inch/mm, scale, grid spacing.
5. `Layer`, `Field`, `Color Palette`, `Scene` sections (not decoded): one added layer, hidden layer, one field with a value, one saved view.
6. Tag 1: the two 32-bit fields after the six bounds.
7. Entity list groups other than `Main`: a placed symbol, a group.

Then kinds with no drawing: ellipse, elliptical arc, curves, marker, each dimension type alone, leader, picture, symbol instance. Save a few as DXF R12/R14, CAD and POR too, reopen each after a restart and check the title bar, then run `python3 -I ../read_skf.py`.

## The fine test drawings (31 December)

`../testdata/fine/` is finished. The scripts that made it are in the work folder's `sh2/` (copied to [tools/fine](tools/fine)): `start.sh`, `restart.sh`, `stop.sh` (display :411), `run NAME SECONDS` with actions on stdin, and `lib.sh` with the drawing commands (`nw`, `pts`, `txt`, `dim`, `mk`, `done_`, `vo`).

- Close a drawing with File, Close (`cl`): openbox takes Ctrl+F4. Saving over the name of an open drawing is refused.
- Once a point has been typed, the coordinate box often opens by itself. `pts` presses A only when it is not there.
- Dialogs open in places that differ by 20 pixels. Look before clicking.
- PORt and other imports: choose the type in the Unknown File Type box with the arrow keys.
