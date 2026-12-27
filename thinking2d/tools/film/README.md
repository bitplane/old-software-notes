# Making the Thinking2D film

The [plan](../plan/README.md) gives the geometry, controls and Wine setup. The production narration is in [script.txt](../script.txt). Thinking2D was written by Mayank Malik. Gaurav Khandpur wrote its help, and Vishal Khatter advised on the engineering design tools.

Start a fresh 1120 × 840 private session with the plan's launcher. Use an assigned hidden display. A session starts on a blank drawing, and the script dismisses the startup tips and maximizes both windows. Use a fresh runtime directory for each run so the native file belongs to that take.

Run the launcher in its own terminal from the film directory. Use absolute paths for the workshop and work directory.

```bash
workshop=/data/gaz/tmp/oldcad-data
work="$HOME/tmp/oc-film-thinking2d"
film_display=:1172
mkdir -p "$work/session"
./plan/tools/start.sh "$film_display" "$work/session" "$workshop"
```

Use a second terminal with the same variables for the capture and cut.

```bash
./scripts/narrate.sh "$workshop" "$work"
python3 scripts/record.py "$film_display" "$work/session" "$work/capture" "$PWD/plan"
python3 scripts/cut.py "$work/capture" "$work/voice" "$work/thinking2d.mp4"
python3 scripts/check.py "$work/thinking2d.mp4" "$work/capture" "$work/review"
touch "$work/session/stop"
```

For an abbreviated rehearsal, run `actions.py` with the same arguments as `record.py` and add `--rehearse`. It saves stage screenshots with the actions paced faster. Rehearse in its own fresh session.

The capture includes the mouse, the actual drawing gestures and the program's replay. The cut removes the Save As and Open pickers and frames the Close command above the recent-files list. It uses crops for the menus, marks, measure dialogs and dimension labels, and enlarges the live status readouts. The opening and closing picture comes from the filmed drawing reopened at Last Step with the grid off. The width readout is held on the frame before the text pointer passes over it. The narration uses the workshop voice at length scale 1.13 and the reference Isoptikon film's loudness. The native output is at `session/prefix/drive_c/DRAW/piesafe.2d`, and the reopened picture is at `capture/piesafe-reopened.png`.
