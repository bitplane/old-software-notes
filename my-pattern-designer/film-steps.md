# Screen directions for the greenhouse trousers

Start from the demo's opening Fitted Shirt at 1024 × 768. Rebuild the pattern from an empty Measurement Wizard for the take. Use [setup.md](setup.md) to launch the Windows guest. Coordinates below are guest pixels measured from the top left of the fullscreen workspace. Wait for each step to finish drawing before clicking again.

| Cue | Approximate time | Screen |
| --- | --- | --- |
| 01 | 0:00–0:35 | Introduce the job and the program |
| 02 | 0:35–1:40 | Fill and save the Measurement Wizard |
| 03 | 1:40–2:35 | Draft the Pants Garment and inspect Front and Back |
| 04 | 2:35–3:55 | Rotate and lay out the pieces on folded cloth |
| 05 | 3:55–5:15 | Inspect and print the front and back tiles |
| 06 | 5:15–5:35 | Return to the whole pattern and finish |

Adjust the edit to the finished reads. Give the mouse time to show how each control opens. Hold the 4:3 interface pillarboxed in the wide frame for orientation. Crop to the chart, cloth readout or print detail when the narrator discusses it. Keep the pointer and the selected control visible during their action. Preserve the clean screen with both pieces in cue 03 for the closing hold.

## 01 · Opening

Use the opening demo splash with its program name and version or **Help > About** if the splash has already closed. Clear it before opening **Size**. Keep the Windows desktop and file paths out of the cut.

## 02 · Five measurements

1. Open **Size** (153,11) > **Measurement Wizard** (181,57). The simple setup defaults to **Misses'** under **Select Body Shape** (232,131). Use **<< Simple** if the expanded chart is showing, or **Clear** (366,317) if you need to start from empty fields.
2. Click **Height** (266,179), type **65**, then **Tab**. Enter **36** for **Bust**, **30** for **Waist**, **41** for **Hip** and **29** for **Inseam**, using **Tab** between fields. Press **Enter** from Inseam. All values are in inches. The name becomes `Misses' Size 10 / 12`. Hold the five inputs and name together.
3. Click **Measurement Set Name** (215,382), press **Home**, **Shift+End**, and type **Greenhouse Fit**. Click **Save** (182,437), **OK** on “Saving file Greenhouse Fit”, then **Save** (373,214) in the Windows Save As dialog. The file name is already supplied. Cut away from the native dialog before the path can be read. Click **Done** (242,438).
4. The `.mea` stores measurements. It can be reopened and used to draft the same pieces. The demo greys out the saved-pattern commands.

## 03 · Draft and inspect

1. Choose **Size** (153,11) > **Fit Test Patterns** (173,82). Click the **Pants Garment** radio (269,400). Once both pieces draw behind the dialog, click **Done** (436,478).
2. Hold **Show All Pieces** for the front and back together. Click **Front** (441,56). Point out the two blue waist darts, the curved crotch seam and the long green grain arrow. Click **Back** (502,56). Hold the top of the back at the same edit scale for the different curve and longer darts.
3. Click **Show All Pieces** (353,56). Keep the two outlines fully visible as you introduce the cloth. This is the slim full-length fitting draft. On two layers the pieces are cut as mirror pairs.

## 04 · Arrange the cloth

Use **File** (51,11) > **Fabric Layout** (71,207) > **Show current pattern** (514,101). The **Yardage Calculator** opens in the top left. **Bolt Width** is 45 inches and **Folded** is selected. We have a 90-inch length of plain cloth, so the useful doubled width is 22½ inches. The small vertical dimension of the outlined strip on screen is the width. Its horizontal direction is the grain direction.

1. Click **Calculate Shortest Length** (469,86). The boxes read **46.50 in / 1.292 yd**. Hold the readout and the hems hanging below the fold, so the viewer sees why the number alone is insufficient.
2. Select the front at (73,181). It turns red. Click **Rotate** (678,70) twice for a quarter turn. Drag from (142,248) to (230,184) to bring the piece inside the cloth. The red outline is horizontal with its hem at left.
3. Click **Zoom Out** (678,228) once. Click the lower part of the still-vertical back at (205,279). Click **Rotate** (678,70) twice. Drag the back from (222,232) to (369,187). It now lies to the right of the black front outline, with a little space between the two. The strip will extend to the position of the back when you recalculate.
4. Click **Calculate Shortest Length** (469,86) again. The rehearsed positions give **86.00 in / 2.389 yd**. Both outlines are inside the strip and 4 inches of the 90-inch length remain. A slightly different placement changes the readout. Use the exact positions for the spoken figures, or rerecord the figures to match the take.
5. Use **Exit** (667,482).

For the two precise drags, use `mon.py` with `'drag 142 248 230 184'` and `'drag 222 232 369 187'` if hand placement varies. Start the drags inside the outlines, keep the button held, and let the viewer see each piece move across the canvas.

## 05 · From the print view to paper

1. Open **File > Page Setup** before the take and verify **US Letter**, **Portrait**, left/right **0.5 in** and top/bottom **0.75 in**. Use **File > Print...** or the printer icon (33,41), which works on this fit test even with its red X. It opens **Ready To Print** at **25%**. On the front, hold the **Scale = 25%** label and the two tiles **A1** and **A2**.
2. Open the **Scale** arrow (96,44) and select **Show 100%** (105,138). The front grid now has 3 columns, A–C, and 5 rows. Start at **A1** (76,190), then left-click **B1** (102,190) to view the adjoining sheet without selecting it. Right-click B1 and show it turn blue. Circle 1 on A1's right edge is circle 1 at B1's left edge. Hold the red numbers and the **Page A1** or **Page B1** labels long enough to read.
3. Click **Select All** (57,456), then **Print Selected Page(s)** (105,433). Press **Enter** in the Windows Print dialog for **Apple Color LW 12/660 PS** on **FILE:**. In **Print To File**, enter `C:\OUT\FRONT.PS`, **Enter**. Cut the path out of the edit.
4. Click **Next Pattern Piece** (91,480). The back inherits the scale and current selection. Check **100%**, click **A1** if still showing B1, and hold the label **Pants Sloper, Back Right**. Use **Select All**, **Print Selected Page(s)** and **Enter**, then write `C:\OUT\BACK.PS`. Both outputs are 15 sheets at 100%. The program prints A1, B1, C1, then A2 and across each following row. Join paper at the numbered side circles and the row edges. Keep printing at actual size in any downstream print dialog.
5. **Done Printing** returns to the workspace. This build mislabels the unchanged trouser outlines “#11 Blouse” immediately after printing. Make the closing cut directly from the back print view to the clean two-piece hold from cue 03.

## 06 · Closing view

Hold the front and back together for the last thought. The test pair is basted in scrap cloth to check how the fit changes when the wearer crouches. The measurement set and paper pieces give a repeatable starting point for those adjustments.
