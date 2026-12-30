# Film scripts

Copy this folder to `scripts/` in a work folder that also has `emu/b-em` (see the b-em build in
`programs/nova-cad-bbc/new/notes/how-to.md`) and `unpack/knit.ssd` (from the zip in `original/`). Set `SHOP` to the workshop.

1. `narrate.sh` (outside the box): voices `script.tsv` (copy it from `../plan/`) into `wavs/`.
2. In the box, `python3 scripts/drive.py TAKE`: runs the whole session in b-em on display 319, records the screen with x11grab to
   `rec/TAKE.mkv` and logs keys and marks to `rec/TAKE.json`. Every key is confirmed on the screen before the next.
   `drive.py TAKE DISC.ssd` records only the reopening and editing, from a disc that already holds PATTERN.
3. `merge.py MAIN PICKUP OUT`: the film used `merge.py r3 p4 m` (the main take stopped at the second menu).
4. `python3 scripts/edit.py m OUT.mp4` cuts the film. `--plan` prints the timeline, `--stills DIR` writes check pictures.
   `sheet_marks.py TAKE OUT.png MARK...` shows the recording just before given marks.

The keycap beside the screen is drawn by `edit.py` from the key log, and timed to the moment the screen answers.
The author's name on the title picture is painted over, since films name nobody.
