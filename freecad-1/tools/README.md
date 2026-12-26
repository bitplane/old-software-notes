# Tools for freeCAD 1

`EMU_HOST` stands for the machine that the program ran on, in Wine on a hidden display. The scripts expect a folder `~/tmp/freecad-1-learn` there.

| Script | What it does |
|---|---|
| `freecad1.py` | reads an `.asm`. `-s` summary, `-t` tree, `-l` every object, `-c` only check. `-p xy 6 FILE` draws the 7th saved place as SVG, with `-` instead of 6 the present one |
| `cmp.py` | lays that picture over the program's own and counts what doesn't match. Needs Pillow |
| `fm` | works the program by names: menus, clicks, fields, pictures. `HAND=1` is the pace of a person |
| `mk.py` | the steps for parts, markers, joints and simulations, made of `fm`'s words |
| `run` | copies a script over, runs it and brings back a sheet of pictures |
| `treadle.py`, `playback.py` | the practice piece, and how evenly it plays |
| `draw/` | the test drawings, group by group, and opening them all again |
| `up`, `sand`, `start`, `fresh`, `mine`, `nap`, `wake`, `stop`, `shot`, `hidden-display.sh`, `passwd` | the hidden display and the box around Wine |

## The film

These are in `film/`. `VOICE.onnx` and `VOICELIB` stand for the voice and its Python packages, which aren't here.

| Script | What it does |
|---|---|
| `take.sh`, `film.py`, `win.py` | records the display while the whole job is done, and writes down when each step began and ended |
| `near.py`, `flip.py`, `num.py` | three short pieces that were filmed on their own |
| `rounds.py` | collects every picture of a round from several rounds, so that the door moves evenly |
| `voice.sh`, `takes.py`, `pick.py`, `choose.py`, `settakes.py` | say each line several times and pick the one that a speech recogniser understood |
| `cues.py`, `plan.py`, `cut.py`, `film.sh` | which piece of the recording goes with which words, and putting it together |
| `flash.py`, `stills.py`, `hearfilm.py` | check the finished film for flashes, pictures and words |
| `door.py`, `compare.py`, `pins.py` | the door's path worked out with circles, compared with what the program saved, and how near the arms come to the bolts |
| `data1.py`, `data2.py` | the reference pictures and the exported curves of the test data |
