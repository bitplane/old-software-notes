Emulated-time filming (MAME apple2gs). `voice.py` speaks lines.txt and writes len.json; `steps.py film` makes the step files, in which
every line lasts at least as long as its words; `../../notes/tools/q.sh` plays them while MAME writes an AVI; `edit.py` puts the lines
at the marks in the .log files, moves the camera and joins the film.
