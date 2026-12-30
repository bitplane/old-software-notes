# Replaying the take

Run these commands from the workshop root. The capture uses display :1550 in the shared workshop container. The emulator runs under `tools/sandbox`, and the script cleans up the emulator and its own Xvfb. The driver advances VICE in emulated time and records the VIC-II raster. It uses the joystick input shim from the program's exploration notes, so cursor placement still proceeds by joystick steps. The C64 program creates every model, bitmap and peripheral stream.

Set `ROM_DIR` to a folder **inside the container** with the four system ROMs named in `box-session.sh`. The prepare step extracts the archived program disk into the job's private copy.

```sh
film=programs/3d-graphics-drawing-board-c64/new/film
job=oc-film-3d-graphics-drawing-board-c64
box_work=/home/user/tmp/$job
tools/box bash "$film/scripts/box-session.sh" prepare "$ROM_DIR"
cat "$film/scripts/"{boot,curb-and-posts,roof-and-save}.actions |
  tools/box bash -c 'cat > "$1/record.txt"; exec bash "$2" record "$1/record.txt"' \
    _ "$box_work" "$film/scripts/box-session.sh"
tools/box bash "$film/scripts/box-session.sh" output "$PWD/$film/scripts/save-exports.actions"
tools/box bash "$film/scripts/box-session.sh" mps802 "$PWD/$film/scripts/mps802.actions"
tools/box bash "$film/scripts/box-session.sh" reboot "$PWD/$film/scripts/cold-check.actions"
```

`output` restores the snapshot taken just after saving the turned model. It connects printers only for this pass, because the original startup screen waits if a printer is present. Keep one capture, export or restart session active at a time. Replays use the working copy `session.d64`, so the `record` step starts from `master.d64` each time.

For the cut, copy `frames/` and `frames.json` from the box-backed job folder to the host edit folder. With the workshop Piper installation on `PYTHONPATH`, run the narrator, then the cut. The cut writes a timing sheet to the edit folder.

```sh
source_work=$HOME/work/$job
edit_work=$HOME/tmp/$job
cp -r "$source_work/frames" "$source_work/frames.json" "$edit_work/"
PYTHONPATH="$PWD/shared/voice/voicelib/python3.14/site-packages" \
  python3 "$film/scripts/narrate.py" "$edit_work/voice"
python3 "$film/scripts/cut.py" "$edit_work" "$film/3d-graphics-drawing-board-c64.mp4"
python3 "$film/scripts/collect.py" "$source_work" "$film/../testdata/yard-well"
```

The film trims disk waits. The opening preview uses the finished model from the take. The source raster is sampled during the joystick operations, with nearest-neighbor enlargement for the icon labels and coordinates.
