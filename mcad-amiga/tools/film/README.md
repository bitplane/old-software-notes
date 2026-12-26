# mCAD film tools

The film was captured on a hidden Xvfb display using the workshop's private
FS-UAE launcher. The recorded work uses the real mCAD mouse pointer,
menu selections and drawing previews. The opening was recorded at the end
of the shoot, after reopening the take's saved drawing in a fresh editor. The edit corrects the
horizontal stretch of the captured view and adds close crops and inch
labels where the sizes are discussed.

Run from the workshop root. Use a fresh private runtime path and your
assigned, free display. Keep the launcher alive until capture and export
have finished. On a shell tool with separate terminal modes, use a
persistent terminal for the launcher.

```bash
film=programs/mcad-amiga/new/film
runtime=/path/to/private-take
display=885

programs/mcad-amiga/new/run-hidden.sh "$display" "$runtime"
```

Once mCAD is open, run these in a second terminal. The application must
start with a blank editor and its default grid.

```bash
sed -i '2cResults:VANE.prn' "$runtime/system/mCAD.prtdef"
PYTHONDONTWRITEBYTECODE=1 python3 "$film/scripts/narrate.py" "$runtime" --speak shared/voice/speak
PYTHONDONTWRITEBYTECODE=1 python3 "$film/scripts/record.py" "$runtime" --display "$display"
PYTHONDONTWRITEBYTECODE=1 python3 "$film/scripts/export.py" "$runtime" --display "$display"
PYTHONDONTWRITEBYTECODE=1 python3 "$film/scripts/cut.py" "$runtime" "$runtime/mcad-amiga.mp4"
PYTHONDONTWRITEBYTECODE=1 python3 "$film/scripts/check-film.py" "$runtime/mcad-amiga.mp4"     "$runtime/timeline.tsv" "$runtime/contact-sheet.png"
```

For a reopen pickup, copy the native save to `output/VANE.cad` in a
second private runtime. Start a blank editor there and run `record.py`
with `--pickup`. The pickup runtime needs a copy of the first runtime's
`audio/` directory. Pass the second directory to `cut.py --pickup` when
cutting the original runtime. This is how the delivered film was cut.
Run `export.py` on the pickup runtime after the reopening. The part
export removes the overlapping outline from the current view after the
full drawing and device files have been written.

The saved drawing and streams are in the runtime's `output/` directory,
and the part is `system/Part/strap-holes`. The two native screenshots are
`VANE.png` and `strap-holes.png` directly in the runtime. Run
`previews.py` on a directory laid out like the delivered vane fixtures to
check the native structure and regenerate the HP-GL and printer previews.
Its `--reader` argument is the directory containing `read_mcad.py`.

`script.txt` is the recorded narration by cue. `timeline.tsv` gives the
film times for each cue. The capture marks are in the runtime’s `take.json`. Times use seconds. The original
rehearsal and drawing directions are in [plan](../plan/steps.md).
