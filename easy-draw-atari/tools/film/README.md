# Egg-carton film tools

Use the private workshop work folder for captures and edits. The scripts use the supplied Hatari launcher in [plan](../plan/steps.md), Python 3.14, FFmpeg, Xvfb, xdotool and ImageMagick. The batch narration loads the same model as `shared/voice/speak`. [The recorded script](../script.txt) uses one cue per WAV.

Run from the workshop root. Use free displays assigned to your session. The example shows a continuous body take and a separate opening.

```sh
film=programs/easy-draw-atari/new/film
work="$HOME/tmp/oc-film-easy-draw-atari"
python3 "$film/tools/record.py" --voices "$work/narration" --narrate
"$film/tools/session.sh" 1283 "$work/steady" "$work/narration" body
mkdir -p "$work/opening/c"
cp "$work/steady/c/EGGLABEL.GEM" "$work/opening/c/EGGLABEL.GEM"
"$film/tools/session.sh" 1284 "$work/opening" "$work/narration" opening
python3 -B "$film/tools/cut.py" --body "$work/steady/capture" --opening "$work/opening/capture" \
  --voices "$work/narration" --work "$work/edit" --output "$work/easy-draw-atari.mp4"
python3 "$film/tools/check.py" "$work/easy-draw-atari.mp4" "$work/steady/c/EGGLABEL.GEM" \
  "$work/edit/timeline.tsv" "$work/check"
```

Use `rehearse` instead of `body` with a fresh private take directory to keep step-by-step screenshots. The finished drawing uses the GEM written by File → Save in the body take. The capture also records File → Load → Replace, then takes the full-size screenshot from the reopened document. The opening uses a fresh emulator and the same file.

## Resuming a take

The finished cut combines an uninterrupted recording through cue 03d with three recordings from Hatari memory snapshots. The resumed ranges are 04a–05b, 05c–06c and 06d–08b. The snapshots keep the unsaved drawing, settings and selection in the editor. Build the first snapshot by running through 03d in rehearsal mode. Keep the same private Atari C: directory for every restore.

- Set `EASY_LAST_CUE` and `EASY_STATE_NEXT` to stop on a cue and write a snapshot after the capture.
- Set `EASY_STATE_PREVIOUS` and `EASY_FIRST_CUE` to restore the saved state and start on the following cue. Use different paths for the loaded and saved snapshot.
- Set `EASY_CAPTURE_DIR` for each body recording. Pass each of those directories to `cut.py --body`, oldest first. The opening is a separate recording of the saved GEM.
