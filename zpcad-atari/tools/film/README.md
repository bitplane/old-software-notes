# Recording the ZPCAD tutorial

`../plan/script.json` holds the narration and the operator's cues. Cue offsets are seconds from the beginning of that scene's spoken line. A step beginning with `=` types a ZPCAD command and presses Return. A pair of screen coordinates clicks the Atari screen. The prefix `m` moves the mouse and `r` right-clicks. `drive.py` and `go.py` adapt the pointer driver from the ZPCAD workshop notes to this film's display.

Use display :1550. On the host, run `python3 narrate.py WORK` to make the workshop narration and write the cue sheet. In the workshop box, run `shoot.sh prepare WORK`, `shoot.sh display WORK` and `shoot.sh start WORK` using the box's path to the same work folder. Wait for the ZPCAD greeting. Run `python3 record.py WORK` in the box to record the real Atari screen, send input and log the start of each cue. For a rehearsal, append `rehearse` and optionally one or more scene names to that command. Start the main take from a fresh greeting with no existing `YOKE.ZNG` in the guest disk.

Run `python3 cut.py WORK OUTPUT.mp4` on the host after the take. It uses the recorded timings to place the narration. The Atari's 640 × 400 picture fills the height of the 1920 × 1080 frame at its original proportions. `shoot.sh stop WORK` stops the emulator and display started by that script.

The film drawing is `../../testdata/YOKE.ZNG`. With the recording finished, use `exports.sh WORK reopen` in the box to restart and capture the reopened file. The `text` and `plots` operations use ZPCAD's file form to make the accompanying exports. Run them before stopping the emulator. The plot window uses two temporary points in the open drawing, added after the native file has been saved.
