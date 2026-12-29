# Tools for the Cyber Sculpt film
W is a work folder holding `tools/` (these files), `c/` (the Atari's C: with Cyber Sculpt), `cad/` (C: with CAD-3D 2.02), `wav/` and `run/`.
Call the scripts by W's path as the box sees it (`python3 $W/tools/film.py`), not through a symlink's target. Start with no TEAL files in `c/` or `cad/`, or they show in the file selector.

1. `gcc -O1 -shared -fPIC -o tools/feed.so tools/feed.c -ldl` (feeds mouse and keys to Hatari by picture number)
2. `python3 W/tools/voice.py SCRIPT.txt W/wav` - the voice lines and `len.json`
3. `python3 W/tools/film.py model`, `cp W/c/TEAL.3D2 W/cad/`, `python3 W/tools/film.py solid` - the two takes, recorded in the Atari's own time (`hat.sh`)
4. `python3 W/tools/cut.py W/cyber-sculpt-atari.mp4` - the film (`play.py`, `avi.py` and `shots.py` are used by the above)

`verts.py FILE.3D2` lists the points. `extra.py save|reopen|tmp|tmpopen` is not in the film: it saves the sections as TEAL.CS1 and section C as TEALC.TMP, and reopens the files.
