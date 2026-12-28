# Recording the PolyWog cloche

## Set up

Use a fresh private work folder. The saved screenshots use FS-UAE 3.2.35, an A1200 with Workbench 3.1, a PAL 640 × 512 guest screen, and a 1024 × 768 hidden X display. These commands are from the workshop root. Use your own assigned display number and work directory.

```sh
work="$HOME/tmp/oc-film-polywog"
display_number=YOUR_ASSIGNED_NUMBER
programs/polywog/new/notes/run-hidden.sh "$work" "$display_number" /path/to/ReqToolsLib.lha
```

The launcher prepares a private copy, mounts `"$work/drawings"` as `Drawings:`, and opens PolyWog. It uses ReqTools 39.3. The workshop copy used in rehearsal was `~/tmp/oc-try-polywog/ReqToolsLib.lha`. Its SHA-256 is `2859744a8642f20fdfe843a41c5bdf487dfc8e440e31ccc633dbbc0539cc148b`. The archive is also distributed as `ReqToolsLib.lha` on Aminet under `util/libs`. To stop your session, create the file `stop` in your work folder and wait for the launcher to exit. Remove that marker before the next start.

Wait for the software-OpenGL message to clear. Leave the main window, Object list and Mlib Custom Console in their startup positions. The blank object's row reads `newobject 0 0`. The startup view is Top with Fake3D off, Grid and Snap on, WorldToolKit Axes, and Edit > Require all verts checked.

The coordinates here are X display pixels with the origin at its upper left. Hold the **right** mouse button on a menu title, drag down to the entry, then release. Menu instructions give `(heading x, row y)` with heading y always **27**. If the object list took focus, click the PolyWog title bar at **(540, 41)** first. Toolbar controls and drag endpoints use the left button.

For headless mouse control, use the included driver with Python, Pillow, xdotool and XTest. Pass one group of actions at a time so there is a place to pause for narration. The script presses and releases Amiga keys long enough for the emulator to see them.

```sh
plan="$PWD/programs/polywog/new/film/plan"
DISPLAY=":$display_number" python3 "$plan/drive.py" click:540,41 menu:330,79
```

Here, `menu:330,79` opens Polyhedra > Icosahedron. `click:x,y`, `double:x,y` and `move:x,y` target the visible Amiga pointer. Use `down:1` and `up:1` around a move for a box drag. `key:Right,ctrl+u,6,0,period,Return` sends a sequence of keys. `type:Drawings:cloche.nff` types a filename. `shot:FILE.png` grabs the screen for a reference.

## Screen actions and narration

Times are edit targets. Let each menu or pointer action follow its clause in [script.txt](script.txt). Hold long enough for dialogs, vertex groups or counts to be read, then move on.

| Cue | Approx. | Screen actions |
| --- | --- | --- |
| 01 | 0:00–0:23 | Start on the finished drawing in **Front + Fake3D**, with the whole application visible. Use the final reopened shot from cue 10 for this opener. Move the pointer around the crown, then along the near rim. Cut to the blank project for the build after the introduction. |
| 02 | 0:23–0:49 | Choose **Polyhedra > Icosahedron** (330, 79). Keep **Edge Length** selected. Click **Dimension** (545, 365), press Right Arrow eight times to reach the end, then **Ctrl+U**, then type **`60.`** and press Return. Include the decimal point because the gadget keeps trailing zeroes during editing. Wait for **`60.000`** in the box, then click **OK** (424, 426). The Object list should show **12 verts / 20 polys**. |
| 03 | 0:49–1:07 | Click **Front** (74, 384). Turn **Grid** off (80, 431) to clear the points. Choose **View > Zoom All** (246, 40), then click **Fake3D** (160, 400) on. Park the pointer alongside the mesh so its edges stay visible. |
| 04 | 1:07–1:32 | Choose **Operations > Frequency Tesselation...** (478, 79). Click just after the preset **3** at (614, 382), Backspace, type **2** and pause on the field. Press Return to run. Hold long enough to see **42 verts / 80 polys** at bottom left. |
| 05 | 1:32–1:50 | Choose **Operations > Normalize all vertices** (466, 143) with the selection empty. Keep the same view and zoom before and after the operation. The silhouette rounds out and the midpoint joints move. Give the change a beat. |
| 06 | 1:50–2:29 | Turn **Fake3D** off and choose **View > Zoom All** again. The center mark is at (609, 318). Choose **Edit > Require all verts** (185, 246) once to uncheck it. Leave **Affect Verts Only** and **Affect Polys Only** unchecked. Click **Area > Select** (74, 275). Drag **(320, 342) → (900, 555)**. The console should say **Selected 17 verts**. Keep the cursor and starting corner below the center row. Choose **Edit > Erase** (185, 91) and wait for **Delete selection: 17 verts, 44 polys**. The dome now shows **25 verts / 36 polys**. |
| 07 | 2:29–3:10 | Stay in Front at the same zoom, in **Area > Select**. Drag **(320, 231) → (900, 340)**. This box catches the equator and the four raised boundary joints. Check **Selected 12 verts**. Click **Top** (74, 400) without clicking inside the mesh. Choose **Operations > Flatten** (465, 156). Click **Front** and hold on the level rim and raised crown. Press **Escape** once to clear the visible selection. |
| 08 | 3:10–3:42 | Click **Top** again with **Fake3D off** and the zoom from cue 06. Turn **Snap** off (182, 431). Press **Shift+R** to show the reference line, then click **Misc > Ref. Line** (74, 353) to activate its radio button. Double-click the lower-left rim joint **(473, 503)**, then the opposite upper-right rim joint **(746, 133)**. Use real double-clicks, with two distinct presses. The readout above the canvas at the far right begins **101.952**. Keep the diagonal and its endpoints on screen and cut in briefly to the number as it is spoken. |
| 09 | 3:42–4:06 | Press **Shift+R** again to hide the ruler. Click **Front**, turn **Fake3D** on, and choose **View > Zoom All**. Click **Name** in the Object list (284, 612). Click at the end of the text (532, 396), move the caret to the end with Right Arrow and clear the old name with **Ctrl+U**, type **Cloche**, and press Return. Focus the main title bar again. Choose **Project > Save to NFF** (132, 104). In the lower filename field (257, 529), type **`Drawings:cloche.nff`** and click **OK** (160, 553). Wait for the console to report the write. |
| 10 | 4:06–4:35 | Cut to a fresh launch with an empty object. Choose **Project > Load from NFF** (132, 40). Enter **`Drawings:cloche.nff`** in the same lower field and click **OK**. If the empty object is current, click **Cloche** in the Object list and return focus to the main title bar. Turn **Grid** off, select **Front** and turn **Fake3D** on, then choose **View > Zoom All**. Follow the front rim with the mouse and leave the reopened dome on screen for the last line. Reuse this view in cue 01. |

Use the [rehearsal pictures](rehearsal/README.md) to match the dialogs, selection boxes and final view. The center line and rim heights are easiest to see with the cursor parked away from them after each operation. Avoid additional zoom or panning between cues 06 and 08 because the box corners and measuring joints depend on that framing. If a box count is wrong, clear the visible selection with one Escape and redraw the box. If the ruler clicks add vertices, Undo those clicks and verify the Ref. Line radio button and the **25 / 36** count before trying again.

## Frame the application

Record at 30 fps from the hidden display. Deliver 1920 × 1080. At the rehearsed layout the application fills approximately **x 57–967, y 35–747**. The menus open from **y 19**, so include the menu bar when a menu is in use. Center the application with side bars and preserve its aspect ratio. Cut in on the dimension and frequency fields, the object-list count, the two rim bands, and the reference-line digits. For the span, the upper-right readout starts near **(881, 49)** and runs to the window edge. Give it a close view and keep its leading digits intact. Use the original PolyWog cursor and wireframe throughout.

Read the cue texts with the workshop narrator using `shared/voice/speak OUT.wav "TEXT"`. Feed it each cue's spoken paragraph. Match words to the cursor actions rather than accelerating the drawing to fit the first take. The narration also cues the cuts between the full view and close views.

## Drawing exports after the on-screen save

With **Cloche** current, use Project > **Save to GEO (VScape)** (132, 130), **Save to PLG (VR386)** (132, 143), **Save to POV-Ray** (132, 156), and **Save to .3d (Slim)** (132, 168). Enter the same basename in `Drawings:` with the corresponding suffix. The geometry is already all triangles.

Reopen GEO, PLG and Slim with their matching Project load commands (rows 53, 66 and 79). PolyWog imports NFF, GEO, PLG and Slim. Use the rehearsal's [POV-Ray scene](rehearsal/preview.pov) to verify the POV triangles in a renderer. Publishable film drawings and reopening pictures belong together under `new/testdata/` after production. The included files are the rehearsal copies.
