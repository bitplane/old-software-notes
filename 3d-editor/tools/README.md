# Tools

Scripts that ran 3D Editor 2.16 on RISC OS 5.30 in RPCEmu, on a hidden display, and that read its files. `EMU_HOST` stands for the machine that the emulator ran on, with the user if needed. They work in `~/tmp/3d-editor-learn` on both machines. There, that folder needs `work/rpc/` (the emulator with its ROM and `hostfs/`, see `how-to.md`) and `root/` (the Qt libraries, if the system has none). None of these are here.

| Script | What it does |
|---|---|
| `3d-editor.py` | reads scenes to the last byte and lists them. `-v` adds the points and the leftover bytes. `-p VIEW OUT.png FILE` draws one |
| `compare.py`, `exports.py` | check the reader against the screen, and against the QRT, BAU and Draw exports |
| `arcfs.py` | unpacks an ArcFS archive, with the file types behind commas |
| `run`, `stop`, `pause`, `fresh`, `hidden-display.sh` | start, end, freeze and restart the emulator |
| `boot.sh` | makes the Acorn start in 1024 by 768 with 3D Editor and two folders open |
| `a.py`, `ac` | mouse and keys. `SPEED=1` is a normal hand. `ac` does it from the other machine |
| `ed.py`, `e` | the same in terms of the program: tools, planes, colours, saving, exporting |
| `make.py`, `mk` | draws the test scenes, with their exports and pictures |
| `stools.py` | the practice piece, with the time of every step |
| `tries.py` | smaller questions: merging, picking, previewing, what makes it hang, opening everything again |
| `pull`, `collect.py` | fetch the files, and put them together for the test data |

`film/` has what made the film, in `~/tmp/3d-editor-film` on both machines. `f.py` to `sim.py` belong in its folder `steps/`, and the script in `plan/`. The voice isn't here.

| Script | What it does |
|---|---|
| `f.py` | the helpers: outlines, planes, colours, the viewer, Preview |
| `film.py`, `rf` | one function for each step of `film-steps.md`, and how to run them |
| `take.py`, `recorder.py`, `rt` | a take at hand speed, with the hidden screen filmed and the time of every key |
| `data.py`, `refs.py` | the two scenes on the way, and the pictures and exports of a saved scene |
| `check.py` | compares a saved scene with the plan |
| `sim.py` | what Preview will show, worked out before drawing it |
| `sums.py` | the sizes, the eyes and what they see |
| `mksteps.py` | writes `film-steps.md` |
| `timeline.py`, `cut.py`, `cutit` | which piece of which take goes with which sentence, and the film from it |
| `flash.py`, `thin.py`, `white.py` | look for flashes: per place, for small spots, and for the whole screen |
| `distinct.py` | every different picture in a stretch of film |
| `hear.py` | compares what's heard with the script |
