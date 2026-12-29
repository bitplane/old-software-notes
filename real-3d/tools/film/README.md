# How the film was made

The program runs in FS-UAE on a hidden display, as `../../notes/how-to.md` says (A4000/040 with JIT). The picture is stop motion: `cam.py` moves the pointer a little, waits until the Amiga has redrawn, and keeps that picture. So the pointer, rubber bands, menus and messages are the program's own, and a busy machine doesn't make it jerk. `Xvfb -fbdir` keeps its screen in a file, which makes each picture quick to read.

- `start.sh`, `stop.sh`, `drive.py`, `build.sh`, `go.sh`: start afresh, as in the notes.
- `cam.py`, `lib.py`: pointer, clicks, menus, keys; `F`, `S`, `T` turn program units into screen positions in the front, side and top views.
- `film.py`: the whole job. Without an argument it is a rehearsal, with `film` it records `takes/take.mkv` and `take.json`.
- `lines.py`, `say.py`: the words, and the voice lines with their lengths.
- `make.sh record`, `cut`, `copy`: the three steps as one command each.
- `edit.py`: every part lasts as long as its work or its words, whichever is longer; spare time goes into the rests between clicks. It adds the zooms and the sound. The traced picture filled in over about a minute and is shortened.

What to know when driving it: clicking a level's name at the top of the list first makes that group the current object (then `c` copies all of it), and a second click goes up one level. A plain click in a view sets the coordinate that the other view can't show, so click in the top view first to choose the depth.
