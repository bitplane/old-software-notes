# MTcad film production

The picture is a blank-sheet take in the original MTcad 2.22 application. The opening view was recorded after the save. The English labels beside the picture translate the commands and give the working dimensions. Close shots use crops from the same screen take.

Use a private copy of the workshop's MTcad setup at `runtime/` inside the work folder. The shell script expects Wine at `/opt/wine-stable/bin`, Xvfb, Openbox and an assigned display in the range `:1000`–`:1009`. Set `MT_DISPLAY` before running it if using a display other than `:1009`. Set `MT_WORK` to the work folder or run the tools from there. Use a private `C:\d` scratch folder and keep all captures and intermediate audio in the work folder.

With `production/` pointing to the folder containing these scripts, run:

```sh
production/session.sh
# In another shell, on the same hidden display
production/session.sh env python3 production/take.py rehearse
# Move the rehearsal .dra out of C:\d to keep the filmed save list clear.
production/session.sh env python3 production/record.py
production/session.sh env python3 production/exports.py delivery/testdata
MT_SPEAK=/path/to/workshop/shared/voice/speak python3 production/narrate.py
python3 production/cut.py delivery/film
python3 production/check.py delivery/film/mtcad.mp4
```

Rehearsing first leaves MTcad with the correct viewport and save directory for the filmed blank sheet. If MTcad shows the shareware reminder between operations, use the trial button. The managed launch on this machine needed permission to start the 32-bit application in the private Wine prefix. When finished, terminate the `session.sh` process that started the display. It stops Wine for this prefix and its own Xvfb and Openbox processes.

The capture uses xdotool, XTest, ImageMagick and FFmpeg. Pillow prepares the edit graphics and plot preview. The edit uses the workshop voice. `cues.json` sets the shooting spans, `narration-beats.json` places individual lines where the timing matters, and `edit.json` sets the shorter spans used in the cut. `check.py` writes the frame sheet and measurement data in the work folder.

The first capture ends after the overall width. The display closed during lettering. For the resumed capture, `restore_for_lettering` opened a private copy of the rehearsal drawing named `viewport.dra` to recover the view and save directory, then replayed the walls, doors, trough move and dimensions from a blank sheet. The file was moved out of the save folder before `record.py --finish` recorded the lettering, save and opening and closing views. The cut keeps the first capture through the overall width and continues with the resumed capture.
