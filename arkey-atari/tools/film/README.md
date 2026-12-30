# Recording and cutting ARKEY

Run from the workshop root. The film uses the project-local ARKEY driver and EmuTOS 1.4 in Hatari. The driver sends mouse and keyboard input to a 640 × 400 monochrome window on Xvfb. Hatari runs through `tools/sandbox` with the network disabled. The original disk stays in place.

```sh
film=programs/arkey-atari/new/film
work=~/work/arkey-atari
recording=~/work/arkey-atari/run2

tools/box bash "$film/scripts/session.sh" start
tools/box bash "$film/scripts/session.sh" capture
"$film/scripts/narrate.py" "$work/voice"
"$film/scripts/cut.py" "$recording" "$work/voice" "$work/edit" "$film/arkey-atari.mp4"
"$film/scripts/check.py" "$film/arkey-atari.mp4" "$work/edit/movie-timing.json" "$work/check"
tools/box bash "$film/scripts/session.sh" stop
```

The take starts from a fresh program. `session.sh restart` boots it again for a retake. Use an empty job-local output set before repeating the Save Degas and Save Hidd steps, since ARKEY may ask before overwriting. The take writes `MOUNTPLN.PI3`, `MOUNTSTP.lin` and `MOUNTSTP.pln` under the job's `c2` drive. The matching screen shots are under `run2/shots`.

`plan/script.tsv` contains the narration and the timed input. The capture script records the active window with its Atari cursor and logs the actual scene boundaries. The cut reframes the coordinate readout, plan and final view, pads the picture to 1920 × 1080, and places each narration line at its scene mark. The check script makes a local contact sheet.

If the command session has a limit shorter than the take, start the recorder with its standard input closed and its output redirected inside the box.

```sh
tools/box bash -lc '
    setsid programs/arkey-atari/new/film/scripts/session.sh capture </dev/null \
        >"~/work/arkey-atari/run2/take.log" 2>&1 &
'
```

`run2/take-timing.json` appears after the recorder finishes. Use the raw `run2/shots` files for evidence of what the app showed. The existing `new/notes/tools/pi3.py` and `lin2svg.py` open the screen picture and projected view for the test data.

For the released cut, the ending was captured again from `angle` in the same drawing at 48 degrees. After restoring the plan view with the established eye and target, the recorder used `capture --from-scene angle --stem ending`. Cut with `--retake "$recording/ending-timing.json"` to use that ending.
The edit holds on the File menu long enough to read the disabled Save Draw entry, then ends on an unobstructed frame captured during the same closing sequence.
