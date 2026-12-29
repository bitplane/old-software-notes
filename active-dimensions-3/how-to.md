# Running it in the box
Work folder `~/work/active-dimensions-3`, display :197 (change in `tools/env.sh` and the scripts).
Copy `notes/tools/*` to `WORK/tools`, the zip to `WORK/dl/`, set `WS` in env.sh to the workshop folder.
- `tools/box timeout 200 bash WORK/tools/setup.sh`  unpack, start Xvfb+openbox, make the Wine prefix, D: = WORK/files
- `tools/box timeout 30 bash WORK/tools/run.sh Ad3cad|Outline|stop`  one program at a time, fresh each time
- `tools/box timeout 60 bash WORK/tools/act.sh c:x,y r:x,y d:x1,y1,x2,y2[,3] k:key t:text s:sec shot:name w`
- `outline-shapes.sh` draws and saves the test files; `reopen.sh` opens each in the 3D editor.

Notes
- 3D window: fixed 614x428 at about 4,49. Category buttons x 18/41, y 64 87 108 130 153.
  Mode buttons (15,260) (36,268) (57,268) (78,260). Red swatch (60,329). A 3 px shift makes swatch clicks miss.
- Outline menus: use keys (alt+f then n/o/p/s/x). Mouse menu clicks also leave a point.
- In the Open box, type only when it is open; an extra "n" (meant for a save prompt that did not come)
  lands in the file name.
- Sheets of several shots: ImageMagick `montage` in the box.
