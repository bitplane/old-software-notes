# Recording and cutting the paddle film

The take starts with the blank Trailblazer window in the August 1995 package. The replay drives the DOS mouse and keyboard on a private Xvfb display. It saves the paddle in Trailblazer, opens the code in Transedit and returns to the saved drawing with F9. The opening view comes from the end of the editor session.

Use the workshop’s installed DOSBox-X, Xvfb, xdotool, ImageMagick, FFmpeg, unzip and the shared voice engine. The Python scripts use Pillow for reading captured screen pixels. Use your own work directory and one of this job’s assigned displays. Set `workshop` to the Old CAD workspace, `work` to the private film work directory, and `display` to the assigned hidden display. Use a fresh take name for each drawing and reuse it for the editor capture.

```bash
python3 narrate.py "$workshop" "$work"
python3 record.py "$workshop" "$work" "$display" take-1 drawing
python3 record.py "$workshop" "$work" "$display" take-1 editor
python3 reopen.py "$workshop" "$work/take-1" "$display"
python3 cut.py "$work" "$work/take-1" "$work/cnc-cad-cam-3.mp4"
```

[sequence.py](sequence.py) records the words, timings and actions by beat. The recording steps save the 800 × 600 lossless captures and the timing and position of each guest view under the take directory. The cut crops inside the DOSBox-X client throughout. It enlarges the coordinate prompts, the tip and the editor as the narration calls them out and skips the registration and communication setup screens. The voice runs at the workshop reference level of −16.5 LUFS.

The take’s drawing files are in `dos/PADDLE`. `reopen.py` saves the three pictures under `reopened`. The recording step checks the saved files against the plan’s reference drawings. It starts its own installed DOS drive with [the plan’s launcher](../plan/start.sh).
