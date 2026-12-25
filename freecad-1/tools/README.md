# Tools for freeCAD 1

`EMU_HOST` stands for the machine that the program ran on, in Wine on a hidden display. The scripts expect a folder `~/tmp/freecad-1-learn` there.

| Script | What it does |
|---|---|
| `freecad1.py` | reads an `.asm`. `-s` summary, `-t` tree, `-l` every object, `-c` only check. `-p xy 6 FILE` draws the 7th saved place as SVG, with `-` instead of 6 the present one |
| `cmp.py` | lays that picture over the program's own and counts what doesn't match. Needs Pillow |
| `fm` | works the program by names: menus, clicks, fields, pictures. `HAND=1` is the pace of a person |
| `mk.py` | the steps for parts, markers, joints and simulations, made of `fm`'s words |
| `run` | copies a script over, runs it and brings back a sheet of pictures |
| `treadle.py`, `playback.py` | the practice piece, and how evenly it plays |
| `draw/` | the test drawings, group by group, and opening them all again |
| `up`, `sand`, `start`, `fresh`, `mine`, `nap`, `wake`, `stop`, `shot`, `hidden-display.sh`, `passwd` | the hidden display and the box around Wine |
