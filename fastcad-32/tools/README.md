# Tools

Scripts that ran the demo of FastCAD 32 5.16 in Wine on a hidden display, and read its files. `EMU_HOST` stands for the machine it ran on, with the user if needed. They work in `~/tmp/fastcad-32-learn` on both machines, and expect the Wine box in `~/tmp/cad-screen/box`. The program isn't here.

| Script | What it does |
|---|---|
| `b`, `f` | run a command there, fetch a picture |
| `up`, `start`, `sand`, `go`, `stop`, `mine` | hidden display, boxed-in Wine, start the program, stop it by its process ids, list them |
| `hidden-display.sh`, `passwd` | keep windows off the real screen, and give the box a user without a name |
| `nap`, `wake`, `shot` | freeze, go on, take a picture |
| `m`, `ask`, `dlg`, `scr` | mouse and keys, a command with a picture after each step, a picture of a window, a script file |
| `run`, `draw.py`, `plans.txt` | draw and save the named plans. `plans.txt` has all of our drawings |
| `hand.py`, `gasket-by-hand.txt`, `orchard-by-hand.txt` | the practice pieces, at the speed of a hand, with a clock |
| `fcw.py`, `dump` | read and list a drawing, or show what differs between two. Run it with `python3 -I` |
| `blast.py` | unpacks the compressed drawings of version 6, for `fcw.py` |
| `curves.py`, `dxf.py` | compare our formulas for the curves with a DXF, list what a DXF holds |
| `k603.py` | counts the kinds of things in unpacked drawings of version 6 |
| `strays.py` | lists all text in a file, to find left-over memory |
| `mk.py` | turns plans into script files |
| `colours.txt` | the 256 colours, read from the screen |
| `hatchcorner.py` | measures in a picture which corner of its box a hatch starts from |

`film/` has what made the film. It works in `~/tmp/fastcad-32-film`:

| Script | What it does |
|---|---|
| `geo.py`, `mkplan.py`, `plan.txt` | the orchard as numbers, and every step made from them |
| `film.py`, `take` | does the steps at the speed of a hand, and records them |
| `alts.py`, `pick.py` | makes several readings of each line, and keeps the one that's heard best |
| `timeline.py`, `cut.py`, `cutit` | which part of the recording goes with which sentence, the film itself, or stills of it |
| `flash.py`, `thin.py`, `distinct.py`, `hear.py` | look for flashes and flicker, for repeats, and compare what's heard with the script |
