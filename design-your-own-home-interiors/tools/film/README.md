# How the film was made

The program ran in MAME's `apple2gs` without a window. `auto.lua` moves the mouse and presses the keys by the emulated clock and pipes
30 pictures a second (704 x 231, lossless) to ffmpeg, so a busy computer can't make it stutter. The pointer in the picture is the
program's own. `off`/`on` in the script leave out the time that the disk is being read.

1. `voice.py` speaks each line of `script.txt` (and the opening) and notes the lengths; `steps.py` makes the timed steps.
2. `take.sh` starts with a blank data disk and records the whole film in one take, with a log of when each line began.
3. `cut.py OUT.mp4` puts the opening over the finished picture, moves the picture detail by the `cam` lines, and lays in the voice.

`auto.lua`, `up.sh`, `fresh.sh`, `go2.sh` and the others are in `../../notes/tools/`; see `../../notes/how-to.md`.
