# Recording and replay

Use the workshop's `tools/box` and the ArchiCAD start instructions in `../../notes/how-to.md`. Use your own copy of the installer and Wine prefix. Set `WORK=~/work/archicad-6-demo`, `DPY=1541` and `DISPLAY=:1541` in the box. Start the Xvfb display at 1024 × 768, 24-bit, with openbox. Give Xvfb `-screen 0 1024x768x24 -nolisten tcp -extension MIT-SHM`. The notes' `run.sh` accepts these settings. Start ArchiCAD through `tools/sandbox`, as `run.sh` does.

The timeline starts at the empty plan with its child window maximized, after initial workspace and metric setup. Set Units to meter, Dimensions to Plain Meter, Floor Plan Scale to 1:100 and Display to Actual Size. Start with the coordinate delta switch off and no selected elements. Close QuickViews. In Window > Floating Palettes > Palette Shapes, select the two-column toolbox.

Position the toolbox title at about (919, 150), the Info Box at (4, 97), the Control Box at (4, 665) and the Coordinates palette at (394, 669). Coordinates are screen pixels from the upper-left corner. The plan's title bar starts at (4, 54). The script waits at its original pace during recording. Use an individual scene for rehearsal only when the program is in the state that scene expects.

In the box, from the film directory, record the drawing and section:

```sh
python3 tools/replay.py plan/script.txt --through section-view \
  --capture "$WORK/take.mkv" --stills "$WORK/stills"
```

Keep the same drawing open. Open 3D/All (Ctrl+3), maximize the child window, fit the model (Ctrl+'), and hide the floating palettes from Window. Return to Floor Plan (Ctrl+2). Record the 3D view and show the demo’s Save commands:

```sh
python3 tools/replay.py plan/script.txt \
  --scenes model demo-limit --capture "$WORK/final-views.mkv" --stills "$WORK/stills"
```

With the shaded 3D window still open, choose Image > PhotoRendering Settings > Image Size & Background. Start the last capture with that dialog on screen:

```sh
python3 tools/replay.py plan/script.txt \
  --scenes render-menu render-size rendering finished \
  --capture "$WORK/render.mkv" --stills "$WORK/stills"
```

The timeline lists the relative time, screen action and narration for each shot. The replay only sends mouse and keyboard input. The capture tool reads the screen and the real XFixes pointer image. The `still` cues render lossless PNG files of the open program window.

Run the edit where the raw recording and workshop voice are both available. From the film directory:

```sh
python3 tools/edit.py plan/script.txt /path/to/take.mkv \
  ../../../../shared/voice/speak /path/to/edit archicad-6-demo.mp4 \
  --lead "$(cat /path/to/take.lead)" \
  --pickup model /path/to/final-views.mkv "$(cat /path/to/final-views.lead)" \
  --pickup render-menu /path/to/render.mkv "$(cat /path/to/render.lead)"
```

The edit uses the scene crops, builds the track with the workshop's narration, and delivers 1920 × 1080 at 30 fps. The replay records the pre-roll in a `.lead` file beside each raw recording. The film keeps the drawing and section from the first take. The later views all use the model from that take.
