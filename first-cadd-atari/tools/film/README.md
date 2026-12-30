Run inside `tools/box`; work folder `~/work/first-cadd-atari` (or set FC_WORK). Display :306.

1. `voices.sh`
2. `rehearse.sh --take`: fresh Hatari, one AVI per script line in `clips/`, paced by the emulated frames. The pointer is checked against the program's own X/Y readout (`ocr.py`).
3. `python3 -I cut.py`: `out/first-cadd-atari.mp4` (plays the recordings at 1.3x, shortens stretches where nothing changes; views in `layout.json`).

`reopen.py` loads the saved drawing after a restart; `stop.sh all` ends the emulator and display.
