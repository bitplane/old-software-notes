# Tools for the chopper-plate film

Copy this folder into a work folder as `WORK/tools`, unpack the program to `WORK/c`, make the voice lines in `WORK/voice/NN.wav` with `shared/voice/speak` from `../script.txt`, and set `OLDCAD` to the workshop root (inside the box too).

1. `session.sh start` (inside `tools/box`): Hatari on hidden display :308, AVI recording to `WORK/takes/take.avi`.
2. `PROG=film.py tools/go`: the whole take, timed in recorded frames; writes `takes/timeline.tsv`.
3. `python3 -B cut.py`: zooms, narration, `out/technobox-drafter-atari.mp4`. It reads `takes/take2.avi` and `takes/timeline2.tsv` (rename the take to these).

`draw.py` has the drawing steps, `hand.py` the mouse and keyboard. Never leave a `WORK/recording` file from an earlier session: the script would wait on a dead recording.
