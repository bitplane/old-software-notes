# Screen steps

The shot letters and times match [the narration](script.txt). Coordinates in parentheses are actual-world drawing positions in inches unless marked **px**. The [geometry table](description.md#drawing-specifications) lists every entity. The pixel positions refer to a maximized AutoSketch window at 1280 × 960 with the Office 97-compatible toolbar arrangement. Follow the named controls and the visible marks if the window position differs.

## Before the take

1. Start AutoSketch 5.01 and choose **Start Drawing Immediately** in **Start Up → Wizard**. Confirm with **OK**. Use the main window's maximize button. The MDI drawing window should fill the main window as in [the outline reference](screen/outline.png).
2. Leave the menus, Property Bar, Edit Bar, All-In-One toolbar, rulers and status bar showing. On **View → Options → Appearance**, clear **Page** and **Show Grid** for a clean white drawing field. This setting also hides the gray space outside the page. Do this before the take if it was already decided in rehearsal.
3. Start the recording after the splash and startup notices are gone. Use a clean output folder in the Windows session for **Save** and **Open**. Show the filename and format fields if the dialog contains local folders or file history.
4. For exact points, press **A** when a tool asks for a point. If **Enter 2D Coordinate** is already displayed, click its **Absolute** button if needed and use **Actual (World) XY**. Click **X** to focus the palette if its title bar is gray. Replace X, press **Tab**, replace Y, then press **Enter**. Use the suffix `in`. With an existing value, **Home**, **Shift+End** selects the entire field. After an accepted point the X value is selected again. Check **Last Coordinate** or the status prompt if a point seems to have been skipped.
5. One **Esc** dismisses the coordinate palette. Another returns to **Select Direct** when a drawing tool stays active. **Ctrl+E** is **View → Extent**. **Ctrl+R** redraws after a selection, lettering change or zoom. Move the pointer onto the toolbar before capturing a clean view.

## A–D  Outline

| Shot | Screen action |
| --- | --- |
| A · 0:00 | Open `harness-sign-face.skf` for the opening insert. Give the whole sign a few seconds, then cut in on the top half so both holes are visible. Use a new blank document for the next shot. |
| B · 0:19 | Show **Tools → Drawing Options → Scale → Any Scale**. Leave **Page (Output)** at `1in` and enter `5in` in **Actual (World)**. Leave **Apply Scale Change** checked and **Drawing Origin** at **Lower Left Corner**, with both offsets zero. Press **Tab** to accept the entry and click **OK**. The Units tab starts in **Inches** on the tested blank. |
| C · 0:46 | Leave the pen **Black**, **Solid**, **Thinnest (1)** on layer `1`. Choose **Draw → Line → Single**. Press **A** and enter (7,14), (31,14), (7,2), (31,2). The tool takes a fresh start after each pair. Show the first line from menu to result and shorten the second coordinate entry. Close the palette and leave the tool. |
| D · 1:19 | Choose **Draw → Arc → 3 Points**. Enter (31,2), (37,8), (31,14). The middle entry is the point the arc passes through. Enter (7,14), (1,8), (7,2) for the left end. Show the first arc's three picks and the curve that appears. Leave the tool and use **View → Extent** or **Ctrl+E**. The full outline now fills the canvas. |

## E–G  Paint, drill holes and lettering

| Shot | Screen action |
| --- | --- |
| E · 1:57 | On the Property Bar choose pen **Color → Dark Red** and **Width → Thin (3)**. Choose **Draw → Line → Single** and enter (7,13.5), (31,13.5), (7,2.5), (31,2.5). For **Draw → Arc → 3 Points** enter (31,2.5), (36.5,8), (31,13.5), then (7,13.5), (1.5,8), (7,2.5). Leave the tool. Show the color choice, an entry and each feature appearing. Shorten the repeated typing between the results. |
| F · 2:24 | Set **Black** and **Thinnest (1)**. Choose **Draw → Circle → Center, Side** and enter (10,12) as the center and (10.25,12) as the rim point. Leave the tool. Click the left circle's right-hand edge to select it (343,430 px in the extent view). Choose **Edit → Transform → Mirror**. On the Edit Bar check the first box, **Copy or Move**. The icon shows two overlapping squares. At **Enter axis startpoint**, use **A**, click **X** to focus it and enter (19,5), then (19,12). Both holes should be visible after **Esc** twice. The right hole center is (28,12). |
| G · 3:09 | Choose **Dark Red** on the Property Bar. Use **Draw → Text**, then **A** and (19,7.2). The **Text Input** box appears. Type `HARNESS` and press **Enter**. Close the point palette and leave the tool. Click the word to select it. In the text Edit Bar choose **Georgia**, set the **Height** field to `0.65in` and press **Enter**. Open the justification list beside the angle field and choose **Center Bottom**. Keep the angle at zero. Press **Esc** and **Ctrl+R** to see the red lettering. |
| G · about 3:42 | Choose **Draw → Text** again and enter (19,4.5). Type `R E P A I R` with single spaces between letters. The tested session inherited Georgia and Center Bottom. Leave the text tool, select the new word and set its **Height** to `0.28in`. Check the two words now share a centerline. Deselect and redraw. Set **Thin (3)** and use **Draw → Line → Single** for (8,5.2) to (13.25,5.2), then (24.75,5.2) to (30,5.2). Leave the tool. Hold a view of the face before adding dimensions. |

In the font list, pressing **G**, then **Down**, selected the first **Georgia** in the rehearsal Wine installation. Its menu appears just below the similarly named console font. Verify the name in the Edit Bar. The text height field shows paper inches, so the two model heights are 3.25 and 1.40 inches at the chosen scale.

## H  Dimensions

Set pen **Black**, **Thinnest (1)** with no selection. Use **Single** for the linear dimension method in the Edit Bar. The default single dimensions appear after two measurement picks. AutoSketch supplies their offset according to the point order. Moving the dimension line in **Edit Dimension** keeps both measurement points.

1. **Hole spacing.** Choose **Draw → Dimension → Horizontal**. Use **Centerpoint** snap. If the coordinate palette is open, click its bottom-row **C** button to close the palette and switch snap modes. Otherwise press **C** in the drawing. Click the right edge of the left hole at about (343,430 px), then the right edge of the other hole at about (913,430 px). Hover over each circle briefly so the center indicator is visible. The **18.00"** dimension appears above the top edge at y = 17. Leave the tool.
2. **Overall width.** Choose **Draw → Dimension → Horizontal** again. Use **A** and enter (37,8) followed by (1,8). The default line appears just inside the bottom of the panel. Leave the tool. Double-click a straight segment of the new **36.00"** dimension line, to one side of the text, at (420,714 px). Confirm **Edit Dimension** in the status bar and press **S** for Snap Off. Drag that line down to (420,820 px). Release the button, leave the editor and redraw. The number should be below the board.
3. **Overall height.** Choose **Draw → Dimension → Vertical**. Use **A** and enter (31,14) followed by (31,2). Leave the tool. **View → Zoom Out**, then click the center of the board at (620,556 px) and press **Esc**. In that smaller view, double-click the new **12.00"** dimension line above its text at (890,515 px). Press **S** and drag the line to (945,515 px). Leave the editor, then **Ctrl+E** and **Ctrl+R**. The dimension line is now clear of the right arc, at about x = 39.5.
4. **Diameter.** Choose **Draw → Dimension → Diameter**. Hold **Ctrl** and click just outside the upper-right rim of the right hole, near (830,445 px) in the new extent view. The left and right arrowheads point into the same hole. Leave the tool. Double-click the **ø 0.50"** label at about (945,402 px) and press **S**. Drag the small square elbow handle from (863,404 px) to (875,341 px) to move the label above the red border. Leave the editor and redraw. Compare [the finished view](screen/sign-reopened.png).

If a measurement pick stays active, watch the status bar. After two valid picks the horizontal or vertical tool is ready for the first point of the next dimension. For a dark line that refuses to drag, double-click the dimension to enter its editor, switch to **Snap Off**, then drag the line itself. Dragging the label alone moves its text.

## I  Save and reopen

Press **Ctrl+S** from the finished drawing and save as `harness-sign.skf` with **Files of type → AutoSketch (*.SKF)**. Use **Ctrl+F4** to close the document, then **Ctrl+O**. Select the saved SKF and click **Open**. **Ctrl+E** and **Ctrl+R** restore the wide view. Hold the result long enough to read it. A separate take after an application restart is also possible. [Both rehearsal drawings](drawings/README.md) were checked after a restart.

## Framing and pacing

- For the complete interface, fit the whole 1280 × 960 frame inside 1920 × 1080, with equal margins at the sides. The mouse, menus and bottom prompt remain visible. For the opening and closing beauty shots, a 1200 × 675 crop starting near (20,211 px) includes the shape and the final dimensions.
- In C and D start with menus and the whole window. Cut close enough to read both fields in the coordinate palette while the first exact values go in. Return to the canvas as the line or arc appears. After the first worked example, cut individual repetitions with the tool still visibly active. Leave the cursor moving at human speed in the kept shots.
- In F show the first rim pick and the Mirror checkbox, then show both holes together. In G frame the Edit Bar and the letter forms when their size and justification change. In H hold a wide enough view to see the two center picks and then cut in on **18.00"** and **ø 0.50"** as they are spoken. [The reference close-up](screen/bracket-detail.png) has both. Use separate crops on **36.00"** at the bottom and **12.00"** on the right as needed.
- Align each narration line with the matching screen action. Leave file browsing, startup notices and export passes out of the cut. Keep the full drawing visible for the last line. Deliver the film at 1920 × 1080 and 30 fps.

## After the take

Keep the filmed SKF as the master. Use **File → Save As → Files of type** from a fresh open of that native file for each exchange copy. The list in 5.01 contains **AutoCAD R12/LT2 DXF**, **AutoCAD R14/LT97 DWG**, **AutoCAD R14/LT97 DXF**, **AutoSketch**, **Autodesk Drawing Web Format**, **Drafix CAD**, **Drafix CAD PORt** and **Windows Metafile**. Give the two DXF releases distinct basenames. Use **File → New → Template → Organize Templates → Add** with the option to delete entities clear if making a sign template.

The sign's R14 DXF was rehearsed. Reopen it with **File → Open → Drawing Interchange (*.DXF)** and choose **Inches** if asked for the linear scale factor. The other exchange routes were checked on the earlier primitives under `programs/autosketch/new/testdata/`. For the film set, check the appearance of each copy, since fonts and dimensions can change on export. In this build the DWG export needs an external reader to reopen, R12 DXF can be checked in LibreDWG, and WMF in a metafile viewer. Check DWF source filename and the POR filename header before delivery. To get a path-free DWF, create an unnamed drawing from a template retaining the entities and export it before saving a named drawing. HP-GL requires a working Windows plotter driver and print-to-file output. See [the workshop's AutoSketch guide](../../guide.md) for the format limits.
