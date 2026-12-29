# ProCAD+ 1.08 evaluation: how to run and drive it

RISC OS program by David Snell (ReadMe and manual). We ran it on RISC OS 5 in RPCEmu 0.9.5, in the box.

## Setting up
- Emulator, ROM, disk folder and libraries: copy `programs/3d-editor/setup/work/rpc` and `setup/root` into the work folder `J` (leave out 3D Editor's folders and its Start3D file).
- `original/CADeval.arc` is a Spark archive: `nspark -x -T ../CADeval.arc` (Debian package `nspark`) keeps the file types as `,xxx` suffixes. It unpacks to `CADdemo/` with `!ProCAD+`, `Samples`, `Docs`, `SymLib`, `!Plotter+`, `Help`. We put it in `rpc/hostfs/CAD/`.
- Boot file `rpc/hostfs/!Boot/Choices/Boot/Tasks/Start,feb`: `WimpMode X1024 Y768 C16M` and `Filer_OpenDir HostFS::HostFS.$.CAD.CADdemo`.
- `WORKSHOP=... J=... bash tools/start.sh` (inside `tools/box timeout 60`), desktop after about 30 s. `tools/stop.sh all` ends it. Display :185.
- `tools/a.py` drives it (run it in the box): `c:` Select, `n:` Menu, `a:` Adjust, `g:` drag, `k:` key, `t:` text, `s:` picture.

## Starting the program
Double-click `!ProCAD+`: box "ProCAD+ Evaluation Copy" - "This evaluation copy of ProCAD+ is limited in what it can do." **Continue** (never "Buy full copy on-line"). The icon goes on the icon bar; click it for a new drawing `<Untitled1>`. The toggle-size icon at the top right makes the window full screen.

## Getting files in
Drag the file from a Filer window onto a drawing window (we did not try the icon bar icon with a blank drawing; dragging onto it with a used drawing open gave the "blank drawing" message). DXF/DWG: only into a blank drawing. A full screen drawing window hides the Filer windows: close and reopen one with F12, `Filer_OpenDir <path> x y w h` (OS units, 2 per pixel, y from the bottom), Return, Return.

## Manual
`!ProCAD+/Emanual/*_html` (31 files) and `!ProCAD+/QS/`: `python3 -I tools/html2txt.py <files> > manual.txt` (about 316 KB). Also `Docs/FuncNos` (all function numbers), `Docs/Keys`, `Docs/ClockFace`, and `Messages` in `!ProCAD+`.

## Added while writing the guide
- The emulator drops typed characters when the machine is busy: `tools/a.py` now holds keys longer. Look at the coordinate box before Return if a shape lands oddly.
- Before a double-click on a Filer icon, move there first and wait (`m:150,320 w:2 d:150,320`), or it only selects.
- Function keys work: F7 copy, Shift+F7 move, Ctrl+F7 break, Shift+F8 delete, Ctrl+Shift+F6 area fill, Ctrl+Shift+F9 reflect. Ctrl+C and Ctrl+V did not.
- The Dimension tool opens its box the first time, over the left of the drawing.

## Third pass
- `r.sh NAME CMD...` in the work folder drives with `pa.py` (`p:x,y` types a coordinate) and montages the `s:` pictures; `draw.sh` draws the starting drawing with Line set to Two point.
- After Ctrl+Q with the first drawing window: screen x = 46 + 1.77X, y = 458 - 1.77Y (X, Y in mm). Check in a picture: a later window sits elsewhere.
- A box left open covers the left 200 pixels and swallows clicks: close it before clicking the drawing.
- Shift+backslash types `~` on the emulated UK keyboard.
