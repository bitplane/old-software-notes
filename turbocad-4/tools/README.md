# Tools

Scripts that ran the trial edition of TurboCAD v4 in Wine on a hidden display, and read its files. `EMU_HOST` stands for the machine it ran on, with the user if needed. They work in `~/tmp/turbocad-4-learn` on both machines, and expect the Wine box in `~/tmp/cad-screen/box`. The program isn't here.

| Script | What it does |
|---|---|
| `b`, `f`, `sv` | run commands there, fetch pictures, fetch drawings and list them |
| `up`, `begin`, `go`, `start`, `sand`, `stop`, `mine` | hidden display, start the program and get past its first windows, boxed-in Wine, stop it by its process ids, list them |
| `hidden-display.sh`, `passwd` | keep windows off the real screen, and give the box a user without a name |
| `nap`, `wake`, `shot`, `dlg`, `tabs`, `menus` | freeze, go on, take pictures of the screen, a window, its tabs, the menus |
| `m`, `ins`, `pts`, `fin`, `line`, `px`, `mm` | mouse and keys, a tool from the Insert menu, typed points, Finish or Close, a line, and places in the drawing as places on the screen |
| `units`, `toolset`, `props`, `view`, `frame`, `wiz` | the windows for units, a tool's settings, an object's properties, named views, frames, and the page wizard |
| `run`, `mk.py`, `bas`, `trybas`, `plans.txt` | draw plans written in the program's own Basic, and save each. `plans.txt` has all of ours |
| `svr`, `svx`, `op` | save the drawing on the screen, save it in other formats, open files and take a picture of each |
| `hand.py`, `walls-by-hand.txt`, `bench-by-hand.txt` | the practice pieces, at the speed of a hand, with a clock |
| `tcw.py`, `ole.py` | read and list a drawing, or show what differs between two. Run them with `python3 -I` |
| `dxfpts.py`, `curvecheck.py`, `hatchcheck.py` | list a DXF, compare our formulas for the curves with it, find where hatch lines start |
| `imports.py` | what a DLL needs from another, to find out why the program crashed at first |
| `our-settings.txt` | our hatch patterns, and the settings we changed in our own copy of `TCW40.INI` |

`sand` lays that copy, `tcw40.ini`, over the real one, so the box keeps its own settings. To make it: copy the box's `TCW40.INI`, take out all hatch patterns except the six that start with `WH_`, and put in `our-settings.txt`. `sand` also lays the program's own older `MFC42.DLL` over the box's, see `how-to.md`.

`film/` has what made our film: the numbers, the steps, the hand (`film.py`), the recording (`take`), the voice takes and how they were chosen (`alts.py`, `pick.py`, `pick1.py`), and the cut (`timeline.py`, `cut.py`).
