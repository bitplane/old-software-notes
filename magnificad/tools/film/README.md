# Capturing and cutting the MagnifiCAD tutorial

This take builds the washhouse thermometer board from a blank MagnifiCAD 1.2 project. The mouse, palette, menus and requesters are the live Amiga application. The opening shot was recorded after reopening the completed drawing. The earlier handoff and launcher are in [plan](../plan/README.md).

Use a private working copy and an assigned hidden display. These coordinates are for the handoff launcher’s 1000 × 780 display and default MagnifiCAD PAL screen. The scripts need Python with Pillow and NumPy, FFmpeg, and the workshop’s FS-UAE, xte and narrator. They read the workshop as a source and write to the working copy and the specified render directory.

```bash
workshop=/path/to/oldcad-data
work=/path/to/your/film-work
scripts="$workshop/programs/magnificad/new/film/scripts"
export MAG_ROOT="$workshop" MAG_WORK="$work" MAG_DISPLAY=:1232
mkdir -p "$work"
cd "$work"
python3 "$scripts/narrate.py" "$workshop" "$work/voice"
```

Start `session.sh "$workshop" "$work" "${MAG_DISPLAY#:}"` in its own terminal. The work copy’s `system/MagnifiCAD/Drawings/` is the guest Drawings drawer. Move the four supplied demonstration files and icons out of that private drawer before the take so the saved board is the only row in the Open requester.

Starting from the blank project, run `python3 "$scripts/drive.py" reset` to calibrate the mouse. Record the script’s cues in order from `intro-app` through `end-board`, then record `intro-board` on the reopened drawing. Pass a first and last cue to `record.py` to record that inclusive range. Use short groups so you can inspect the resulting PNGs in `takes/` before continuing. The `--dry` switch exercises the same GUI actions and saves a still for each step. The layer number is entered without Return. Return in the name field adds the layer row. Close and reopen Layers to select the new row. Give the Amiga time to redraw each copy after committing it.

Run `python3 "$scripts/export_plot.py"` with the saved drawing reopened and both layers shown. This creates `system/MagnifiCAD/dial-board-plot.ps` in the working copy. The plot uses the output settings in the handoff. Verify the PostScript page and stop the private session with Ctrl-C when capture is done.

Run `python3 "$scripts/cut.py" "$work" "$work/render"` to create the MP4 and the cue timeline from the live captures and narrated lines. The edit enlarges the radius readout and the Element Information and Layers requesters. The Amiga menu strip is shown when a menu is held down.

Run `verify_drawing.py` with the project's `new/notes/read_mcad.py` and the take’s CD2 as its two arguments to check and print the measured geometry.

Run `python3 "$scripts/check_film.py" "$work/render/magnificad.mp4" "$work/render/timeline.tsv" "$work/contact.png"` to inspect one picture per cue and verify the stream format.
