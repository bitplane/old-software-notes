# Drawing and filming the farm stand

The cue IDs match [script.txt](script.txt). Use one wall rectangle, one casement, one door and one two-sided gabled roof. Begin in an empty project. The [reopened rehearsal](picture.png) is the target and the [native project](rehearsal/README.md) is a check on the finished drawing.

## Start the session

From the workspace repository root, run the existing launcher in a terminal. Set `film_work` to your own run directory and `film_display` to the number of your assigned hidden display without its leading colon.

```sh
programs/home-builders-cad/new/tools/start-workbench "$film_work" "$film_display"
```

Use the `DISPLAY` and `XAUTHORITY` printed by the launcher for input and capture. The launcher installs Home Builders CAD 2.0 on Workbench 3.1 and starts it. Wait for the white drafting window. The stock setup notes a missing optional custom library on startup. If an empty project chooser comes up, use CANCEL. Start capture after the drafting window settles. The guest volume `Test:` maps to `projects/` under the run directory. Quit FS-UAE or interrupt the launcher in its terminal when finished.

The coordinates below are pixels **relative to the 960 × 720 FS-UAE client**, at its default geometry. For a root-window capture in the launcher's 1280 × 900 Xvfb, the client began at (160,90) in rehearsal. Check with `xdotool getwindowgeometry`. The pointer in the Amiga display is the red sprite. For automated input, focus the FS-UAE window and press **F12+G** to grab. Move with `xdotool mousemove_relative -- DX DY` and check against the red sprite in the capture. Small host-relative movements gave roughly 4 pixels of sprite movement for 3 host pixels. Break large motions into steps. Two or three nudges after arriving at a point can be needed for the CAD crosshairs to catch up. Leave roughly a quarter second between moves and verify the live readout before committing a point. An anchor if the host pointer reaches a grab boundary is a large relative move up and left to bring both pointers to their top-left limit. F12+G releases the grab. For keyboard input from X11, `Super_L+n` is Left Amiga+N.

For menus, hold the right button on the title at client Y 30, move down to the command, follow its submenu sideways if present, and release there. Left-click for points and gadgets. Point commands may temporarily hide the View panel and lower screen. For an active point command, the STOP gadget is near (76,97). After working in the lower screen, slide it back down and click unused drawing space around (148,133) to give the upper window menu focus again.

## Screen actions by cue

### 01a–02a · Open and set the view

For 01a, open on the blank program and its `Home Builders Cad` title. For 01b, hold the right button briefly to show the menu strip. Move to **Display > Cross Hairs On** (Display at X 263, entry near Y 102). Open **Scale > Scale > 18 × 12′** (Scale X 764, first item Y 59, submenu opens left, target about (680,147)). The ruler heading reads `<< 20 ft. >>` at this menu choice. Leave the pan at its startup origin. The X and Y readout appears during a point pick.

### 02b–02c · Draw all four walls

1. **Draw > Make Four Walls** (Draw X 608, first row Y 59). When the prompt asks for the start, move to about (221,158). Confirm **X 3 ft 0 in, Y 1 ft 0 in** before clicking. Hold the readout with the pointer steady.
2. For the opposite corner, move toward (701,438). The preview readout is relative to the start. Nudge until it shows **X 12 ft 0 in, Y 8 ft 0 in** and the outline runs down and right. Click to place the four walls. The command ends by itself and the item counter shows **4**. Let the viewer see the whole rectangle. The tested save has exact 12-ft and 8-ft wall-origin differences.

### 03a–03b · Fit the roadside casement

1. **Draw > Make Windows > 40x40″ Casement (35032)**. Hold over Make Windows around (649,209), move left into its submenu at the same height, then down to the 40x40 row around (470,316). This is the casement menu above Make More Windows.
2. When prompted for the starting point on the wall, aim at (395,438), on the **lower long wall**, around **X 7 ft 4 in, Y 9 ft 0 in**. This is the left end of the window, four feet four inches from the left corner. Click when the crosshairs run through the wall.
3. For the side it should open toward, click outside the wall below the opening at about (472,491). Click STOP. The wall gap is centered, with a fine diagonal line extending below it. The counter shows **6**. Keep the lower wall and its window visible while the narrator describes them.

### 04a–04b · Give the stock door its own wall

1. **Draw > Make A Door > 3′ Exterior Door (30003)**. Hover over Make A Door around (642,252), go left to the submenu, then up to the three-foot exterior row at about (454,123). The two neighboring exterior sizes are 2′8″ and 3′6″.
2. Select the right wall near (707,263), roughly **X 15 ft 2 in, Y 4 ft 1 in** in the pick readout. This is the upper end of the door opening. Wait for the side prompt, then choose the interior at (648,307).
3. At the hinge prompt, click **(674,280)**, offset into the room and toward the upper part of the opening. The rehearsed result has **one** diagonal leaf leaning up and left from the lower jamb. Click STOP. Check **8** records. A hinge pick right at the starting line produced two leaves in one rehearsal. If you see an X in the gap or **10** records at this stage, restart the take from an empty drawing or from a checkpoint after the window. Use the offset hinge pick.

### 05a · Set height and pitch

1. **Utility > Set Current Height** (Utility X 185, row Y 128). Its fresh-project value is zero. In the Changing requester, tap **UP 10** at (450,296) ten times, then **DN** at (376,337) twice. Confirm **98** and click OK around (266,312). Check that the View panel now shows 98 in. and 208 in. The walls are below this working interval.
2. **Utility > Set Roof Pitch** (row Y 171). From the stock value **5**, tap **UP** at (376,296) once to reach **6**, then OK. Hold long enough to read each number.

### 05b–05c · Set ridge and eaves

1. **Frame > Draw Roof > Gabled Roof (400)**. Frame is at X 552, Draw Roof at (574,171), and the right-hand submenu's Gabled Roof at (722,171). The prompt asks for the start of the roof ridge.
2. Pick about **(202,297)**, **X 2 ft 6 in, Y 5 ft 0 in**. Move right, keep Y on the same line, and pick about **(721,297)**, **X 15 ft 6 in**. The ridge is parallel to the long walls and projects about five inches beyond the wall origins.
3. The next prompt says **Move mouse along x axis to select roof width**. Go back left to about **(277,302)**. Nudge horizontally until the two eave previews lie near client Y **139 and 447**, as in the [width reference](rehearsal/roof-width.png). The width comes from the horizontal movement even though the eaves spread above and below the ridge in the plan. Click once to accept, then STOP to leave the repeating command. The roof adds two sides and the counter goes to **10**.
4. **Display > Show All Levels** (around (322,188)) shows the walls under the dashed eaves and ridge. Hold on the plan. The rehearsed width is about **8 ft 10 in** overall. Use the preview to keep both eaves outside their walls.

### 06a · Save and reopen

1. **Project > Save As** (Project X 96, Y 171). In **HBCII Project Window**, the path field is near (468,445). Click it, press **Ctrl+X**, type `Test:`, and press **Return**. Click **New Path** around (296,446) if you need to refresh the list. Click **FILE** at (462,476), clear with **Ctrl+X**, type `FarmFinal` and press **Return**. Click **OK** at (656,447). An existing save prompts for overwrite. Use a fresh job-owned `Test:` directory for filming.
2. Verify that `FarmFinal.COORDINATES`, `.TYPES`, `.CUSTOM` and `.TEXT` are in the host `projects/` directory. For the filmed reopen, cut past the restart and boot of the same private Workbench copy. On the fresh CAD screen, select 18 × 12 ft again and use **Project > Open** (row Y 86). Enter `Test:` and `FarmFinal` in the same two fields, confirming each with Return. Click OK. **Display > Show All Levels** restores the full plan if the height filter is active. Show the saved wall gaps and all three horizontal dashed roof lines. The [reopened picture](picture.png) was taken with the work height reset to zero on a fresh launch.

### 06b · Check the elevation

1. **Scale > Scale > 45 × 30′** (same submenu, row about Y 125). The heading becomes `<< 50 ft. >>`. This wider setting fits the vertical height. At 18 × 12 ft the top of the elevation can be cut off.
2. On the right-hand View panel click **FRONT** (853,360). Then left-drag the lower **PULL ME UP TO SEE** screen by its title bar, from about (480,537) up to (480,205). The [front projection](rehearsal/front.png) has the window under the eave, near the left edge of the view.
3. Drag that same bar back from its raised position to Y 537. Click **LEFT** (853,416) and raise the bar again to about Y 216. The [left projection](rehearsal/left.png) shows the end profile and gabled ridge. The alternate views show projected outlines of other parts as well, so use the plan to show which wall carries each opening.

### 07a–07c · Read the estimate

1. Lower the bar to Y 537, click the unused drafting area to regain focus, and return to **18 × 12′**. Choose **Estimate > Show Item Cost** (Estimate X 686, entry Y 82). Wait for the blue marks and its selection prompt. Choose the mark in the middle of the solid **left short wall**, around (222,295). See the [selection frame](rehearsal/pick-cost.png).
2. When calculation finishes, lift **PULL ME UP TO SEE** from Y 537 to about Y 169 so all of the [detailed pricing sheet](rehearsal/short-wall-price.png) is visible. The useful rows are the framing labor, 24 linear feet of stock, 80 nails, and 7 studs. The short wall totals 45.82 in the stock price table.
3. Lower the bar and reactivate the plan. **Estimate > Show Cost Sum.** (row Y 59) runs the whole draft. Wait for the sheet, then lift the bar from Y 537 to Y 185. The [summary](rehearsal/summary-price.png) shows material **778.82**, labor **256.00**, overhead **92.45**, and total **1127.27** for the saved shell. Keep the calculation and the lift under the first words of 07c, then hold on the amounts. If your screen gives a different total, use the amount visible in the recording for the spoken line.

### 08 · End on the plan

Lower the report bar, reactivate the drafting window, and leave the full plan at 18 × 12 ft with all levels shown. Let the last line play over the two openings and the roof, then hold. The [cover frame](picture.png) gives the plan composition.

## Camera and pacing

- Record the emulator client at 30 fps. Keep the cursor and the changing picks, readouts, requesters and report reveals in sync with their lines. Use the script's final column as the hold after each spoken line. Aim for about six minutes, with the click that changes the drawing landing during its cue.
- For plan and menu work, the region from roughly client (52,18) to (906,526) contains the CAD workspace. For the lower-screen drags, keep the whole Amiga client area in view until the raised screen is in place, then punch in on the drawing or report for the explanatory line. Frame the front and left projections at the lower left, and give the short-wall report enough width for every column. Use a readable insert on the crosshair ruler during the 12-ft and 8-ft callout and on the estimate numbers when they are spoken.
- Finish at 1920 × 1080. From the repository root, create the voice clips with `shared/voice/speak OUT.wav "SPOKEN LINE"`, substituting the narration field from each cue. Read each line as a unit and trim waiting in the chooser, initial boot and calculation. Keep the closing hold and the pauses needed to read dimensions and prices.

## Drawing and exports for the production handoff

Copy the production film's four native companions from its `projects/` directory to the film's testdata directory, together with a screenshot taken after reopen. Use the actual save from the film. The [rehearsal set](rehearsal/README.md) gives the expected geometry and rows.

For the item report, use **Estimate > Print Item Cost** and pick the same left-wall mark as in 07a. If Workbench raises Printer Trouble, use Cancel in that requester. Bring Workbench to the front with **Left Amiga+N**, activate its window, and use the right-button **Workbench > Execute Command…** menu. Clear the command field with **Ctrl+X**, enter the following command, and press **Return**. Copy the resulting text file out of `projects/`.

```amiga
Copy RAM:item.file TO Test:FarmFinal-wall.txt
```

For the clean overhead IFF export, leave the reopened plan at 18 × 12 ft with all levels shown. Place the following three files in the host `projects/` folder as plain text. They worked with the launcher's RexxMast running.

**TakeIFF**

```amiga
Run >NIL: CadEaseLib:screensave <Test:iff-input >Test:iff-log
Wait 2 SEC
RX Test:show-top.rexx
```

**iff-input** contains `Test:FarmFinal.iff` followed by two blank lines. The equivalent host command is `printf 'Test:FarmFinal.iff\n\n\n' > iff-input`.

**show-top.rexx**

```rexx
/* Bring the clean CAD overhead drawing forward. */
address 'hbc2'
'SEETOP'
'VIEWBACK'
```

Use **Left Amiga+N** to reach Workbench. Click inside its window and take **Workbench > Execute Command…**. Clear the field with **Ctrl+X**, type `Execute Test:TakeIFF`, and press **Return**. Let the clean overhead screen stay frontmost until `iff-log` reports **Screen saved** and **Icon saved**. ScreenSave waits ten guest seconds and the output can appear before the write completes. Transfer `FarmFinal.iff` and `FarmFinal.iff.info`. Decode the IFF with FFmpeg to verify it and make the raster companion picture. FS-UAE also writes `.uaem` metadata beside its guest files. Transfer the CAD files, IFF and its Amiga icon, report, and verification pictures.
