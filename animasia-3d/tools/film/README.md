Emulated-time filming (MAME apple2gs, in the box), after the Design Your Own Home: Architecture film. Work folder
~/work/animasia-3d ($W): roms, roms2, run/sys.orig (System 6.0.4 disk), unz/ (program disk 1, unzipped),
run/data5.orig (blankpro.py 280 DATA, then bytes 01 AD E8 C0 4C 00 C5 at offset 0). eng.lua, q.sh, up.sh, dn.sh,
reset.sh, conv.py, blankpro.py, prodos.py go in $W/scripts, the rest in $W/film.

1. `voice.py` speaks lines.txt and writes len.json (on the host).
2. In the box: `take.sh` (about 3 minutes) boots, runs `steps.py` and records p1..p4.avi with the lines' marks and the
   pointer positions in .log. MAME is left stopped; scripts/dn.sh ends it and writes the data disk.
3. On the host: `edit.py scan p1` (and p2-p4), `edit.py seg 0` .. `seg 3`, `edit.py join` -> film.mp4.

Traps: a Control-drag to turn an object is lost unless the button is held a moment at both ends. Menu clicks made while
a solid view is still being drawn are lost. A click inside the case's outline picks the case unless an object made
earlier is under it, so the pendulum and pin are made first. The third box in Set Time is frames, not hundredths.
