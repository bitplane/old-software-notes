# Recording the JIL2D tutorial

[narration.tsv](narration.tsv) is the spoken script, in cue order. The
first twenty cues show the drawing. The last four fit the sheet, save
it and reopen it. A vertical bar marks a cut between the two phrases
in a cue. The [plan](../plan/README.md) has the coordinate
construction and emulator startup steps.

The tools expect Python 3 with Pillow, Xdotool, ImageMagick and FFmpeg
with FFV1, x11grab, drawtext and libx264 support. They act on a dedicated
Hatari Xvfb display. The mouse in the recording is the Atari cursor.
Set `work` to the private session directory, `archive` to the workshop
root, `display` to the assigned display number and `state` to the
private launcher's session directory. Start JIL2D at READY on a fresh
sheet with the original settings and a drive without a previous
`WRENCH.DWG`.

From this directory, prepare the speech, record and save the drawing.

```bash
bash voice.sh "$work" "$archive"
python3 record.py "$work" "$display" "$state"
python3 export.py "$work" "$display" "$state"
python3 edit.py "$work" "$work/jil2d.mp4"
```

The release film joins captures from the same Atari session. The
second starts at the Geometry pad with `record.py … --first 12 --name
finish`. The third starts after reopening the drawing with
`record.py … --first 24 --name reopened`. Build that edit with
`edit.py … --continuation finish --continuation reopened`. Cue times
come from the recorder's JSON files. The editor uses the reopened DWG for the title, keeps
pixel edges sharp and levels the narration to −16.5 LUFS.

The recorder places the exact coordinates and demonstrates the
right-button icon pad with the live guest cursor. It copies the first
DWG save out of the guest drive before reopening. The exporter keeps
the first FIG, MON and PI3 saves and reopens their guest copies for
the reference pictures.
