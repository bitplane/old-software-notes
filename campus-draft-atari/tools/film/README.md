# Film tools

Copy this folder to `tools/` inside a private work folder (the scripts keep their files beside it) and set `OLDCAD_DATA`
to the workshop root. Put `draft.prg`, `draft.rsc` (from USER_029.LZH), `output.prg`, `output.rsc` and `screen.sys`
(from USER_030.LZH) in `disks/`, and make `takes/`, `voice/` and `shots/`.

- `narrate.py` speaks `script.txt`, one WAV per line.
- `take.sh main` and then `take.sh output`, run inside `tools/box` (pass `OLDCAD_DATA` on with `env`): a fresh hidden Hatari,
  the whole drawing (or the preview in Campus Output) with `perform.py`, recorded with Hatari's own AVI recorder. All waits
  are counted in recorded frames, so a slow host changes nothing in the picture.
- `nice -n 10 python3 -B cut.py OUT.mp4` cuts both takes to the spoken lines, zooms and mixes.
- `sheet.py OUT.png PICTURE...` makes a contact sheet.
- `plot_png.py IN.PLO OUT.png` draws an HPGL or MP3200 plot file.

`camp.py` is the mouse and keyboard driver, `session.sh` starts and stops the emulator. Display :292 is fixed in both.
