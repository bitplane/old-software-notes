# JustCAD film tools

The tutorial was recorded from JustCAD 4.00 running in a private ReactOS guest. [The rehearsal plan](../plan/steps.md) identifies the LiveCD and describes the native menu operations. [The cue sheet](script.tsv) is the final narration script and gives the guest actions and close-up bounds for each spoken beat. Bounds are in guest pixels, in left, top, width, height order.

Run from a writable work folder with `repo` set to the workshop root, `scripts` set to this directory, `live_iso` set to the LiveCD from the plan, and `display_number` set to a free assigned hidden display.

```bash
python3 -B "$scripts/narrate.py" "$repo" take
python3 -B "$scripts/record.py" "$repo" take "$display_number" "$live_iso"
python3 -B "$scripts/cut.py" take justcad.mp4
```

The recorder saves the unscaled window capture and timestamps of the replay cues. It excludes the guest taskbar. The cutter keeps the pointer and controls visible during tool changes and uses close-ups for completed geometry and measurements. It uses the recording from the end of the session for the opening preview.

The capture session for the main take ended after lettering. A fresh guest ran the same drawing sequence before recording the save, reopen, final check, and preview. To reproduce this edit, prepare a fresh take directory with a copy of the original `voice/` folder, run `record.py` there with `--pickup-save`, then pass that directory to `cut.py --pickup`. If a capture stops before FFmpeg can finish its Matroska index, remux the usable portion with `ffmpeg -copyts -i take/take.mkv -map 0:v -c copy take/recovered.mkv`.

The recorder also saves the DXF and the outline Associate. Extract the three drawing files from `guest/drawings.raw` with 7-Zip. `run-file-check.sh` boots a writable copy of an existing disk on its own hidden display, and `drive.py` sends the plan's replay actions to that guest. `check-drawing.py` verifies the sizes, labels and exchange records of the files in the winder test-data folder.
