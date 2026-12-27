# Recording the MetalMan chute

`script.tsv` contains the spoken lines, the length of each beat in seconds and the edit framing. `timeline.tsv` gives the final cue times. The chute was built from a new sheet in one session. The recording resumed at the operation list after the display settings were applied. The opening was recorded afterward on the completed part. Each close-up comes from the live recording, including the two status-strip enlargements.

Use a private working directory and a free hidden display. The production display was `:1004`. These commands assume the original workshop installation and narrator are available locally. Run them from the working directory, with `TOOLS` pointing to this scripts directory and `MM_REPO` pointing to the workshop.

```bash
export MM_DISPLAY=:1004
cp -a --reflink=auto "$MM_REPO/programs/metalman/setup/box/pfx" prefix
```

In separate terminals run `"$TOOLS/session.sh" display`, `"$TOOLS/session.sh" wm`, and then `"$TOOLS/session.sh" wine`. Keep the sessions alive. Wine runs inside Bubblewrap with the private prefix, temporary directory and hidden X socket. This host required approval for the Wine launch because its standard command sandbox blocks one of the calls used by 32-bit Wine. The capture uses XGetImage and XFixes with a 1024 × 768, 24-bit Xvfb source. It needs NumPy, FFmpeg, xdotool, xwininfo, xrefresh and ImageMagick's `import` for the evidence PNGs.

```bash
python3 "$TOOLS/narrate.py"
python3 "$TOOLS/record.py" take
python3 "$TOOLS/record.py" take --opening
python3 "$TOOLS/cut.py" take metalman.mp4
```

Start the build recording from MetalMan's empty main window. Run the opening command while the completed part is still in Design. `record.py` can also run with `--rehearsal` for a quick check of the buttons, positions and folded report. Restart with a fresh copy before the full take. After the opening, stop the three terminal sessions you started. The operation geometry and output limits are described in the [drawing record](../../testdata/README.md).

To check a cut and generate contact sheets, run `python3 "$TOOLS/check.py" metalman.mp4 take/timeline.tsv qc`.
