# Recording the rocker quilt

The starting point is the [film plan](../plan/README.md) for Quilt-Pro on Windows 3.1
at 640 × 480 in DOSBox-X. The recording shows the guest display and its Windows pointer.
The script names each narration cue and gives its duration and camera framing.
`actions.py` gives the guest-pixel clicks and movement for that cue.

## Record

Keep the working directory outside the deliverables. In the following commands, set
`repo` to the workshop root, `scripts` to this folder, `take` to a private prepared
guest, and `display` to an assigned hidden X display number such as `1486`.
The guest needs an installed Quilt-Pro and the Apple LaserWriter driver on `FILE:`.
See [setup](../plan/setup.md) for how to prepare one from the install disk.

```bash
"$scripts/narrate.py" "$repo" work/voice
"$scripts/record.py" "$take" "$display" work
"$scripts/proofs.sh" "$take" proofs
"$scripts/edit.py" work proofs/triangle-210.png quilt-pro.mp4
```

Add `--rehearse` to step through the drawing at rehearsal speed with screenshots.
Use a fresh guest copy for the recorded run. The recording script starts and closes
the hidden X server and DOSBox-X. The lossless capture, exact cue times and FFmpeg
capture log stay in the work folder.

## Resume a capture

`record.py --part layout` opens the saved `PINWHEEL.BLK`, starts at the completed layout
dialog and continues through the template print. For `--part reopen`, start with the saved
block, project and both prints. That take opens the project from disk and prints the complete
quilt. Give each pickup its own output folder and make the narration directory available at
`voice/` there. Pass each pickup output folder to `edit.py` with a separate `--pickup`.
The first 13 cues of the finished cut come from the initial take. The remaining live cues
come from those two pickups.

`reopen.py` starts a fresh guest and screenshots the saved block and project.
`verify-drawings.py` checks the native geometry, print counts and template measurements
against the take's [drawing bundle](../../testdata/rocker-quilt/README.md).

```bash
"$scripts/reopen.py" "$take" "$display"
"$scripts/verify-drawings.py" "$repo" "$repo/programs/quilt-pro/new/testdata/rocker-quilt"
```
