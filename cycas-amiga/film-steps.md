# Pump shed rehearsal and filming steps

Use [script.txt](script.txt) for narration and [description.md](description.md) for the title and description. Aim for 5–6 minutes. [Pump-Shed.CYC](Pump-Shed.CYC) is the drawing made during rehearsal. Open it for framing and for the short opening shot, then start the live walkthrough from a blank drawing. Compare the live result with the [plan](picture.png), [front elevation](elevation.png) and [hidden-line isometry](isometry.png).

## Set up the session

From the workshop root run the following, substituting the recorder's private session path and assigned display number.

```sh
bash programs/cycas-amiga/new/film/plan/run-film-cycas.sh /path/to/private/session 982
```

The launcher uses the English CYCAS 1.78 FFP setup and disables FS-UAE's port 1 keyboard joystick. This frees the four arrow keys for CYCAS offsets. Keep registration, setup and Workbench outside the capture. A fresh installation asks for the name and serial from the bundled English ReadMe. The rehearsal used `CYCAS` for the name with the company blank. Press Return to commit each filled field, then click **OK**. If the same registration form reappears after restarting, the fields are already filled. Wait for the software OpenGL message to disappear. **F12+Q** closes this FS-UAE window and the launcher then stops its hidden X server.

The launcher uses a 1280×896 X display. Pixel pairs in this plan are relative to that entire display and refer to the tip of the Amiga pointer. The application occupies `1090x796+126+56`. The pointer is drawn by the guest. For FFmpeg X11 capture, specify that size and offset and use `-draw_mouse 0`. A frame corrected from 1090×796 to 1920×760 using nearest-neighbor scaling shows the tank nearly round. Center it in the 1920×1080 output. The reference screenshots preserve the raw capture geometry so the launch layout is reproducible. Hold on the size and the jambs during the clearance narration. For a close-up, reframe the capture around the bottom half of the plan with the tank, dashed line and dimension in the same shot. Keep the whole right panel in shots that introduce a command.

FS-UAE handles host input as relative mouse movement. If using Xdotool, send relative motions and hold mouse buttons and keys for about 80 ms. On the private display, `xset m 1 0` keeps the host movement predictable. The [pointing helper](point.py) uses Pillow, NumPy and Xdotool to locate the ordinary red arrow or the yellow snap rectangle. With `DISPLAY` set to the private display, run `python3 point.py 1051 225 --click 1` from this directory to click **3D**. Use visual feedback or relative moves during opening-side selection, when the pointer is an X. A brief move into the drawing makes a hidden cursor reappear after numeric input.

To preview the reference, copy `Pump-Shed.CYC` into the private session's host `work/Fixtures/` directory. On the right choose **Project → Drawing → Load**. In the requester enter `Work:Fixtures/` in **Drawer**, press Return, and double-click `Pump-Shed.CYC` in the list. **A** at the bottom (703,815) fits the active layer. Restart the emulator after filming the reference shot to begin with a blank drawing and default tool presets. **Project → New** also clears the drawing, but retains the loaded settings and filename. The live build starts at project scale 1:100, view 1:500, metres, layer 0 and **Snap** on. **O** (673,815) restores the 1:500 view. Use a different file name or private drawer for the live master if the reference is still present.

## Points and dimensions

Use the southwest outside corner as the origin of the dimensions below. The actual CYCAS origin can be anywhere. Enter each value in metres using its arrow, type the unsigned distance, then press Return to apply it. Press Return again when the status is waiting for point confirmation. The first Return after clicking the first corner of a two-point tool places the second point at the same location, ready for exact offsets. With two offsets, apply both before the final confirmation.

| Item | Geometry relative to the southwest outside corner |
|---|---|
| Footprint | 4.80 east by 3.00 north. All walls are 0.25 thick, base 0, height 2.50. |
| Front and back wall | Front from (0,0) to (4.80,0.25). Back from (0,2.75) to (4.80,3.00). |
| Side walls | West from (0,0.25) to (0.25,2.75). East from (4.80,0.25) to (4.55,2.75). |
| Clear doorway | Plain opening in front wall from X 1.70 to 3.10, width 1.40, base 0, height 2.10, stop width 0. |
| Window | Same wall from X 3.50 to 4.51, width 1.01, base 1.00, height 1.26. |
| Tank | Center (2.40,1.45), radius 0.60, base 0, height 1.60, 24 sides. |
| Clearance | 0.20 total across the doorway, or 0.10 each side on center. 0.50 above the tank. |

## Record the build

Times are approximate edit points. Break the narration at the numbered blocks and let the visible action set the gap between sentences.

### 01 · 0:00–0:25 · The reason

Open with the completed plan for a few seconds. Point to the tank and the opening, leaving the two figures visible. Cut to the empty CYCAS drawing while the narrator says what he is going to draw.

### 02 · 0:25–0:58 · Front wall

1. From 1:500 click the **–** view button (645,815) three times for 1:50. In this Amiga layout **–** reduces the denominator.
2. Click **Wall** family (1050,152) and its **?** (1051,413). The first preset has base 0 and height 2.50. Pick the black pen (244,399) and close the dialog using its upper-left gadget (227,230). The thickness shown in the preset is used by the axis and side variants. This build uses diagonal corners.
3. Click **Wall** (1051,295). Click (330,715) for the outside southwest corner. Return. Enter **Right 4.8**, then **Up 0.25**, then Return to finish. Keep the pointer still for numeric entry so the new point can be seen moving. The rectangle runs roughly (331,668) to (821,715).

### 03 · 0:58–1:42 · Close the shed

Keep **Wall** active. For each row, click the indicated snapped corner and press Return. Enter both offsets, then Return to confirm the second corner.

| Wall | Snap to | X move | Y move |
|---|---|---|---|
| West | (331,669), the front wall's upper-left corner | Right 0.25 | Up 2.5 |
| East | (820,669), the front wall's upper-right corner | Left 0.25 | Up 2.5 |
| Back | (331,198), the west wall's upper-left corner | Right 4.8 | Up 0.25 |

Keep Snap on and target the drawn corner if it differs by a few pixels. You should see the outer box from about (331,151) to (821,715). Under **Connect**, click **–All** (1051,486) to remove the seams. Show one junction being cleaned, then let the finished outline stand briefly.

### 04 · 1:42–2:32 · Cut the doorway

1. Click **Opening** family (1155,153). Under its first tool use **?** (1051,318). Keep base and both **Stop** fields 0, keep the plain opening preview, and set **Height** to `2.1` (field near 521,375). Clear the old text first and commit with Return. Confirm the final field reads 2.1000 before clicking **OK** (550,565).
2. In the first **Opening** row, set the width field (near 1198,342) to `1.4` and press Return. Keep the **!** toggle depressed so it uses the width. Leave the **Door** symbol tool alone for this drawing. Record a bare opening representing the clearance the fitted door needs to provide.
3. Click the **Opening** command button (1051,295). At **Wall**, click the front outside edge near (448,715). At **Start point**, click the southwest corner (331,715), use **Right 1.7**, and press Return to confirm. At **Direction**, click to the right of the provisional left jamb, near (560,715). If the prompt instead asks for an end point, back out and check the **!** toggle. At **Outer side**, click below the front wall near (560,760). The 1.40 m opening should run from about x505 to x648.

### 05 · 2:32–2:58 · Put in the window

Keep the **Opening** family. Use the standard window preset and its default fixed width 1.0100. Click **Window** (1051,485), then the remaining front outside edge near (741,715). Snap to the outer right jamb of the doorway (648,715). Enter **Right 0.4**, then Return to confirm. Click to its right (near 790,715), then below the wall (near 790,760) when asked for **Outer side**. The short window should appear to the right of the opening.

### 06 · 2:58–3:36 · Model the tank

1. Click **3D** family (1051,224). Keep its middle projection button, plan. Click the blue pen (1125,746) and use the solid line type (1048,769). Click **Tube** (1051,555).
2. Snap the proposed center to the outer left door jamb (505,715). Enter **Right 0.7**, **Up 1.45** and press Return to confirm. The provisional center lies at (576,443).
3. The bottom field now prompts for radius, base, height and sides in turn. Enter `0.6`, `0`, `1.6`, `24`, pressing Return after each. The blue plan outline has a vertex centered over the opening at about (576,555). Let the pointer drift away before changing tools if it has vanished after the last input.

### 07 · 3:36–4:24 · Make the clearance readable

1. **Text** family (1154,176) → **0 Degrees** (1051,318). Keep default 2.0 mm text size, left aligned, black. Click (454,270), press Return, enter `TANK DIA. 1.20 m`, press Return to add it, then Return on the empty line to finish.
2. **Line** family (1051,127) → blue pen (1125,746) → second line type, short dash (1074,769). Click **Line** (1051,295). Catch the vertex at the bottom of the tank (576,555). Press Return, enter **Down 0.44**, then Return. The short line points toward the gap and stops above the planned dimension figure.
3. **Dim** family (1051,176) → **?** (1051,532). Wait for the dialog preview to finish drawing. Under **Figures** clear **Size** (near 342,378), type `4`, press Return, and wait for the new preview. Verify **4.0000**. Click **OK** (546,589).
4. Click **–0 Degrees** (1051,318). Click (577,762) below the doorway and press Return to confirm the dimension line. Click the left outer jamb (505,715), press Return, then the right outer jamb (648,715), press Return. Right-click outside the drawing to finish. Change family to clear the highlighted measuring points. **1.40** should be the only dimension figure. Pause here for the arithmetic. Save a native checkpoint now if desired.

### 08 · 4:24–4:52 · Check from the front

Click **3D** and the bottom-middle projection button (1098,343). Click **A**. The door and window are front-on, with the blue tank visible between the jambs and below the head. Move the pointer from one clearance to the other as the narration catches up. Use this wire view for the clearance comparison. Its blue tank edges make the two side gaps easy to see.

### 09 · 4:52–5:40 · Make a clean isometry and save

1. In the same projection pad click the bottom-right button (1138,343), then **A**. Set the pen and line type to black and solid (1048,746 and 1048,769). Click **Hidden** (1051,413). Wait for the **Output mode** requester. Choose **Choose Layer** (394,207), type `1` at **Output layer: [0–99]**, and press Return. The hidden-line calculation can take several seconds. Keep the cursor quiet while CYCAS works and shorten a long wait in the edit.
2. Click the center projection button (1098,319) to return to plan. Click **Layers** (1001,815), activate the second row (269,305) and click **OK** (616,542). Leave the first row's **Back** off. **A** fits the clean isometric linework alone. The rehearsal layer is called `Isometry1`. The result is stored as 2D lines on layer 1. Hold here for the last sentence.
3. For the native master, use **Layers** again and activate the first row (269,282). Leave layer 1's **Back** off. Click **OK** and **A**. Choose **Project → Drawing → Save** (1051,390). In the requester set Drawer to `Work:Fixtures/` and the file to `Pump-Shed.CYC`. Select **Save** (253,684). If saving a second time over your own checkpoint, accept the **Overwrite** prompt. Leave any Workbench and host housekeeping outside the capture.

## Recording-session file checks and exports

The reference reopened after restarting FS-UAE. Layer 0 has four walls, the two openings, one 48-vertex tube, a text label, a dashed line and a two-point dimension. Layer 1 contains 79 lines from Hidden. In the native file, the measured jamb span is 1.40 m to rounding. The planar tube spans 1.20 m both ways.

After recording, reopen the new master in the same build. With layer 0 active use **A** for a plan picture, then take the two other reference views using the buttons and active layers above. Export from layer 0 for geometry unless deliberately making a separate projection sheet. The following locations refer to the English 1.78 program.

| Output | Where to write it |
|---|---|
| Native project | **Project → Drawing → Save**. Saves both layers. |
| 2D DXF and 3D DXF | **Project → DXF → Save**, choose 2D or 3D, **All** and **OK** for the active layer. For the 3D origin, catch the southwest outside corner in plan and confirm. Use distinct names for 2D and 3D files. |
| EPS | Right-button pull-down **Output → Export-EPS**, **All**, **OK**, then a filename. |
| LightWave and Real3D | **Output → Export-LWOB** and **Export-RPL**. With only the model layer visible, choose **Visible data**. Catch and confirm the same southwest base origin, then save each file. |
| HP-GL | **Output → Plot → Preferences**. Set **Device/Filename** to `Work:Fixtures/Pump-Shed.hpgl`, with scale 1:100. Click **Plot**, confirm scale and origin, and reply **No** to the pen-change prompt. |
| Part, symbol and preferences | For the isometry use layer 1 and **Project → Save-Part → All → OK**, then enter a basename for the auto-appended `.part`. For a 2D projection symbol, keep that layer active and use **Symbol → Save**, select **All**, confirm and choose a reference point such as the lowest outer corner. Use **Project → Preferences → Save** for the drawing settings. |

The earlier CYCAS guide documents these export paths. This rehearsal verified the native drawing and projections. Save and check the capture-session exports as part of that session's testdata, with the geometry and layer or view named for each. Amiga filesystem metadata sidecars (`.uaem`) stay in the private session.
