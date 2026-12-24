# Tools

Copies of the scripts that worked DESI-III. They are for reference and won't run as they are. `EMU_HOST` is the machine that DOSBox-X ran on, under a hidden display.

| File | What it does |
|---|---|
| `desi_din.py FILE [-l]` | reads a `.din` or `.bin` drawing file and lists what's in it. This one runs anywhere |
| `plt2png.py FILE.PLT OUT.png` | draws a plot file of the program |
| `check_plot.py NAME.DIN NAME.PLT` | measures how far the reader's lines and arcs are from the plotted ones |
| `pair.py ASC DIN` | finds each number of the text export in the binary export of the same drawings |
| `studio.py` | reads the program's screen and moves its mouse: menus, lists, typed positions, exports |
| `p`, `pp`, `bg`, `r`, `pull`, `fresh` | run a script in the emulator, fetch pictures and files, restart the PC |
| `drawing-scripts/` | the scripts that made the test drawings, with `prelude.py` put in front of each |
| `film/` | the film of the round window. `film.py` draws it, with `prelude.py` in front, and records it. `sayall.py` speaks the script, `still.py` finds where nothing moves, `blocks.py` and `cut.py` put the film together, `flash.py` counts flashes and `names.py` lists every word that the program shows in it |
