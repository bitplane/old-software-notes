# Capture and edit

The film uses the editor on a private 1280 × 1024 Xvfb display. Start an assigned display with the [install script](../plan/setup.sh). Set `SDL_MOUSE_RELATIVE_MODE_WARP=1` and `SDL_VIDEO_X11_XINPUT2=0` for FS-UAE on Xvfb. Accept the default 16 colors and wait for the four panes before recording.

`record.sh` captures the editor rectangle at 30 fps. It runs the mouse and keyboard cues in `take.py`. The pointer moves and clicks inside the guest, and `ui.py` finds it using the guest screen image. `clip.py` records the shorter pickup scenes. The start of the drawing and the cold reopen are in `final-capture/` in the work folder. The later scenes are in `clips/`. The editor briefly stalled in the Copy-to-Info transition, so the cut shows the sized wedge being loaded a second time with **Load Object**. It also uses a fresh reopen of the saved drawing for the filled perspective. The size readouts use the default editor unit at scale 1. The tutorial treats one drawing unit as one centimeter.

From the work folder, with the scripts on the command line:

```sh
python3 /path/to/scripts/narrate.py /path/to/oldcad-data voice.wav
python3 /path/to/scripts/edit.py final-capture voice.wav edit-work design-3d-infogrames.mp4 clips
```

The edit holds the proposed angles, cuts closer for numeric inspection and uses the top pane to show the opening. The finished sound is set to approximately −16.5 LUFS, measured against the workshop's Isoptikon film. The [transcript](../narration.txt) uses finished-film timings.

`exports.py` drives the alternate saves and editor reopens from the saved model. The editor left an old Info readout visible during part of the bay sequence. The close-up shows the gap directly, and the cold reopen shows the clean four-pane layout. `verify_files.py` checks the geometry through the workshop reader and renders the two saved vector files. The [drawing manifest](../../testdata/Loading-ramps.md) identifies the viewer used for each picture.
