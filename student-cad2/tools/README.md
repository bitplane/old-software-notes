# Tools

Scripts that ran STudent-CAD2 3.5d in Hatari with EmuTOS on a hidden display, and read its files. They work in `~/tmp/student-cad2-learn` on both machines, the one in front of you and the one that runs the emulator. Set `EMU` to the second one's ssh name. The folder needs `root/` (an unpacked Hatari), `dl/emutos/` (the free EmuTOS 1.3, 1024 KB) `tools/hidden-display.sh` (a function that waits for the display) and `work/st/c/` (the unpacked program, which is drive C: in the Atari). None of these are here.

| Script | What it does |
|---|---|
| `up`, `run`, `st`, `re`, `stop` | the hidden display :581, the box without network around Hatari, the Atari, a fresh start of the program, the end |
| `h.py` | mouse, keys and pictures, by the Atari's own dots. `cad.py` works the program in its own units: tools, settings, macros, files |
| `r`, `b`, `x`, `bg`, `run1` | from the laptop: give single commands, run something there, run a script and fetch the results |
| `d_NAME.py` | makes the drawing NAME. `d_name.py`, `d_name2.py` and `d_name3.py`, `d_als.py`, `d_five.py` and `d_pick.py` are tests of the save error, of five drawings and of clicking. `d_reopen1.py` to `d_reopen9.py`, with `reo.py`, open the drawings again after a restart, four at a time, take their pictures and print two |
| `student-cad2.py` | lists `.ZEI` files, checks every byte and draws them. Run it with `python3 -I`. `-v` shows addresses and leftovers, `-o NAME.png` draws |
| `hallbase.py`, `d_saal.py`, `d_fuellung.py`, `d_rea.py`, `d_reb.py` | the hall with one row, the chair, table and row as files, the three missing fillings, and opening all of them again |
| `film/` | the film of the hall. See `../film-steps.md` |
| `prn2png.py` | draws a print file for the Taxan KP-810 |
