# Tools

Scripts that ran GammaCAD PRO 3.00 on a hidden display and read its files. `EMU_HOST` stands for the name of the machine that the program ran on.
They expect the folder `~/tmp/gammacad-learn` there, and a script `hidden-display.sh` that checks that the hidden display is up.

| Script | What it does |
|---|---|
| `up` | starts the hidden display (:221, 1024x768) and a window manager |
| `sand` | runs a command in a box: no network, no home folder, its own Wine prefix |
| `fix-wine-ole32.py` | makes a private copy of Wine's `ole32.dll` that GammaCAD can save with. See `how-to.md` |
| `fix-wine-comdlg32.py` | makes a private copy of Wine's `comdlg32.dll` whose font box isn't empty. `sand` puts both copies and a private folder of fonts in place |
| `start` | starts GammaCAD the usual way, without automation. Counts the uses |
| `laser.reg`, `laser.ppd` | a pretend printer, so that GammaCAD shows its page |
| `serve`, `serve.js` | start GammaCAD through its automation and wait for commands. Counts the uses |
| `do` | gives JScript lines to it. `a` is the program and `v` is the drawing |
| `run` | runs a file of drawing scripts, with a picture after each |
| `m`, `e` | mouse and keys. `e` also knows the names of the menu items |
| `shot`, `stop`, `mine` | take a picture; stop the program; list only our own processes |
| `gc1rec.py` | lists the records of a 2.x or 3.00 drawing (it needs `gc1dump.py` beside it) |
| `gc110.py` | the same for 1.10 |
| `cmp110.py`, `hdrdiff.py` | compare a 1.10 drawing with its conversion; compare two headers |
| `hlptext.py` | gets the words out of a Windows help file |
| `film/` | the mouse and keyboard scripts of the film, the script that cuts it, one that looks for flashing, and `open-all.py`, which opens files and takes their pictures |
| `drawing-scripts/` | what made the drawings in `../drawings` |
