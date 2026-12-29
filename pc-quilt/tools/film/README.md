# Making the PCQuilt film

[The spoken script](../script.txt) follows a live take in PCQuilt for Windows 1.0 Demo on Windows 3.1. The demo's splash says “updated July 1997.” The film starts on the editor, with the eight-division grid, four apple patches, horizontal flip, alternating repeat, size, colors and Draft Mode all performed in that session.

[Setup](../plan/setup.md) explains how to install a private VGA guest for DOSBox-X. [The drawing steps](../plan/steps.md) give the figures and positions for a manual replay. The plan's `tools/rehearse` can run that sequence without filming.

From a shell, set `FILM` to the film directory, `WORKSHOP` to the workshop root, `TAKE` to your private installed guest directory, `DISPLAY_NUMBER` to your assigned unused X display number without the colon, and `CAPTURE` to an empty directory in your work folder.

```bash
mkdir -p "$CAPTURE"
python3 "$FILM/scripts/narrate.py" "$WORKSHOP/shared/voice/speak" "$CAPTURE"
"$FILM/scripts/record.sh" "$TAKE" "$DISPLAY_NUMBER" "$CAPTURE"
python3 "$FILM/scripts/cut.py" "$CAPTURE" "$CAPTURE/pc-quilt.mp4"
```

- `narrate.py` renders each line in the workshop voice and writes the cue times and narration WAV.
- `record.sh` starts the hidden guest and closes it after capture. `take.py` records its own visible cursor and drives the actions in `actions.py` against the cue times. The raw take and the guest screenshots stay in the private work folder.
- `cut.py` crops the live capture to show the grid crossings, the layout fields, the Draft Mode message and the final quilt at readable sizes. It scales by nearest neighbor and makes the 1920 × 1080, 30 fps H.264/AAC delivery file.

The [drawing record](../../testdata/README.md) has the live editor still and the verified layout calculation. The border shown in the editor is schematic. Its intended width comes from the dialog.

The two Draft Mode edits in `cut.py` mark the first partial repaint and the first complete frame on opening and closing the preview. The cut holds the complete frame through the short repaint to avoid a flash. For a fresh take, check those two pairs of frame numbers, measured after the one-second recorder lead-in.
