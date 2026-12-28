# Claris CAD film production

The opening uses a close-up from the end of the take. The rest follows the drawing from the blank sheet through the native save. Detail crops keep the Info panel, hatch settings and dimensions readable. The Macintosh clock and Finder indicators are covered in the wide view.

The recording is one live pass through Claris CAD. The drawing actions ran at about twice playback speed on the hidden display so the take could finish within the display session. The camera recorded 60 frames per second and the cut plays those frames at 30. Narration was recorded separately and aligned to the action cues.

## Rebuild the film

The workshop's [original plan](../plan/README.md) has the launch instructions and coordinates. Start a fresh guest, open Claris CAD to a new 100% drawing and confirm the guest window is 1000 × 740 at root position +12+14. Use an assigned display throughout. Run these from this directory with `WORK` set to the guest work folder and `FILM_DISPLAY` set to its hidden display.

```sh
./narrate.sh /path/to/shared/voice/speak "$WORK"
python3 take.py "$WORK" "$FILM_DISPLAY" --record --speed 2
python3 cut.py "$WORK" claris-cad.mp4
```

The take writes the screen recording and edit points to `footage/` in the work folder. The narration and timing cues are in `script.tsv`. The cut requires FFmpeg and ffprobe.

## Rebuild the exports

Cold-reopen the saved native drawing at 125% before running `export.py WORK DISPLAY FORMAT` for `stationery`, `pict`, `macdraw` and then `data`. The script uses the same display and leaves exports on the Unix volume. Object Data assigns ID 1 to the outer rectangle in memory. Answer **No** if asked to save that edit to the native drawing.

Quit Claris CAD and drag the native drawing from Macintosh HD onto Unix in Finder. See [Save and export](../plan/rehearsal.md) for the commands that preserve both Macintosh forks and the steps to reopen the results.
