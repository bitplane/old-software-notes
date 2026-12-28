# On-screen sequence

Match the eight cues in [script.txt](script.txt). Times are approximate. Run the drawing at a working pace and let the viewer see each result before going on. The screen coordinates below are from the 1024 × 768 layout in [setup.md](setup.md), measured from the top left of the X display. Follow the named controls first if a dialog moves. All clicks are left unless specified.

With a maximized drawing, the menu labels are File (34,40), Draw (69,40), Settings (236,40) and Window (291,40). With no maximized drawing they are File (17,40), Draw (53,40), Settings (219,40) and Window (275,40). The Toolbox stays near the upper left. The menu route **Draw → tool** opens a second popup beside that tool in the Toolbox. Choose its entry dialog or **Position** there.

For numeric fields, click inside, press **Home**, then **Shift+End**, and type the new value. This selects the whole existing value in the Win16 edit box. Tab out of the last numeric field before clicking **OK**. When setting up fields in a crop, let the pointer and resulting value sit briefly before moving on.

## 1. Finished drawing / 0:00

Start on the reopened sheet with both blue centerlines and the footer in view. Show the full outline and the holes together. The finished drawing fills roughly x=85–815, y=109–660. Keep the real editor and pointer on screen. Cut to a fresh drawing at the end of the opening line. For a reference opening during rehearsal, use [DRAINBRD.SSD](rehearsal/DRAINBRD.SSD) and the open sequence in cue 8.

## 2. New sheet and box / 0:25

1. With the main SunsetCAD window maximized, choose **File → New** (17,40 then 34,61 when there is no drawing). In **Drawing Setup**, choose **A (8.5 × 11 in.)**, **Landscape**, **Inches** and **Show page border**. Set **Scale** to `1` and **Origin X** and **Y** to `0`. On a fresh prefix, **Inches** at (30,245) is the important change from the defaults. Click **OK** (260,94).
2. Choose **Window → Cascade** (275,40 then 290,61) if the work area stays gray or the child window has no usable view. Once the child drawing appears, maximize it with its middle title button (764,65). Click the sheet icon, **Zoom Page**, in Toolbox row 2 column 1 (20,123). The paper should run almost from (4,49) to (895,739). Keep that view through the two mouse-based edits.
3. Open **Draw → Box** (69,40 then 78,77), then select **Box Entry Dialog** from the Toolbox popup (152,151). Enter these four values in **Box Entry**.

   | Fields | X | Y |
   |---|---:|---:|
   | Start Corner | 1.5 | 1.75 |
   | Relative (Size) | 8 | 5 |

   The Start Corner fields are at (57,99) and (57,120). Relative fields are at (211,99) and (211,120). Tab out of the last value. The **End Corner** fields should read 9.5 and 6.75. Click **OK** (310,92). The visible sides should be at x=126 and 774, y=191 and 597. Leave the number entry visible while the narrator gives the stock size.

## 3. Round the corners / 1:12

1. Check that **Object Pick**, the first button in the Toolbox's bottom row (20,313), is depressed. Then click **Explode** (48,230, row 6 column 2). Click the bottom edge (400,597) and hold for a moment so the picked box shows dotted. Right-click to accept the pick. The four sides now pick separately.
2. Click **Fillet** (48,177, row 4 column 2). Pick the two strokes just beyond the intended tangent points, using the two picks in order below. After the second pick, **Fillet Radius** opens. Replace the first radius with `0.5` (field 63,110) and click **OK** (162,97). The tool stays active and remembers the radius. Confirm `0.5000` in each subsequent dialog before accepting.

   | Corner | First stroke pick | Second stroke pick |
   |---|---|---|
   | Lower left | (170,597) bottom | (126,550) left |
   | Lower right | (725,597) bottom | (774,549) right |
   | Upper right | (774,239) right | (725,191) top |
   | Upper left | (173,191) top | (126,239) left |

   Hold on the first round corner before doing the other three. Focus the picture on the corner after the radius dialog closes so the viewer can see the two remaining straight runs and the tangent arc. Move the pointer to each pair of strokes in order.

## 4. First hole / 1:58

Open **Draw → Circle** (69,40 then 78,95) → **Circle Entry Dialog** (161,178 in the Toolbox popup). Use **Centre - Radius**, which also takes a diameter. Set **Centre X** (64,188) to `2.5`, **Y** (64,209) to `2.75`, and **Diameter** (204,209) to `0.375`. Tab to update **Radius** to `0.1875`, then click **OK** (216,94). The first circle is at about (206,516), with the rim about 15 pixels from its center. Let it sit by itself for a beat.

## 5. Repeat the hole / 2:26

1. Click **Array** (74,259, row 7 column 3). Click the seed circle's right rim at (220,516). The rim should turn dotted. Right-click once. The [Array dialog](rehearsal/array-dialog.png) should open in **Rectangular** mode.
2. Set **Columns** (49,180) to `5` and its **Spacing** (114,181) to `1.5`. Set **Rows** (48,223) to `3` and its **Spacing** (114,223) to `1.5`. Tab out, hold on the four settings, then click **OK** (265,97). Return to the wide view as the other fourteen circles appear. Positive spacing goes right and up. Both counts include the seed circle.
3. The three row centers are at y≈516, 394 and 272. Keep all five columns in view while the narration describes the far margins. Toolbox **Redraw** (20,178) clears any leftover selection marker. For a recovery save, use **File → Save As** at this point and type `WORK.SSD` during rehearsal or between recording sections.

## 6. Centerlines / 3:10

1. Click the current-layer box in the status bar (499,762) to open **Layer**. Select row **1** (90,143). Replace **Name** (475,138) with `CENTERLINES`. Leave **Active** (444,158) checked and **Display** (444,184) on. Open **Color** (514,243) and choose the dark blue swatch (480,275), immediately below black. Open **LineStyle** (514,281) and choose the second swatch, **Dash** (476,313). Click **OK** (423,73) and verify `CENTERLINES` in the status bar.
2. Choose **Settings → Snap** (236,40 then 243,61). Enter `0.25` as **Snap Value** and click **OK** (195,105). If **Snap** is off, click the Toolbox **SNAP** button (74,312) once. Confirm that **Toggles → Snap** is checked if there is any doubt.
3. Click the Toolbox **Line** icon (101,97). If its popup appears, choose **Position** (143,108). The menu route is **Draw → Line → Position**. When the cursor moves to the first point the status should read `X:1.0000 Y:4.2500`. The black crosshair spans the sheet while placing. Right-click after each two-point line to end that chain.

   | Line | First click (CAD X,Y) | Second click (CAD X,Y) |
   |---|---|---|
   | Across middle row | (85,394) → (1, 4.25) | (815,394) → (10, 4.25) |
   | Through middle column | (450,618) → (5.5, 1.5) | (450,172) → (5.5, 7) |

   Click **Redraw** (20,178) to leave the two blue dashed lines visible without the full-sheet crosshair. The vertical line runs through three holes and the horizontal one through five.

## 7. Lettering and layers / 4:02

1. Open **Layer** from the status bar again. Select row **0** (90,129), ensure **Active** is checked, and click **OK**. Confirm **Layer No. 0** in the status bar. Open **Draw → Text** (69,40 then 80,181) → **Text Entry Dialog** (163,315). In **Text Entry**, set **Centre**, **Liberation Sans**, angle 0 in degrees. Make the two entries below. The second occurrence of the dialog remembers the most recent settings, including **Bold**. Clear that box for the footer.

   | Entry | Text | Position (X,Y) | Height | Width | Bold |
   |---|---|---|---:|---:|---|
   | Title | `CIDER PRESS DRAIN BOARD` | (5.5, 7.4) | 0.42 | 0.24 | On |
   | Footer | `8 x 5 IN   \|   15 HOLES, 3/8 IN DIA   \|   1-1/2 IN SPACING` | (5.5, 0.95) | 0.28 | 0.16 | Off |

   The text field initially has focus. Position fields are at (61,110) and (61,133). **Centre** is at (30,219), **Bold** at (127,226), **Height** at (328,203) and **Width** at (328,232). Tab out of Width before clicking **OK** (422,97). Use **Redraw** after the footer. Hold on that line while the narrator describes what it records.
2. To show the [clean board view](rehearsal/guides-hidden.png), open **Layer**, select row **1**, clear **Display** and click **OK**. Click **Redraw**. To restore the guides, reopen **Layer**, select row **1**, check **Display**, select row **0** to make it active with **Active** checked, and click **OK**. Click **Redraw** again. Save with the dashed guides visible and **Layer No. 0** in the status bar.

## 8. Save and reopen / 4:49

1. Choose **File → Save As** (34,40 then 64,112). Type `DRAINBRD.SSD` into the selected **Save As File Name** field and press **Return**. The file goes in `C:\SUNSET`. Hold for the new name in the editor title bar.
2. Click the drawing child **X** in the menu bar at the far right (1020,39). The application remains open. With no drawing active, choose **File → Open** (17,40 then 36,77). Type `DRAINBRD.SSD` over the selected filter and press **Return**. You can also double-click the filename in the list.
3. If the sheet opens white or gray, choose **Window → Cascade** (275,40 then 290,61), maximize the drawing child at (764,65), and click **Zoom Page** (20,123). These steps were used for the [reopened drawing](rehearsal/DRAINBRD.png). End on that full view and hold for at least three seconds after the last word.
