# RiscCAD 8.01: how to start, drive and stop it (workshop note)

RPCEmu with **RISC OS 4.02** in the box, display 264 (`N` in `tools/env.sh`). Work folder `~/work/risccad-8`.

## Setting up (done once; already in the work folder)
1. `cp -a programs/3d-editor/setup/work/rpc programs/3d-editor/setup/root` to the work folder (emulator and libraries).
2. Unpack the CD with `tools/iso.py ISO cd` (restores `!` names and filetypes; 7z loses them, but use 7z for REF_MAN and USER_GUIDE, which iso.py leaves empty).
3. Install: under RISC OS 5 (the `rpc/` folder) `!INSTALL` runs. Drag its icon into an empty directory window `Work`, type a name, OK; click Cancel at the two "File '<Obey$Dir>.!Sprites' not found" boxes and wait (~3 min) for "Installation complete". It makes !RiscCAD, !Drivers, !Library, !Patterns, !Settings, !Templates.
4. `rpc4/`: copy of the RISC OS 4.02 folder described in `programs/vector-riscos/new/notes/how-to.md` (cmos.ram, rpc.cfg, roms, emulator, `hostfs/mdf,004`), with `Work` moved to `rpc4/hostfs/`, folders `D` (drawings) and `Scrap`, and `tools/Boot,feb` as `rpc4/hostfs/!Boot,feb` (sets Wimp$Scrap, without which RiscCAD refuses; 1024x768; then `Desktop -File` DeskF).

## Running
    tools/box timeout 120 bash ~/work/risccad-8/tools/fresh.sh        # (re)start, ~25 s, ends paused
    tools/box timeout 170 bash ~/work/risccad-8/tools/d.sh c:901,757 w:5 s:x   # wake, drive, pause
    tools/box timeout 30  bash ~/work/risccad-8/tools/stop.sh all
`d.sh` takes `a.py` commands: `c:` Select, `n:` Menu, `a:` Adjust, `d:` double, `g:x1,y1,x2,y2` drag, `k:Control_L+s`, `t:text`, `u:text` (clear field, type), `w:secs`, `s:name` (to `shots/`). Screen 1024x800, top 20 lines are RPCEmu's menu.

## Screen
- RiscCAD icon on the icon bar 901,757: Select = new drawing. To open a file: double-click it in the `$.D` window (66,503).
- With a new drawing: drag the Snap window away (`g:28,198,975,120`), click in the drawing (`c:600,450`), drag the help bar by its left edge to the bottom (`g:7,60,7,710`).
- Tools (x=23): Line y=85, Circle 115, Arc 145, Text 175, Symbol 205, Dimension 235, Enquire 265, Edit 295, Select 325, Construction 355. Adjust on a tool opens its toolbox.
- Help bar (y=719): Save 33, Zoom 64, Print 97, Layers 135, Drawing setup 167, Line style 199, Grid 237, Cut 275, Copy 307, Paste 340, Library 377, layer name 515.
- F3 = Save box: `u:HostFS::HostFS.$.D.name k:Return`.

## Second round: what changed in the scripts
- `up.sh` restarts, opens an empty drawing, moves the Snap box right and the help bar to the bottom (run with `tools/box timeout 590 bash .../up.sh`). `fresh.sh` no longer opens the `$.D` window: it covered the icon bar.
- Open a drawing with `reopen.py NAME...` after `fresh.sh` (`P=reopen bash tools/d.sh NAME...`): it uses `filer_run`, reads the window title by OCR (`tools/box sudo apt-get install -y tesseract-ocr`) and closes the window. **Not yet proven**: its one run read "OOOO" for two files that did not exist.
- `draw.py` (`P=draw`): `NEW`, `SAVE:name` (disc icon, lower-case path, three tries, prints the reader's listing). Its saves still failed in the last run; look at `shots/savefail-NAME.png`.
- `a.py`: `WS` scales `w:` waits, `PRE` is the pause between moving and clicking (2 s). `run.sh` no longer runs the emulator under `nice`.
- Default window: drawing millimetres are x = pixel x / 5, y = 305 - pixel y / 5.
- `riscad.py` needs to be beside `draw.py`.

## Third round (31 Dec, quiet machine): use these instead of the older scripts
- `tools/b.py` + `acorn.py` (film driver, fast and reliable): `P=b bash tools/d.sh c:X,Y ...`. `open.sh [NAME]` restarts, opens a drawing or a blank one and arranges the windows. `lib.sh` gives `save NAME`, `sel`, `wipe`. `reopen3.sh NAME...` restarts and pictures each drawing. `plot.sh ICONX,ICONY NAME` drops a driver on the Plot box and plots (driver folder window must be open).
- `fresh.sh` now does `Filer_Boot` on !Library, !Templates and !Patterns; without it Save symbol says "Filing system or path CADLibrary: not present. (Error code 27370)".
- Save: disc icon (33,730) or F3, `u:HostFS::HostFS.$.D.name k:Return`. Over an existing file it asks first (Return = Save).
- Keep a script under 180 s or it is moved to the background.
