# Tools

Scripts that ran DesignCAD 3D MAX 12 on a hidden display and read its files. `EMU_HOST` stands for the name of the machine that the program ran on. They expect the folder `~/tmp/designcad-learn` there and here, and a script `hidden-display.sh` that checks that the hidden display is up.

| Script | What it does |
|---|---|
| `up` | starts the hidden display (:261, 1024x768), a window manager and `keep-pixels.py` |
| `keep-pixels.py` | keeps what's behind a menu from turning black, and lifts the option boxes above the main window |
| `sand` | runs a command in a box: no network, no home folder, its own Wine prefix. It uses the changed `ole32.dll` that the GammaCAD notes describe |
| `start`, `stop`, `mine` | start the program and note it; stop it; list only our own processes |
| `begin` | stops, starts, clicks Try It and joins the automation |
| `serve`, `serve.js`, `js`, `lib.js` | give JScript lines to the program's automation. `a` is the program. `lib.js` saves a drawing in every format |
| `m`, `r`, `shot`, `dshot`, `mont` | mouse and keys; the same and then a picture; a picture; a picture of one box; several pictures in one |
| `putb`, `mk`, `bis` | copy macros over; run one, save it in every format and take its picture; find the command that a macro sticks on |
| `dcdump.py`, `dcobj.py` | list the tags of a `.dcd` or `.dc` file; one line for each object |
| `pickset.py` | picks the drawings worth keeping |
| `drawing-scripts/make.py` | writes the macros that made the drawings in `../drawings` |
