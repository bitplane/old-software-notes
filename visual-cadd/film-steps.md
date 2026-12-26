# Screen steps

Use the cue numbers in [script.txt](script.txt). Times are approximate editing anchors. At 125–135 words a minute, the voice, tool changes and holds should give about five to six minutes. Start with a live view of the completed face from cue 12, then cut to the blank editor. Match each change to the words about it. Hold the Radial Copy result, the new measurements and the layer change long enough to read them.

## Controls and views

Use the 1280 × 900 hidden display setup in [setup.md](setup.md). The positions below are measured from the top left of the maximized display, including its window frame. The canvas is approximately x30–1262, y76–864. Check the geometry and status prompt before any pick if the UI layout differs.

Type command letters directly in the drawing, with no Enter. For example, type C then 2 for `C2`. A typed point or value followed by ↵ means press Enter. Keep **ABS** and **Ortho OFF** in the status bar. `MO` sets Absolute and `CF` releases the cursor constraint if needed. For edit fields in the old toolbars, use Home then Shift+End to select the old value. Move the cursor into the canvas to see a tool preview. Keep it in blank space during holds. Esc exits a tool. F9 redraws the current view.

**View A** is `ZW` then `-85,-68` ↵, `100,68` ↵. The center is about (603,470) and a millimeter is about 5.8 pixels. Use it through the shaft dimension. **View B** is `ZW` then `-110,-82` ↵, `110,72` ↵. The center is about (647,445) and a millimeter is about 5.1 pixels. Use it for the small-hole callout and outer size. **Final view** is `ZW` then `-123,-84` ↵, `83,72` ↵, which centers the artwork with its left-hand callout. Use `ZW` after the units are set. The menu is **Zooms > Window**.

For full interface shots, center 1536 × 1080 on the 1920 × 1080 canvas to keep the source pixel aspect. Cut in to the relevant control or part of the drawing when the narrator reads values. Keep the corresponding hole or edge in frame with its number. A detail shot can use a crop of the same capture, keeping the full interface on screen while the operator types. Avoid placing any caption over the prompt at the bottom left. Use steady redraws and real-time movement.

In View A, a crop around x315–890, y435–705 contains both screw holes and the 76 mm dimension. The shaft circle and its callout fit around x510–945, y380–600. In View B, x80–493, y417–554 contains the left screw and its typical diameter callout. For the outer size, View B at x312–983, y423–850 contains both rim picks and the 120 mm dimension. The [final view](rehearsal/picture.png) has the complete artwork between about x223 and x1051, y137 and y820.

## Build the drawing

| Cue | Approx. start | What the viewer sees |
| --- | --- | --- |
| 01 | 0:00 | Finished face without cyan dimensions. Let the viewer read FINE, GRIND and COARSE. Cut to the blank editor before cue 02. |
| 02 | 0:24 | Show the Numeric settings and the status line in the empty editor. |
| 03 | 0:50 | White rim appears on “a hundred and twenty across.” Add the shaft hole on “twelve out.” |
| 04 | 1:18 | One small hole left, one right. Show the symmetry full-frame. |
| 05 | 1:44 | Set yellow and draw the seed tick. It is the only line beyond the right screw, with a visible gap to the rim. |
| 06 | 2:05 | Show the selected tick and a closer view of the two fields on the Radial Copy bar. Commit at the origin when the voice says “zero, zero again.” |
| 07 | 2:33 | Hold the full arc of nine ticks and the three holes. |
| 08 | 2:51 | Show a text entry, then let the three labels appear one by one. Frame the upper face for their hold. |
| 09 | 3:20 | Show the snaps on the lower edges of the screw holes. Cut closer on the finished 76 mm dimension and both arrows. |
| 10 | 3:51 | Show the shaft callout, then the left screw callout and `TYP` in the preview field. Keep each number with the circle that it measures. |
| 11 | 4:16 | Show the two opposite rim picks, then hold the 120 mm dimension below the plate. |
| 12 | 4:37 | Toggle the cyan layer off, hold on the plate, then bring the dimensions back. Capture the clean face for the opening. |
| 13 | 5:03 | Save and close. Return on the reopened native drawing, with all callouts legible. Hold through the last line. |

### 02. Units and view

In **Utilities > Settings > Numeric** (`TBN`), choose **Millimeters** for both **Entry & Display Unit** and **Dimension Unit**. Under **Numeric Dimension**, choose the top **Decimal Places** option (zero places). Keep the two **Units** boxes on. Leave Numeric Display at four places. Press **OK**. Set View A. On layer 0, type `CP` then `15` ↵ for white. The property swatch should show `000` in white. `CP` is the color field on the **Draw > Properties** bar.

### 03–04. Four cut circles

Use **Draw > Circle > 2-Point** (`C2`) for every row. Enter the center and the rim point separately, then Esc. Start the next circle with a fresh `C2`. The second point is on the circumference.

| Circle | Center ↵ | Rim point ↵ |
| --- | --- | --- |
| Rim, Ø120 | `0,0` | `60,0` |
| Shaft, Ø24 | `0,0` | `12,0` |
| Left screw, Ø5 | `-38,0` | `-35.5,0` |
| Right screw, Ø5 | `38,0` | `40.5,0` |

### 05–07. One tick, then nine

1. Type `CL`, `1` ↵ to set layer 1. Type `CP`, `14` ↵ for yellow. Use **Draw > Line > Single** (`LS`), `46,0` ↵, `54,0` ↵, Esc. Move to blank space so the crosshair does not obscure the line.
2. Type `SB` (**Edit > Select > Object**) and click the middle of the yellow tick near (891,470) in View A. The selection count should be **S 1**. Type `RC` (**Modify > Copy > Radial Copy**).
3. In the **Number of Copies** field near (176,60), replace the value with `8`. In **Span Angle** near (323,60), replace the value with `180`. Use Home, Shift+End at each field. Press Enter from the Span Angle field to accept the toolbar fields, then type `0,0` ↵ once. The editor copies the tick around the center and returns to selection. Expect nine visible ticks, including the original, at 22.5° intervals from right through top to left. If there is a bad copy, Ctrl+Z once and start with just the seed selected. A span shown as 9144 on entry is the inherited default after the unit change. Overwrite it with 180 as above.

### 08. Lettering

Open **Utilities > Settings > Text/Att** (`TBT`). In **Text Settings** use `helvet`, height `5.5`, rotation `0`, aspect `1.0`, Justify **Center**, and color **14**. Leave **Use Text Layer** clear so the lettering goes on current layer 1. Leave Fill Text clear to match the outlined lettering from the rehearsal. Press **OK**.

Each entry uses **Draw > Text > Text Line** (`TL`), then the anchor ↵, then the word in the **Text** field. Enter accepts the line. Enter on the empty line commits the text, then Esc leaves the tool.

| Anchor | Word |
| --- | --- |
| `0,29` | GRIND |
| `-34,10` | FINE |
| `32,10` | COARSE |

### 09. Spacing between screw centers

1. Set layer 2 with `CL`, `2` ↵. Set color 11 with `CP`, `11` ↵. In **Utilities > Settings > Dimension** (`TBD`), keep **Aligned**, **Single** and **Open Standard**. Set **Arrow Size** `3`; **Extension Offset** `1`, **Above** `2`, **Below** `2`. In **Display > Dim Parts**, select **All**, then color **11**. Leave **Use Dim Layer** clear so new dimensions go on layer 2.
2. In the **Dim Text** tab of the same dialog (`TBX` opens it directly), keep `engineer`. Use height `4`, **Horizontal**, **In Line**, **In Line Dist** `2`, and **Centered**. Leave Prefix, Suffix and Overwrite clear. Click **OK**. The factory height, arrows and extension allowances are much larger than this part. Set these before the recording if the main sequence needs fewer dialog shots.
3. In View A type `DL` (**Draw > Dimension > Linear**). At **Select Line or Snap**, type `SN` (**Snaps > Center**) and pick the bottom of the left screw circle near (383,484). Type `SN` again and pick the bottom of the right screw circle near (824,484). Enter `0,-35` ↵ for the dimension line and press Esc. The line should read **76mm** between the two cyan extensions.

### 10. Diameters for shaft and screws

1. In View A type `DD` (**Draw > Dimension > Diameter**), then click the bottom of the shaft circle near (603,540). The **Dimen Preview** field reads `24mm`. Click the preview bar's **OK** at about (520,59) to resume placing the dimension. Enter `14,-17` ↵ and Esc. The final callout uses the diameter sign automatically.
2. Set View B. Type `DD` and pick the lower left of the left screw circle near (445,454). The preview field reads `5mm`. Click inside it, press End and append a space followed by `TYP`. Click **Apply** near (435,60), then **OK** near (520,59). Enter `-54,-15` ↵ and Esc. Read back **Ø5mm TYP**. The note applies to both matching holes. It is written in the annotation, so redo the note if the hole size changes.

### 11. Width of the blank

In View B type `DL`, then `SQ` (**Snaps > Quadrant**) and pick the far left edge of the white rim near (340,445). Type `SQ` again and pick the far right edge near (953,445). Enter `0,-73` ↵ and Esc. Read back **120mm**. Keep the 76 mm and 120 mm readings in separate close shots so their extension lines are clear.

### 12. Hide and restore the dimensions

Open **Utilities > Layer Manager** (`MGL`). Click layer 0, press Enter, type `CUT`, Enter. Repeat for layer 1 `MARKS` and layer 2 `DIMENSIONS`. Double-click **CUT** to make it current. Click **DIMENSIONS** once, then click the toolbar's light bulb to hide it. A gray name is hidden. Click the dialog's X, then set `ZW` to `-101,-72` ↵, `101,72` ↵ for the centered face shot. Capture enough for both this cue and the opening.

Reopen the manager and wait for it to show. Click **DIMENSIONS** and the light bulb again. Close the manager. If the manager covers the drawing, close it before holding on the result, or move it clear before the shot from the host with `DISPLAY=:$FILM_DISPLAY wmctrl -r 'Layer Mgr' -e 0,45,115,-1,-1`. On a fresh 1280 × 900 setup, the initial manager was at (661,95), the three rows were around y173, 187 and 202, and the bulb around (678,130). Check the controls on your display before acting. Set the Final view with all three layers visible.

### 13. Save and reopen

Press Ctrl+S. The launch described in [setup.md](setup.md) already names the blank document `MILLDIAL`. Type `FC` to close the document. Reopen with **File > Open File**, Alt+N, then the full guest filename and Enter. The first recent drawing in **File** is also the saved native file immediately after a clean save. Keep the picker and recent-file paths outside the edit. The reopened file retains the Final view. If the view changed, repeat Final view and F9. End with all dimensions visible. Make the exchange files afterward using [setup.md](setup.md).
