# Screen steps

Time ranges are edit targets. They leave room for the mouse to reach each tool and for the results to register. The short on-screen close-ups are crops of the program window. The pixel positions are from the maximized 1280×720 recording setup and start at the top left. Use the visible controls if any window has moved.

| Time | Voice | Picture |
| --- | --- | --- |
| 0:00–0:25 | 01 | Completed top in Details, then cut to an empty Draw window. |
| 0:25–0:52 | 02a | New pattern piece, individual measurements, name and units. |
| 0:52–1:25 | 02b | Open Increments and enter the width and length. |
| 1:25–1:55 | 03 | Build the top edge, with a close-up on the 28 cm result. |
| 1:55–2:33 | 04a | Place the two points down the dotted diameter. |
| 2:33–2:59 | 04b | Copy the top length for the lower side and close the back. |
| 2:59–3:29 | 05 | Make the semicircle and show both joins. |
| 3:29–4:00 | 06a | Click the boundary in order and show the node list. |
| 4:00–4:24 | 06b | Add the allowance, switch to Details and save the first pattern. |
| 4:24–4:56 | 07 | Edit the width, show the update at fixed zoom and save a second pattern. |
| 4:56–5:24 | 08 | Build and view the A3 layout. |
| 5:24–5:52 | 09 | Save the PDF, then return to the complete sheet. |

## 01–02. Start and set the size

1. Open the rehearsal `SleeveBoardWide.val` with its companion `.vit` on the hidden display. Press **Ctrl+E** for **Details**, **Ctrl+=** for **Zoom fit best**, then use the toolbar minus once. Move the pointer along the inside and outside lines during the introduction. Start the actual draft in a fresh empty window.
2. In the fresh window use **Pattern piece → New pattern piece** (**Ctrl+Shift+N**, green plus at about 260, 62). In **Measurements**, choose the sewing machine picture at right for individual measurements. Answer **Yes** to the notice.
3. In **Individual measurements**, set **Pattern piece name** to `Sleeve Board`. Keep **New measurements** selected and **Centimeters** in the units dropdown. Click the icon beside the lower **Path** field and save `SleeveBoard.vit` in your private drafts folder. Trim that file picker from the film. Accept the **Individual measurements** dialog. The first point is A.
4. Open **Measurements → Table of variables** (**Ctrl+T**, grid toolbar icon). Click **Increments**. Click the green plus at the lower left once. Double-click the first row's **Name** cell and change `Name_1` to `Cover_W`. Press **Enter**. After the table refreshes, double-click that row's visible **Base value (cm)** cell, replace its value with `16` and press **Enter**. Wait for the refresh.
5. Add the second row the same way, `Cover_L` with base value `36`. Both values should be visible together before closing the table using its title-bar X. The individual body-measurement table stays at its defaults. The two sizes are local to the pattern.

## 03–04. Build the straight sides

1. Press **Ctrl+0** for **Original zoom**, then use the **Zoom out** toolbar button five times (around 628, 62). In the rehearsal A was now at 666, 438. Use **Ctrl+left mouse drag** on the canvas to pan A near 276, 235. The area to the right and below A should be clear. At this zoom the initial draft occupies about 525 by 234 pixels.
2. On the **Point** tab choose the first icon, **Point at distance and angle**, near 42, 154. Click the base point, then click blank canvas in the approximate direction of the new point. This opens the tool dialog. Enter **Length** and replace the previewed **Angle** with the exact number. Check the **Point label** and **Type of line**. Keep line color black. Wait for the calculated size above the field and the **OK** button. Repeat with the same tool for each row.

| Click base | New label | Length expression | Angle | Line style | Point in rehearsal |
| --- | --- | --- | ---: | --- | --- |
| A | A1 | `Cover_L-Cover_W/2` | 0 | Solid | 684, 235 |
| A1 | A2 | `Cover_W/2` | 270 | Dotted | 684, 352 |
| A2 | A3 | `Cover_W/2` | 270 | Dotted | 684, 469 |
| A3 | A4 | `Line_A_A1` | 180 | Solid | 276, 469 |

   **Type of line** uses line samples. The dotted sample is directly above the solid sample in the dropdown. For A1, select the **Increments** radio button to show the names beside the expression if useful. For A4, **Length of lines** lists the dependency. Use the exact capitalization in the table. Leave the formula visible while its result reads 28 cm, or 8 cm for each half-width. In the rehearsal the dialog's **Length** and **Angle** editors were near 530, 105 and 530, 170, with **OK** near 615, 592.

3. Click **Line** in the left toolbox, then **Line between points**, the first diagonal icon (near 42, 186 when that tab is open). Click A4 and then A. This directly adds a solid black back edge. Hover away to show the three solid sides and the dotted diameter.

## 05. Round the nose

1. Open the **Arc** toolbox (left tab), choose its first icon **Arc** (about 42, 247), and click A2.
2. In the **Arc** dialog enter **Radius** `Cover_W/2`, **First angle** `270` and **Second angle** `90`. The three editors were near 500, 102, 500, 169 and 500, 236. Keep **Center point** A2 and black. Wait for the numeric radius of 8 cm, then click **OK**.
3. The arc bulges right and meets A1 and A3. The visible direction arrow points down the outer edge. Hold this view while the narration describes the join.

## 06. Make the sewing and cutting outlines

1. Open the **Detail** tab, then **Seam allowance tool** (the first piece icon with the green plus, around 42, 279). Select A first. The modeless **Seam allowance tool** dialog appears and can cover the arc. Activate its title bar, then drag it right, for example from around 550, 148 to 1045, 148. The two windows stay interactive. Select the remaining nodes on the canvas, then bring the dialog back to the middle.
2. The clockwise sequence is **A → A1 → Arc_A2_9 → A3 → A4**. Click the two shoulder labels when necessary to pick the points where the arc overlaps them, then click the outside of the arc near its midpoint to select it (about 800, 352). The traversal on the right is A1 along the arc to A3. Leave **Reverse** clear. Each node appears once in the list. With synthetic pointer input, press and release as separate actions about 0.15 seconds apart. Rapid `xdotool click` added duplicate entries during rehearsal. If the list is wrong, cancel and pick the five nodes again.
3. Set **Name of detail** to `CoverTop` (one word). Keep **Seam allowance** and **Closed** checked, **Width** `1.00` cm, and node **Bias X/Y** at 0. Click **OK** at the bottom of the dialog. Switch to **Details** (**Ctrl+E**, trousers icon). Fit, then zoom out once if the edges sit too close to the window border. Point first to the sewing line and then the cutting edge. The dotted guides belong to Draw and should disappear here.
4. Use **File → Save** (**Ctrl+S**) and save `SleeveBoard.val` beside `SleeveBoard.vit`. Put the path entry between frames.

## 07. Fit the wider board

1. Return to **Draw** (**Ctrl+W**, drafting icon). If needed, pan so the square end and the tip are both comfortably in frame. Show the 16 cm draft before opening the table. Keep the camera scale and pan fixed across the resize.
2. Open **Table of variables** (**Ctrl+T**) and select **Increments**. Double-click the visible base value `16` on the `Cover_W` row. Replace it with `18` and press **Enter**. Verify that `Cover_L` still reads `36`. Close the dialog with its title-bar X.
3. Hold the updated Draw view as the narrator describes the new 9 cm radius and unchanged tip. At the original rehearsal pan and zoom, A and the arc tip remained near x276 and x801, A1 moved left from x684 to x670, and A3 moved down from y469 to y498. A cut between the two views at the same scale makes that change clear. Click the arc if you want the updated radius in **Tool options**. Make room for that dock by widening it before the shot if the values are clipped.
4. Use **File → Save As…** (**Ctrl+Shift+S**) to save `SleeveBoardWide.val` beside the first pattern. Hide the picker. Return to **Details** to see both outlines update before going to Layout.

## 08–09. Make the sheet and save it

1. Choose **File → Export pattern (layout)** (**Ctrl+L**, four-arrow icon on the main toolbar). Maximize the separate **Create a layout** window before showing it. Click its **Layout** button, the four-arrow icon near 160, 40.
2. In **Creation a layout**, choose **A3 (96ppi)** from **Templates** and the right-hand orientation icon for landscape. Check **Width** 42.00 and **Height** 29.70 with **Centimeters** selected. Set **Layout width** to `1.00` cm, leave **Shift length** `5.00` cm and **Descending area**, and clear **Rotate workpiece**. Keep the A3 choice and dimensions in frame before pressing **OK**. These settings generated one page with the nose pointing left in the tested build.
3. In the preview, move the pointer from the sheet edge to the inner and outer outlines in turn. The layout preview has both contours without the drafting labels. Click **Save** at 28, 40. In **Save Layout**, choose an existing private output folder and **PDF files (*.pdf)**. Accept the suggested `SleeveBoardWide_` prefix and click **OK**. Edit out the private path field and picker, then return to the clear layout as the voice explains actual-size printing. A physical print is outside this rehearsal.
4. Save the remaining layout formats after the recorded take using [exports.md](exports.md).
