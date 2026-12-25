# Tools

Scripts that ran DANCAD3D 2.5G in DOSBox-X on a hidden display, and read its files. `EMU_HOST` stands for the machine that the emulator ran on, with the user if needed. They work in `~/tmp/dancad3d-learn` on both machines. That folder needs `c/DC25` (the installed program), `zip/` (the unpacked archive, drive A:) and `font.b85`: the shapes of the PC's 8 by 16 screen letters, for reading text off the screen. None of these are here.

| Script | What it does |
|---|---|
| `pc`, `boot.sh`, `dc.conf`, `hidden-display.sh` | `./pc 25000` starts the PC at that speed on hidden display :421. Create the file `stop` there to end it |
| `r` | runs a command there |
| `p`, `sheet.py` | gives Python lines to the running program, where `s` is DANCAD3D, and joins the pictures taken. It freezes the PC afterwards |
| `dclib.py` | keys, mouse, reading the screen, and the program's menus |
| `macs.py` | writes the macros that make, open, print and plot our drawings |
| `dcread.py` | reads `.3D` (both kinds), `.3DE`, `SET.3DE`, `.2D` and `.ASC` |
| `check.py`, `proj.py` | compare the formats with each other, and the 2D files with the turned 3D ones |
| `out.py` | makes and collects the plots and prints. Run it through `p` |
| `gate.py` | the practice piece with the time of every step. Run it through `p` with `SPEED=1` for a hand |
| `unprint.py` | draws a LaserJet or 9-pin print file as a picture |

`film/` has what made the film, in `~/tmp/dancad3d-film` on both machines:

| Script | What it does |
|---|---|
| `lines.py` | the keys for each line of the script. `film.py` has the parts they share |
| `take.py`, `film.sh`, `recorder.py` | do a take at hand speed and film the hidden screen, with the time of every key |
| `peek.py` | stills from the takes |
| `timeline.py` | which moment of which take goes with which sentence, and how close |
| `cut.py`, `cutit` | put the film together there, or make a sheet of stills. `cut.py` complains if a text screen is shown down to its bottom line |
| `flash.py`, `thin.py` | how often a place on the screen changes between light and dark. `thin.py` sees thin lines too |
| `distinct.py` | every different picture in a stretch of film |
| `hear.py` | compares what a speech recogniser hears with the script |
