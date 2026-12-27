# Making the Aegis DRAW 2000 film

`record.py` performs the visible mouse and keyboard actions in a private Amiga session and logs when each line of narration begins. It records the opening separately using the reopened drawing from the completed take. `cut.py` joins the shots, cuts in closer for the hanger and both dimension labels, and matches the voice level to the workshop's Isoptikon film. The [timed narration](../script.md) follows the completed cut.

## Recording and cutting

From the workshop root, set `REPO=$PWD` and `WORK` to the absolute path of an empty private work folder. `N` is the assigned X display number without the colon. Put `SCRIPTS` and `PLAN` on absolute paths as below. Leave the launcher running while you work from a second shell.

```sh
SCRIPTS="$REPO/programs/aegis-draw-2000/new/film/scripts"
PLAN="$REPO/programs/aegis-draw-2000/new/film/plan"
"$PLAN/start.sh" "$WORK" "$N"
```

In the second shell, `cd "$WORK"`, set `REPO`, `WORK`, `SCRIPTS`, `PLAN` and `N` as above, and run the commands below. `boot` expects the Workbench icons to be visible. Check the screenshot for the untitled DRAW 2000 sheet before recording.

```sh
export DISPLAY=":$N" DRAW_DISPLAY="$N" XAUTHORITY="$WORK/run/Xauthority-$N"
"$PLAN/actions.sh" boot
tools/ui shot ready-to-record
for take in drawing opening; do
    python3 "$SCRIPTS/record.py" prepare "$take" --directory "takes/$take" --speak "$REPO/shared/voice/speak"
done
python3 "$SCRIPTS/record.py" record drawing --directory takes/drawing --speak "$REPO/shared/voice/speak"
python3 "$SCRIPTS/record.py" record opening --directory takes/opening --speak "$REPO/shared/voice/speak"
python3 "$SCRIPTS/cut.py" "$WORK" "$WORK/rendered"
```

## Files from the drawing

Cold-reopen the native file using the [screen directions](../plan/steps.md#09--save-and-display-the-result). Turn off the grid and hide B0 if visible. Verify both dimensions and take a screenshot before running the clean exports. The `part` stage groups a disposable view, so leave the saved native drawing on disk as it is. Use the [part rehearsal steps](../plan/rehearsal/README.md) to check the grouped part on a fresh sheet.

```sh
python3 "$SCRIPTS/exports.py" clean "$WORK/exports"
python3 "$SCRIPTS/exports.py" part "$WORK/exports"
python3 "$SCRIPTS/exports.py" collect "$WORK/exports"
python3 "$SCRIPTS/plot-previews.py" "$WORK/exports"
```

`plot-previews.py` uses Pillow to draw the move and draw records from the device streams, as a check of the plotted geometry. Use `ilbmtoppm -adjustcolors` to decode the exported ILBM. Stop the private emulator and display with `printf 'stop\n' > run/control`.
