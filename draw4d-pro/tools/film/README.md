# How the film was made

The program ran in FS-UAE (A1200, Kickstart 3.1) on a hidden display. The machine was too busy for a smooth live recording, so
`film.py` does the whole drawing with real mouse and key presses and logs a still after every step, every typed character and
every step of an open menu. `edit.py` puts the stills back together at the pace of the voice, 30 pictures a second, with the
program's own pointer (cut from the stills) moving between the logged positions, and zooms on the dialogs. Waiting times are cut.

- `launch.sh`: starts the emulator and the program (needs `start.sh`, `stop.sh`, `d2.py` from `../../notes/tools/` in `amiga/`).
- `pre.py`: closes the requester at the start and stops the spinning view.
- `film.py OUTDIR [FIRST [LAST]]`: the drawing, scene by scene (0 to 15), with `ui.py`, which checks after each click that something happened.
- `edit.py REC VOICE OUT.mp4`: the cut. `SHEET=150` in front writes a picture every 5 seconds instead.
- Voice: one file per line of `../plan/script.txt`, made with `shared/voice/speak`.
