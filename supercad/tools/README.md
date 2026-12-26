# Tools

Scripts that ran SuperCAD in Hatari with EmuTOS on a hidden display, and read its files. They work in `~/tmp/supercad-learn` on both machines, the one in front of you and the one that runs the emulator. Set `EMU` to the second one's ssh name. The folder needs `root/` (an unpacked Hatari), `dl/emutos/` (the free EmuTOS 1.3, 1024 KB), `tools/hidden-display.sh` (a function that waits for the display) and `work/st/c/` (the unpacked program, which is drive C: in the Atari, with its folders renamed to `ZEICHN.`, `EBENEN.` and `SYMBOLE.`). None of these are here.

| Script | What it does |
|---|---|
| `up`, `run`, `st`, `re`, `stop` | the hidden display :581, the box without network around Hatari, the Atari, a fresh start of the program, the end |
| `h.py` | mouse, keys and pictures, by the Atari's own dots. `cad.py` works the program: tools, settings, layers, symbols, files. It waits until the screen is still, because the Atari misses clicks while it fills |
| `b`, `v`, `x`, `bg`, `bgx`, `run1` | from the laptop: give single commands, run something there, run a script and fetch the results |
| `d_NAME.py` | makes the drawing NAME. `d_paar.py` makes the drawings with one line, `d_schwarz.py` the one on black, `d_kasten.py` the practice piece, `d_symbid.py` saves the layer of `symbole`, `d_zweidat.py` shows that two symbol files can't be saved |
| `reall`, `reo.py`, `rezoom.py` | open every file again after a restart and take its picture, `rezoom.py` in the normal view and zoomed in |
| `supercad.py` | lists `.ZNG`, `.BID` and `.SMD` files, checks every word and draws them. Run it with `python3 -I`. `-v` shows what's left behind names, `-o NAME.png` draws |
| `film/` | the film of the beehive box, see `../film-steps.md`. `hive.py` draws it, `film.py` records that, `check.py` works out every gap from the saved file, `sums.py` has the sums, the rest cuts the film and checks it. `check.py` looks for `supercad.py` in `~/tmp/supercad-learn/tools` |
