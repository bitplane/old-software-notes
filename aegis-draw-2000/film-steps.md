# Film the sap bucket lid in Aegis DRAW 2000

Aim for about six minutes. Start with the finished lid in the program for cue 01a, and cut to a blank drawing for 01b. The film is a rebuild from a blank sheet. Follow [script.txt](script.txt) in cue order. Its last column is a suggested hold after the words. Use [picture.png](picture.png) for the final framing and [hanger.png](hanger.png) for the fit check.

## Start the private Amiga

Use a fresh private work folder and one of your assigned hidden display numbers. Run the command below from the workshop root with `WORK` set to the folder and `N` to the display number without the colon.

```sh
PLAN="$(pwd -P)/programs/aegis-draw-2000/new/film/plan"
"$PLAN/start.sh" "$WORK" "$N"
```

The launcher copies the two read-only disks, writable `Data:` installation, FS-UAE and Kickstart into the private workspace. It runs a hidden 960 × 720 Xvfb with its own authority file. Allow Workbench to come up. Double-click **Data** at (101,92) and then **Draw2000** at (193,245) in the Data window. The working volume is **Data**. The other Workbench floppy is **Data Disk**. The default DRAW 2000 window starts at about (52,19) and ends at (853,526). Keep its size and position for the coordinates below.

Use a second terminal for input and screen grabs.

```sh
cd "$WORK"
export DRAW_DISPLAY="$N"
"$PLAN/actions.sh" boot
tools/ui shot frame
```

Choose either the two manual launch clicks or the `boot` action. Each subsequent action is a separate chapter, run from the work folder with the same environment. Use the actions to check a rehearsal. When filming, follow the gestures below and give each selection, typed value and redraw time to register. With the launcher still running, `printf 'restart\n' > run/control` cold-boots the same private disk and `printf 'stop\n' > run/control` shuts down the owned emulator and display.

## Screen and pacing

- Hold the **right** mouse button from the top-level menu heading (y=25) until the item is highlighted. To enter a submenu, move sideways at the parent item's height before moving up or down inside the submenu. Release over the chosen item. Use the visible **Tools** menu for each drawing tool. A plain F5 left Line active in rehearsal.
- For exact entries, select the tool, move the pointer onto the canvas, press **Esc**, and check the prompt. Click the black entry field at (440,42), press **Ctrl+X**, type the given values with commas and press **Return**. The strip closes when the entity is made. Keep the whole strip in view while typing an example with narration. The red crosshair and mouse stay on screen. Release each button or key and wait for the next displayed state.
- Record the hidden display with its `run/Xauthority-N`. Frame around the DRAW 2000 screen, roughly x=48–908 and y=15–530 on the 960 × 720 source. Fit that crop into 1920 × 1080 at 30 fps with dark padding as needed. Check that the program's top menu and Numeric strip survive the crop. For the notch dimension, use source detail from x=220–465, y=49–175. For the handle span, use x=220–465, y=219–319. Cut or ease into each detail after its numeric entry so the audience can read the value. Keep the tool or menu visible when it is being used. Full-screen shots from the Amiga followed by close-ups of the canvas can be cut from the same take.
- Capture completed views with the pointer on a border, e.g. (62,519). Keep the emulator boot, host paths and desktop off screen. In the Save/Open shots use the program's own file field and the short drawing name. Leave a still moment at the end after the fit has been explained.

## Layout reference

Use decimal entry and one unit per inch. The 10-inch cut is centered on (6.5, 6.5). A0 is the white cut, B0 is the cyan hanger envelope, and C0 is the peach dimension and notes layer.

| Feature | Intended geometry |
| --- | --- |
| Round edge | Radius 5. Long sweep from the left mouth at (5.1,11.3) to the right mouth at (7.9,11.3). Angles 106.2602° and 73.7398°. |
| Notch | Sides at X=5.1 and 7.9, floor Y=9.75. Clear width 2.8. |
| Handle holes | Centers (4.5,6.5) and (8.5,6.5). Radius 0.125 for both. Four inches between centers. |
| Existing hanger | Rectangle from (5.25,10.25) to (7.75,11.75). The fit leaves 0.15 inches each side and 0.5 inches below. |
| Notes | Title at the right and the blank diameter, notch width, drill diameter and hole spacing underneath. |

## Take in cue order

| Time | Cue | Action |
| --- | --- | --- |
| 0:00–0:34 | 01a–b | Hold the reopened drawing. Point to the cutout and both drill holes as they are mentioned. Cut to the untitled DRAW 2000 sheet. |
| 0:34–1:12 | 02a–b | Set the drawing format and make it easy to see. |
| 1:12–1:55 | 03a–b | Select white, increase the line weight, and make the arc. Show the complete numeric field before Return. |
| 1:55–2:25 | 04 | Use the exact Polygon path. Point along the three notch edges after committing. |
| 2:25–3:07 | 05a–b | Make the two holes as separate gestures. Show the first circle before opening the numeric strip again. |
| 3:07–3:56 | 06a–b | Draw the reference rectangle in cyan, look at its clearance, and hide its layer. |
| 3:56–4:47 | 07a–b | Add the projection marks and two dimension lines. Let each value be read. |
| 4:47–5:28 | 08a–b | Add the title and shop notes. Let the first line finish drawing before adding the next. |
| 5:28–6:06 | 09a–b | Save, reopen, and hold the final drawing. |

### 02 · Format the sheet

**Options > Format** opens **Drawing Format**. Keep the default name and origin. Click Width (181,136), clear with Ctrl+X and enter `19`. Click Height (382,136), clear and enter `13.5`. Scale stays 1. Click **Modify** (126,170), then **Display > Full Display**. **Display > Grid On/Off** hides the grid. Choose **Preferences > Grid Snap > Off** and **Preferences > Data Snap > Off**. Read back `G:OFF D:OFF` in the title. The supplied defaults already have Filled, Smoothing and Rounding off. The action is `setup`.

### 03–05 · Draw on A0

1. In **Colors**, choose white, first swatch on the bottom row (697,106). In **Options > Line Weight**, select the second line sample (600,57). Under **Tools > Arc** (278,91), enter `6.5,6.5,5,106.2602,73.7398`. The program wraps forward through zero degrees and leaves the gap at the top. The action is `rim`.
2. Under **Tools > Polygon** (278,65), enter `5.1,11.3,5.1,9.75,7.9,9.75,7.9,11.3`. Enter exactly four X,Y pairs. Repeating the first pair would put a fourth side across the mouth. The action is `notch`.
3. Under **Tools > Circle** (278,105), enter `4.5,6.5,0.125` and then `8.5,6.5,0.125`, each in a fresh Esc strip. The circles are centered near (262,257) and (418,257) in the full view. The action is `holes`.

### 06 · Check the hanger on B0

1. **Preferences > Layer** opens **Active Layer**. In row 0 click B (310,86), then **OK** (327,200). Choose cyan, third swatch on the second row (783,64). Select the first sample under **Options > Line Weight** (600,51). Under **Tools > Rectangle** (278,51), enter `5.25,10.25,2.5,1.5`. The cyan outline sits inside the white sides with visible clearance. The action is `hanger`.
2. Point to the white notch and then to the cyan lower edge. For an edit close-up, the two shapes fit in the source region x=266–415, y=53–156. Return to the full program before opening the menu.
3. Select **Preferences > Layer > C0** using C in row 0 (326,86) and **OK**. Choose **Display > Layers Shown**. In **Layers Displayed**, click B in row 0 and click **OK**. Let **WAIT** clear. The cyan rectangle should disappear and the white outline stay. The action is `layer-off`.

### 07 · Dimension on C0

Choose peach, third swatch on the third row (783,86), and the first line weight. **Options > Font Size** opens a requester with Width (182,136) and Height (380,136). Replace them with `0.28` and `0.49`, then click **Modify** (124,172).

With **Tools > Line** (278,38), make four short projection lines using the numeric strip, one per row below. With **Tools > Dimension** (278,145), make the two horizontal measurements. Keep the close-up long enough to read the completed pair.

| Tool | Numeric entry | Result |
| --- | --- | --- |
| Line | `4.5,5.18,0.95,90` | Left hole projection |
| Line | `8.5,5.18,0.95,90` | Right hole projection |
| Line | `5.1,11.38,0.57,90` | Left notch projection |
| Line | `7.9,11.38,0.57,90` | Right notch projection |
| Dimension | `4.5,5.35,4,0` | Handle span |
| Dimension | `5.1,11.78,2.8,0` | Mouth width |

The action is `dimensions`. All six entries use fresh Esc strips.

### 08 · Letter the sheet

In **Options > Font Size**, enter width `0.40`, height `0.78`. Choose **Tools > Text** (278,131). Click the title anchor and type the text followed by Return. Then set the font to width `0.29`, height `0.55`. Give the title a thin rule with **Tools > Line** and numeric entry `12,9.65,6.2,0`, then switch back to **Text**. At each anchor, click once, type the indicated text and press Return. The coordinates are for the full view from step 02.

| Anchor px | Text |
| --- | --- |
| (551,130) | `SAP BUCKET LID` |
| (551,179) | `10 IN. ROUND BLANK` |
| (551,215) | `2.8 IN. NOTCH` |
| (551,251) | `2 X 1/4 IN. DRILL` |
| (551,286) | `4 IN. ON CENTER` |

The action is `notes`. The text and thin rule stay peach.

### 09 · Save and display the result

Use **Project > Save As > Drawing**, with the drawer `Data:Drawings` and the filename `SAPLID`. Click **OK**. Use **Project > Open > Drawing** and accept **Kill Existing Drawing?** once the save has completed. Verify the drawer, then select the extensionless `SAPLID` and confirm. The title changes to the saved name. Compare the result with the reference picture. The actions are `save` and `reopen`.

The disk file includes all three layers. If a fresh launch shows the grid or hanger again, switch off **Display > Grid On/Off** and hide B0 in **Display > Layers Shown**. For the opening shot, copy the extensionless rehearsal drawing into the new private `guest/Drawings` under its own name before boot and use **Open > Drawing**. Capture the opening shot separately, then start the blank-sheet take from a fresh launch.

## Files for the eventual film

Keep the finished film's native file, a picture of it reopened, and a README with its dimensions and layer assignments, under the program's `new/testdata/` when producing the film. Save the final cut-and-annotation view as **Project > Save As > IFF Bitmap**, and export **Save As > Plot** with the **HP 7475A** profile. For the other Save As outputs, keep a palette and settings file under distinct basenames. In a disposable copy of the drawing, isolate A0, group the outline and holes as `LID`, then save the part and its part list. The [rehearsal README](rehearsal/README.md) gives the checked output details.
