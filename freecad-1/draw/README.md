# The scripts of the second test set (January 2027)

They expect a work folder `~/work/freecad-1` with these in `s/`, the program in the Wine prefix `pfx/` (`C:\freecad`), and the first
test set in `C:\work`. `freecad1.py` is one folder up from here; put it beside them.

| Script | What it does |
|---|---|
| `fresh.sh` | hidden display :532 and the program in the sandbox; `stop` ends it. Set `SHOP` |
| `fm`, `mk.py` | work the program: menus, dialogs, parts, markers, joints, simulations (from the first set's tools) |
| `make.py NAME ...` | one function for each drawing, also the plot export and opening again |
| `reopen.py NAME ...` | opens each in a new session and takes its picture |
| `desc.py`, `compare.py` | one line for each thing in a file, and the numbers against the typed ones |
| `readme.py` | writes the table |
