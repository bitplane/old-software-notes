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
