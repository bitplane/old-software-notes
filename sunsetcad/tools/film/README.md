# Recording the SunsetCAD drain board

The film follows the [SunsetCAD plan](../plan/README.md). The pointer and geometry were captured from the 1024 × 768 editor on a hidden Xvfb display. The drawing sequence starts with a new sheet. Wine stalled at Save As during the first take, so the save and reopen come from a second SunsetCAD drawing made by replaying the same commands. The completed sheets match pixel for pixel. The opening shot was recorded after that save and reopen and moved to the front. The framing enlarges the number fields, first fillet, and finished footer at their cues.

## Reproduce the take

Follow [the setup instructions](../plan/setup.md) to start the isolated editor, with a blank, maximized main window on an assigned hidden 1024 × 768 display. Start with Snap off and with `DRAINBRD.SSD` absent from the guest working directory. Supply the absolute working and workshop directories, and the display including its colon.

```bash
python3 narrate.py "$work" "$workshop"
python3 take.py rehearse "$work" "$workshop" "$display"
# Move the rehearsal's DRAINBRD.SSD aside, and start a new blank editor as above.
python3 take.py record "$work" "$workshop" "$display"
python3 cut.py "$work" "$work/sunsetcad.mp4"
python3 verify.py "$work/box/pfx/drive_c/SUNSET/DRAINBRD.SSD" "$workshop/programs/sunsetcad/new"
```

[script.tsv](script.tsv) has the spoken cues. The `opening` cue is performed last. `take.py` writes the screen capture, cue timings, and unedited snapshots into the work directory. If Wine briefly raises a debugger while entering the circle or opening the SSD, the take records the recovery interval. The cut holds the last clear editor frame over that interval and resumes with the actual drawing. The narration is mixed to about −16.5 LUFS. If a separate save pickup is needed, use `take.py prepare` to draw the sheet with shorter waits and `take.py record-tail` for the closing shots. The cutter joins the completed body cues to those pickup shots.

After the take, exit and restart SunsetCAD with the main window maximized, leaving the saved SSD in the guest working directory. Run `python3 take.py reopen "$work" "$workshop" "$display"` for the evidence screenshot. The checker compares the filmed SSD with the planned outline, holes, centerlines and lettering using the workshop SSD reader.
