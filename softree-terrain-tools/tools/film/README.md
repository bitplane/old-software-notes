# Recording and cutting the farm-lane film

The source survey and original plan are in [plan](../plan/README.md). Use its metric Windows 3.1 guest and Apple LaserWriter on the `FILE:` port. The film was drawn from a blank document in Terrain 3.111B. In the label dialog, set the vertical offset and connector in Advanced first. Back in Labels, enter the angle and font size and confirm the dialog. Terrain refreshed those two fields when closing Advanced. It also restored the default 1 mm horizontal offset when opening Advanced. The filmed plan uses that offset.

The scripts use DOSBox-X, Xvfb, xdotool, ImageMagick, FFmpeg, Python with NumPy, Ghostscript, and the workshop voice. Use a private work folder and an assigned hidden display. In the commands below, set `film` to the film directory, `workshop` to the workshop root, `work` to the private work directory, and `display` to the assigned display. The optional fourth argument to `take.sh` is an installed DOS C drive, as described in [the plan](../plan/steps.md).

```bash
bash "$film/scripts/take.sh" "$film/plan" "$work/take" "$display"
python3 "$film/scripts/narrate.py" "$workshop/shared/voice" "$work/voice"
python3 "$film/scripts/edit.py" "$work/take/shots" "$work/voice" "$work/cut" "$work/softree-terrain-tools.mp4"
```

The capture script records the Windows guest and logs crop and speech cues on the same clock. It takes the opening from the reopened plan after filming the drawing. The editor places that shot first, cuts the redraw during File → Open, and sets the narration to the workshop's dialogue level. The final cue times are in the [script](../script.txt).

To prepare the fixture, preserve the matching TER and TLT, then reopen the distributed copy in a fresh guest, print it, save and retrieve its layout, and render the print file.

```bash
python3 "$film/scripts/drawing.py" terrain "$work/take/C/FILM" "$work/lane"
bash "$film/scripts/export.sh" "$film/plan" "$work/exports" "$display" "$work/lane"
python3 "$film/scripts/drawing.py" exports "$work/exports" "$work/lane"
```
