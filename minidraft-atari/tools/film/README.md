# Making the film again

Run inside the box, with `OLDCAD_DATA` set to the workshop folder and `WORK` a job work folder. Display :307.

1. `voice.sh ../script.txt "$WORK/voice"`: one WAV per line.
2. `take.sh "$WORK" t1`: fresh emulator with AVI recording, `film.py` and `scene.py` do the drawing, paced in recorded frames. `--rehearse` leaves out the waits for the voice. Stills of each cue go to `$WORK/shots`.
3. `python3 cut.py "$WORK" "$WORK/t1" out.mp4`: zooms, title, narration and loudness.
