# Butter print film tools

Set `FILM_WORK` to a private `tmp/oc-JOB` work folder and `OLDCAD_DATA` to the workshop root, and run everything in the box. Copy these files into `$FILM_WORK/tools`.

1. Unpack the program into `$FILM_WORK/guest` with `notes/tools/prepare.sh` (`BECKERCAD_WORK=$FILM_WORK/guest`). Make the folders `avi`, `voice`, `shots` and `takes`.
2. `python3 tools/narrate.py` makes the voice lines from `script.py`.
3. `bash tools/restart.sh` starts Hatari 2.6.1 on hidden display :294 with a blank B: disk (`run.sh`, ST with a 32 MHz CPU clock, EmuTOS 1.4, monochrome).
4. `python3 tools/perform.py` draws the whole thing, one AVI a line, recorded in emulated time.
5. `python3 tools/cut.py takes/film.mp4` fits each shot to its line, frames it and adds the voice.

`st.py` reads the ST's own mouse position and frame counter through Hatari's command FIFO, so the pointer lands where it is meant to and keeps a human pace even when the host is slow. The addresses are for this EmuTOS ROM. `do.py` runs single calls for trying things out.
