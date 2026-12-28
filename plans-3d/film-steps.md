# Recording the footbridge

## Start the private Amiga

Run the launcher beside this file with the recording job's private work folder and one of its assigned hidden display numbers, without the colon.

```sh
./launch.sh ~/tmp/YOUR-WORK-FOLDER DISPLAY_NUMBER
```

The launcher creates a new `plans-film-DISPLAY_NUMBER` directory inside the work folder. It copies Workbench support drawers from the workshop, copies the unmodified Plans3DDemo drawer from the extracted disk, boots A1200/Kickstart 3.1, and starts Plans. It mounts that session's `exchange/` as Amiga volume `Drawings:`. At the end press Ctrl+C in the launch terminal or create an empty `stop` file in the session directory. The launcher stops its own emulator and X server by process ID. The session directory and output files remain available after exit. For a fresh take use another assigned display or give the launcher another private parent folder.

Dismiss the five startup notices before recording. Click **Okay** on each in order. On the 1280×960 display the buttons are approximately (564,155), (644,155), (608,155), (324,155), and (468,155). The fourth notice says `PLANS.1`. The first click inside FS-UAE may grab the mouse. Work in the blank **Untitled** drawing that opens with the app. Opening another blank with Project → New adds it to the Tab cycle.

Use a left click for the dialogs. Hold the right button down to open the Amiga menus, travel across the top to the named menu, drag down to the named item, then across into its submenu. Release the right button over the highlighted final item. The screen's bottom portion is the canvas and the top rows show the drawing, coordinates, command input and current prompt.

### Framing and typing

Record the 1280×960 hidden display. In the rehearsal the program screen ran approximately from (126,60) to (1216,920). Crop to the Amiga program. For the normal canvas crop start near y=82, below the release banner with its credits. Include the y=60 menu bar while the menu is open. The startup notices and Workbench stay out of the cut. Scale the program picture for a 1920×1080 frame and leave side margins as needed. Keep the red Amiga pointer in the picture. Show the whole app for each change of view, use a close crop on the Draw and PostScript dialogs, and make the coordinate row and typed numbers legible during shots 02–04. Keep the pointer and relevant input in the same shot where possible. Plain cuts are sufficient.

With the pointer over the canvas and no dialog open, press **Return** to activate the command input. A red caret appears in the gray row between the coordinates and the white prompt. That row can contain the previous command. Press **Shift+Delete**, then **Shift+Backspace** to clear it. Type one complete line and press **Return** to run it. Repeat from the activation step for each new line. Use regular spaces between the two point arguments of `Block3D`, commas within each triple and decimal points as shown. The canvas shortcut **f** fits the drawing after leaving command input. **z** zooms out one step if you need more margin.

## 01 · 0:00–0:29 · Start on the clean bridge

Use a short pickup of the finished hidden-line view in the live program, from the end of shot 05 or 06. Move the pointer from the nearer sill to the farther sill as the narrator introduces the crossing. Keep enough of the picture visible to see the eight boards and the gap below. Cut to the blank canvas when he says to start with what sits on the ground. [Finished reference](rehearsal/Footbridge.iff.png)

## 02 · 0:29–1:42 · Set the sills and check the space

1. In the blank top view, hold the right button and select **3D → Draw → Block**. At this display size the approximate menu route is (654,70) → (688,94) → (750,94) → (750,158). The prompt becomes **DRAW 3D BLOCK: Hit ESC to Draw 3D Block**. Press **Esc**.
2. In **Draw**, click each value and clear the starting zero with **Backspace** or **Delete**, as appropriate to the caret. Type **Size X 6**, **Size Y 32**, **Size Z 6**, and **Translate Y 2**. Click the next field to leave the current one. **Return** submits the dialog, so wait until all four fields are filled. On this display the fields are near x=669 and y=330, 348, 366, and 589 respectively. Keep Center X/Y/Z and Translate X/Z at zero, scale at 1, Rotate Angle at zero, both faces **Yes**, and Transparent **No**. Hold a close shot on the final values and click **Use** near (489,686). This makes the first block directly. Press **f** over the canvas. [Block dialog](rehearsal/block-dialog.png)
3. Use the command row to run `Block3D 66,2,0 6,32,6`. The first triple is the minimum corner and the second is the three lengths. Press **f** again. The two rectangular footprints should stand at the left and right of the canvas.
4. With **ABS GRID** showing in the title, pause with the cursor at the right edge of the left sill (approximately x=224, y=485 at this fit), then the left edge of the right sill (x=1118, same y). Nudge the pointer until the status row reads `X6"` and `X66"` respectively. Match those readouts to the spoken numbers. Hold the open span for the 60-inch and 48-inch lines. [Sill footprints](rehearsal/sills.png)

## 03 · 1:42–2:35 · Turn the view and add the two long pieces

Enter `SetView3D 220 55 68` and press **f** over the canvas. The first number is the view distance. The other two are the rotation about Z and the inclination measured from the vertical. Pause so viewers see the two sills take on depth.

Enter the following two commands separately. Fit again after the first stringer extends the visible bounds. Show the first one taking its place as the narrator says “six inches up.” Point toward the gaps under the stringers when both are in view.

```text
Block3D 0,4,6 72,4,6
Block3D 0,28,6 72,4,6
```

[Supports at the working angle](rehearsal/supports.png)

## 04 · 2:35–3:39 · Lay the boards

Enter the eight deck commands in the order below. Keep the camera fixed after the first plank unless the frame clips a board, then fit once. Show the first command in full, and let the second board appear while the narrator explains the nine-inch pitch and half-inch gap. For the remaining passes leave a beat between visible placements. Trim repeated typing if it runs beyond the cue. Leave at least a short pause on the finished wireframe and pass the mouse along the deck as he gives the board count.

```text
Block3D 0.25,0,12 8.5,36,2
Block3D 9.25,0,12 8.5,36,2
Block3D 18.25,0,12 8.5,36,2
Block3D 27.25,0,12 8.5,36,2
Block3D 36.25,0,12 8.5,36,2
Block3D 45.25,0,12 8.5,36,2
Block3D 54.25,0,12 8.5,36,2
Block3D 63.25,0,12 8.5,36,2
```

[Finished wireframe](rehearsal/Footbridge-wire.iff.png)

## 05 · 3:39–4:30 · Make the visible-line drawing

1. Hold the right button and select **3D → Hide Lines → Keep Model**. Approximate route (654,70) → (710,181) → (835,181) → (838,203). Show the menu before release. Wait for **Creating drawing, press ESC to abort** to clear and watch the linework appear. The calculation took several seconds in rehearsal.
2. The view orientation should stay the same. The back lines through the planks disappear. Keep the pointer over the canvas and press **Tab** to show the original wireframe. With only the original and projected drawings open, press **Tab** again to return. If there is an extra blank in the cycle, continue until the flat view is visible. Look for solid timber faces and no wireframe showing through them before exporting. Keep a short hold on each view at the same framing.
3. If the command refuses to run, check that the active view is the wireframe with positive distance 220. The render opens a separate flat drawing with a similar title. **Keep Model** is the submenu entry used for the film.

## 06 · 4:30–5:15 · Export EPS and end on the drawing

1. With the flat view active, hold the right button and choose **Project → Output → Postscript**. Approximate route (185,70) → (195,181) → (340,181) → (326,222). Click **Full** (around 773,612) in **Write Postscript** to fit the rendered edges on paper. For this view the fitted scale is about 0.077. Leave **B & W** shading, 7.5 × 10 inch print area, and 0.5 inch offsets.
2. Click the right angle bracket immediately after **Type**, around (637,589), until the value reads **EPS**. Pause on the actual label. Click **File** (545,612). Type `Drawings:Footbridge.eps` in the Amiga File field, and press **Return**. That parses the volume and file name. Click **OK** (245,358) in the requester to write it. Confirm the requester closes and `Footbridge.eps` appears in the session's `exchange/`. If the file field already contains a name, clear it with **Shift+Delete** and **Shift+Backspace** before typing. [EPS setting](rehearsal/postscript-eps.png)
3. End on the clean bridge in Plans. On the closing line trace the nearer sill, the long outer edge of the stringer and across the top boards with the red mouse pointer. Let the app sit on the finished image briefly after the last words. Keep the title and filename for the upload in [description.txt](description.txt).

## Save the other formats after the take

Leave the active drawing on the flat view. Open **Project → Output → Postscript** again, keep the fitted settings and write **Illustrator** as `Drawings:Footbridge.ai` and **Print file** as `Drawings:Footbridge.ps`. Type cycles **Print file → EPS → Illustrator → Print file**. Check the selection every time before clicking **File**, since the prior type persists. Each file requester takes the typed path, **Return**, then **OK**.

Choose **Project → Export → ILBM bitmap**. Follow **Export** into its submenu and pick **ILBM bitmap** at the bottom. In **Save Screen as IFF** use `Drawings:Footbridge.iff`, then **Return**, then **OK**. The result is a picture of the Plans screen. Give the bitmap a moment to finish writing before reopening it. When saving another version, use a fresh name or handle the overwrite prompt. Copy the four output files to the film's testdata location with reopened pictures and a note. FS-UAE .uaem sidecars are host metadata. Plans can reopen the IFF through **Project → Import → ILBM Background**. Reopen the paper formats with a PostScript renderer, including the Illustrator operators explained in [rehearsal/README.md](rehearsal/README.md). These four outputs do not carry the editable 3D mesh. The demo disables native Save as.

## Rebuild for pickups

A fresh session with its initial blank drawing can rebuild the exact model with [model.commands](model.commands). The launcher starts a local ARexx watcher. With Plans ready, copy the command file to a temporary name in the session's `exchange/`, then rename it to `run.go` in that same directory. The watcher deletes `run.go` after it finishes and writes `run.log` with one result per line. A zero indicates success. Fit the wireframe with **f**, then do the menu operation for the flat view. Use the regular UI for the filmed placements. For a clean screen still, park the cursor near a canvas corner, then send `SaveScreen Drawings:Footbridge.iff` through a one-line `run.go`. That keeps the typed path off the bitmap.
