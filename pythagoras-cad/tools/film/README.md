# Recording and cutting

Work folder `~/work/pythagoras-cad` in the box: `scripts/` (script, voice, capture, film, edit, run.sh), `tools/` (env.sh, start.sh, act.sh,
stop.sh), `pfx/` (copy of the Wine prefix, GrabPointer=N), points in `pfx/drive_c/draw/bank.txt` (= ../../testdata/film-bank.txt). Display :375, 1280x720.

    python3 scripts/voice.py                                   # narration lines
    tools/box timeout 590 bash <work>/scripts/run.sh r4        # fresh program, play and record take/r4.mkv and .json (5 minutes)
    python3 scripts/edit.py take/r4 pythagoras-cad.mp4         # zooms, narration, loudness

Traps: leave a drop-down menu with Escape twice (the first leaves the menu bar active); reach a submenu by moving level first, then down;
the sloped-area box is sometimes painted as noise, so film.py looks at it and asks again.
