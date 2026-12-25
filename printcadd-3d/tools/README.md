# Tools

Scripts that ran PrintCADD 3-D 1.09 in DOSBox-X on a hidden display, and read its files. `EMU_HOST` stands for the machine that the emulator ran on, with the user if needed. They work in `~/tmp/printcadd-3d-learn` on both machines. That folder needs `c/PC3D` (the unpacked program), `c/W` (our drawings) and `font8.json`: the shapes of the PC's 8 by 8 screen letters, for reading text off the screen. None of these are here.

| Script | What it does |
|---|---|
| `pc`, `boot.sh`, `pc.conf`, `hidden-display.sh` | `./pc 25000` starts the PC at that speed on hidden display :431. Create the file `stop` there to end it |
| `p`, `sheet.py` | gives Python lines to the running program, where `s` is PrintCADD, and joins the pictures taken. It freezes the PC afterwards. `T` is the time limit, `SPEED=1` a normal hand |
| `peek` | a picture of the screen while something runs |
| `pc3lib.py` | keys, mouse, reading the screen, and the program's menus. It grew while we learned: where a name is defined twice, the last one counts |
| `get` | fetches drawings and lists them |
| `gvf.py` | lists a `.GVF`. `-h` adds the header |
| `proj.py` | works out from a file where its lines are on the screen, and compares that with a picture of the program |
| `pfl.py` | draws a print file |
| `hpgl.py` | draws a plot file |
| `steps/` | the lines that drew our drawings, for `p`. Some have false starts in them |
| `film/` | the film: `take.txt` is the whole recording as lines for `p`, `ovenlib.py` the shapes of the oven, `low.txt` the oven with the low door, `timeline.py` which moment goes with which sentence |
