Emulated-time filming (MAME apple2gs, in the box). Work folder ~/work/design-your-own-home-architecture
($W) with roms, roms2, run/boot.orig (Interiors disk 1), run/arch.orig (Architecture disk 1); eng.lua, q.sh, up.sh and
dn.sh go in $W/scripts, the rest in $W/film.

1. `voice.py` speaks lines.txt and writes len.json (on the host).
2. In the box: `take.sh` boots, `steps.py film` writes the step files, and MAME records p1, p2, p3, p3b, p4 (.avi, with
   the lines' marks and the pointer positions in .log). `steps.py snap` rehearses without recording.
3. On the host: `edit.py scan p1` (and the others), `edit.py seg 0` .. `seg 3`, `edit.py join` -> film.mp4. The edit
   drops still frames and hurries the machine's slow redraws while nobody is talking. The title picture is
   $W/shots/title2.png, taken by steps.py while the program starts again.

Traps: the rectangle's Info sizes follow the grid (set 6" first); a symbol takes a few seconds to appear, and a drag
made before that takes hold of whatever is under it.
