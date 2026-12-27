# Pump shed film tools

The drawing sequence starts in a blank English CYCAS 1.78 FFP session. The original [shooting plan](../plan/steps.md) lists the points, buttons and reference views. The recorded [narration](narration.txt) is split at the on-screen actions.

Run the [film launcher](../plan/run-film-cycas.sh) from the workshop root with a private session directory and a free assigned hidden display. The tools use the 1280×896 launcher layout. They require Python with Pillow and NumPy, Xdotool, FFmpeg with libx264 and drawtext, and the workshop's `shared/voice/speak`. Use Ghostscript and Matplotlib for the exchange previews.

- `draw.py` plays the named drawing steps. With `DISPLAY` set, run `python3 draw.py front walls door window tank dimension elevation isometry` after registration to rehearse. Inspect the result at each step with `--shots`. The 3D Hidden operation waits for its output requester.
- `production.py voice RECORDING --speak PATH/TO/speak` makes the voice clips. `production.py build RECORDING` records the construction, with the same steps paced to the clips, then saves the master. `production.py intro RECORDING` records the opening with the saved plan on screen.
- `cut.py RECORDING OUTPUT.mp4` corrects the Amiga pixel aspect ratio, cuts to a close-up during the jamb measurement, and edits around the file requester. For this film the last projection and save sequence was picked up on a second drawing session after the original emulator stopped. The editor can use a separate `finish` take from the Hidden output requester and an `outro` take on the saved drawing.
- `exports.py --help` lists the export and reopening actions. They operate on the private Amiga drawer `Work:Fixtures/` and use layer 0 for the model and layer 1 for the projection part and symbol.
- `verify-drawing.py PATH/TO/read_cycas178.py FIXTURES` checks the preserved native data. `preview.py FIXTURES --screens SCREENSHOTS` crops the CYCAS captures and reads back the exchange files for proof images. `check-film.py FILM REVIEW_DIR` checks streams and sound level and makes a contact sheet.

The cue timings from the distributed cut are in [timings](timings/). Raw recordings and emulator files stay in the private working folder.
