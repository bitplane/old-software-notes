# Recording and cutting the cradle tutorial

[The plan](../plan/steps.md) documents the geometry, layer setup and interface coordinates. [The script](../script.tsv) has one row per shot with its framing, target duration and narration. The cut increases a shot’s duration when the narration needs more time. The film is assembled from the live Amiga screen on private Xvfb displays. The opening shows the rehearsal sheet. The construction starts from an empty part.

From a private working directory, start the [plan launcher](../plan/run-film.sh) with an empty session directory and your assigned display number. Use the rehearsal reference for the opening session and an empty installation for the construction. Let the startup notices clear before recording. The recorder uses FFmpeg, a C compiler with the X11 headers, xdotool, ImageMagick, NumPy and Pillow.

```sh
FILM_DISPLAY=:DISPLAY /path/to/film/scripts/draw.sh setup
python3 /path/to/film/scripts/record.py :DISPLAY rushes build
```

To record sections individually, replace `build` with consecutive shot names from the script. Each section expects the preceding drawing state. Record `open-shot` separately with the plan reference open. Run `draw.sh save` while the finished sheet is active. Use another private session to reopen it and run the modes in `exports.sh`. The first set of exports uses the presentation layers. Run `unclip` once to turn off **Tools → Ansicht-Clipping** before printing. Run `def` to turn on the model layers as well, then `model` and the 3D transfer modes.

```sh
/path/to/film/scripts/narrate.sh /path/to/workshop narration
python3 /path/to/film/scripts/cut.py /path/to/film/script.tsv rushes narration edit dynacadd-amiga.mp4
```

The C capture helper reads the intended screen rectangle through XGetImage. X11 screen capture through shared memory returned black frames in isolated processes on this host. The affected takes were rerecorded. The cut keeps the guest cursor, uses closer crops for the finished sheet and clearance, and uses the workshop narrator with loudness set to −16.5 LUFS.

The build footage spans several takes of the same geometry. One emulator stopped before the final save. The delivered native files came from the completed replay of that build, followed by a cold reopen. The disk outputs use the reopened drawing. The 3D transfers use the same saved model from before the final lettering adjustment.
