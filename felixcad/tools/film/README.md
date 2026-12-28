# Recording the FelixCAD trough cover

These tools recreate the take from a blank drawing in FelixCAD 5 LT Second Edition. The film opens on a close view of the reopened cover. During the build, the cursor follows the live mouse actions and the app's own Zoom Window enlarges the cutout dimensions. The narration introduces the Windows version from 2011. Cue numbers in the script match the original plan, with cue 00 added for the opening and an on-screen reopen added for the handhold export. Reopening the cover in the export session hid its part instances and dimensions. Restarting FelixCAD restored their display in the same saved file.

## Set up

Use the private Wine copy described in [the setup plan](../plan/setup.md). Copy the scripts and `script.txt` to the root of that private work folder, next to the `wine` directory. The approved 32-bit Wine launch on this host used a detached session so the display and application stayed up for the full take. Use an assigned hidden display. The recording used `:1731` at 1280×800×24.

```sh
export DISPLAY=:1731
./session.sh start
```

Click **Start** on the evaluation prompt, wait for the splash to clear or click it, then dismiss **Startup Assistant**. Start on the main FelixCAD window without a drawing open. The title bar, toolbars, command line, and status line should fill the hidden screen. The New and Open toolbar icons are at (47,65) and (73,65). Verify that the private program folder has no drawings named `TROUGHCOVER.flx` or `HANDHOLD.flx` before the take.

## Record and render

Run from the work folder. `OLDCAD_DATA` can point to a different copy of the workshop if needed.

```sh
python3 narrate.py
python3 record.py takes/film --section build
# Close FelixCAD, run ./session.sh relaunch, then dismiss the startup screens.
python3 record.py takes/reopen --section reopen
python3 cut.py takes/film takes/reopen felixcad.mp4
python3 check.py felixcad.mp4 takes/review
```

`record.py` takes a new directory. It saves a 30 fps screen capture, per-cue reference frames and the capture timestamps for each line of narration. Keep the long recording command running for the full build and leave its display free for the recorder. The edit crops the opening preview to the canvas and fits the application proportionally to the 1920×1080 master. Chapter times come from the recorded cue boundaries. The audio uses the workshop voice normalized to about −16.5 LUFS. `check.py` decodes the master and makes a sheet of 20 actual video frames.

## Verify the drawings

The recording writes both native drawings to `wine/drive_c/FCAD5LT/`. Close FelixCAD, run `./session.sh relaunch` with the same display, and dismiss the startup screens. Run `python3 proofs.py takes/proofs` from the work folder to reopen both FLX files and capture pictures. The handhold is zoomed for its picture. Close FelixCAD again and run `./session.sh stop` to shut down the private session.
