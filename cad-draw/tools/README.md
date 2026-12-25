# Tools

Scripts that ran CAD/DRAW 1.11a in Wine on a hidden display, and read its files. `EMU_HOST` stands for the machine it ran on, with the user if needed. They work in `~/tmp/cad-draw-learn` on both machines, and expect the Wine box in `~/tmp/cad-screen/box`. The program isn't here, and neither is our copy of Wine's `winevdm.exe` with 1 MB of stack, which `sand` puts in place.

| Script | What it does |
|---|---|
| `b`, `f` | run a command there, fetch a picture |
| `up`, `start`, `sand`, `go`, `stop`, `mine` | hidden display, boxed-in Wine, start the program, stop it by its process ids, list them |
| `hidden-display.sh`, `passwd` | keep windows off the real screen, and give the box a user without a name |
| `nap`, `wake`, `shot` | freeze, go on, take a picture |
| `m`, `mn`, `menu.txt`, `dl`, `tl` | mouse and keys, choose a command by its name, picture of a window or of a command's steps |
| `lib.sh`, `plans.sh` | what every drawing is made of. The last function with a name counts |
| `run`, `dr`, `look` | draw and save the named plans, and show them |
| `reopen` | opens saved drawings again after a restart |
| `hand.sh`, `kite.sh`, `valve.sh` | the practice pieces, by mouse at the speed of a hand, with a clock |
| `mpg.py` | reads and lists a drawing. Run it with `python3 -I` |
| `scan.py`, `fit.py` | look for stray text in our files, and compare curves with the screen |

`film/` has what made the film: `geo.py` has the shapes as numbers, `check.py` and `verify.py` check them before and after, `fl.sh` draws it all, `runit` and `peek` start it and look at it. `alts.py` and `pick.py` make the voice, `timeline.py` and `cut.py` the film, and the rest are checks.
