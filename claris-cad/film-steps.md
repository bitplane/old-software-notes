# Screen actions

Read [script.txt](script.txt) alongside these cues. Clock times are approximate. Look for the matching noun or action in the narration to land each click. Leave the cursor still at each result long enough to read it. Set up the guest and let the startup splash clear before you start recording.

## Coordinate reference

The tested display is a 1024 × 768 Xvfb root with the 1000 × 740 Basilisk window at **+12+14**. Pixel positions below are absolute against that root. If the window moved, add the difference in its top-left position to every listed pixel. Macintosh coordinates inside the guest are obtained by subtracting `(12,14)`.

All geometry and palette points through cue G use **100%** zoom, ruler 1, origin at screen `(81,69)`, Autogrid enabled, and the default drag interaction. Once ruler 1 is set to 1:3, an inch of work is 24 pixels. X grows to the right and drawing Y grows up. The title of a fresh sheet is **“Untitled-1”–Layer#1**. If you are already in a document, use **File → New** and confirm that it opens at the upper-left sheet corner.

| Geometry | Drawing coordinates in inches, X/Y | Screen corners or points at 100% |
| --- | --- | --- |
| Outside rectangle, 16 × 12 | (3, −4) to (19, −16) | (153,165) to (537,453) |
| Opening, 13 × 9 | (4½, −5½) to (17½, −14½) | (189,201) to (501,417) |
| Upper left miter | (3, −4) to (4½, −5½) | (153,165) to (189,201) |
| Upper right miter | (19, −4) to (17½, −5½) | (537,165) to (501,201) |
| Lower right miter | (19, −16) to (17½, −14½) | (537,453) to (501,417) |
| Lower left miter | (3, −16) to (4½, −14½) | (153,453) to (189,417) |
| Rail dimension span | (3, −5¾) to (4½, −5¾) | (153,207) to (189,207) |

Mac menus open with a held mouse button. Move to the menu heading, press, move to the item and release. The same press-and-slide works for dialog pop-ups. Double-click a drawing tool to keep it active. For scripted practice, pause at least 120 ms after moving the pointer and between press, movement and release. In the footage let the viewer see the actual travel of the pointer.

## A · Blank sheet and scale · 0:00–0:38

1. Begin on the blank sheet. The Finder, license splash and clock are outside the film frame. Introduce the cupboard and the two measured sizes over the blank drawing page.
2. Open **Layout → Rulers…** from `(151,22)` to `(160,233)`. Show ruler **1** and the two stacked inch rulers. The upper ratio field is paper and stays **1**. Double-click the lower ratio field `(628,304)`, type `3` and click **OK** `(620,406)`. Keep the eight divisions per inch and fractional readout. The top ruler should now show 0, 4, 8 and so on at 96-pixel intervals.
3. Check that Layout offers **Turn Autogrid Off**, which means snapping is on. The initial grid dots serve as a visual reference. Keep the pointer inside the white page.

## B · Frame and opening · 0:38–1:22

1. Double-click **Rectangle** `(28,113)` for corner-to-corner. Drag `(153,165) → (537,453)` to make the outer rectangle. Let the viewer read the Location fields while the pointer is down.
2. Drag `(189,201) → (501,417)` for the inner rectangle. The offset is 36 pixels from each side.
3. Choose **Selection** `(28,61)`, click the top outside edge `(343,165)` and open **Layout → Show Info** `(151,22) → (172,73)`. Hold on **Width 16"** and **Height 12"**. The floater also gives Left 3", Top −4", Right 19", Bottom −16". Close it using its small box `(90,92)`. Click empty paper `(608,511)`.

## C · Four miters · 1:22–1:59

1. Double-click **Line** `(28,96)` for end-to-end. Move to `(154,167)`, one or two pixels from the upper-left outer endpoint. Press `E`, then press and hold the mouse button. Move to `(190,200)` near the upper-left inner endpoint, press `E` again and release. Pause on the first miter so the corner connection is visible.
2. Make the other three miters with the same tool. The exact-coordinate drags in the table above work with Autogrid. Work clockwise from upper right. Use `E` at near-endpoint positions for a manual take if helpful. Finish on Selection `(28,61)`.

## D · Define and apply the mesh · 1:59–2:53

1. With the selection clear, open **Pen → Hatches…** `(263,22) → (289,265)`. The **Iron** pattern is selected on a fresh copy. Its default spacing field is highlighted. Enter `0.25` and click **Add…** `(620,378)`. Spacing is in paper inches and serves as a readable mesh symbol.
2. In **Define Hatch…**, the **Line angle** field is selected. Replace 45 with `0`. Click the double-right-arrow button `(448,339)` once. This advances to a second line set with its angle selected. Type `90`. Leave **Repeat interval** at 1, **Offset percent** at 0.5 and **Dashed** unchecked for both sets.
3. In **Name**, drag left across the entire default text **Copy of Iron**, from `(572,370)` to `(487,370)`, and type `Screen Mesh`. Click **OK** `(620,404)`. On return to **Hatches…**, **Screen Mesh** should be selected and show a square grid. Double-click the overall **Angle** field `(446,365)`, type `45` and click **OK** `(620,409)`.
4. With Selection, click the **inner rectangle** on its top edge at `(346,201)`. Open **Pen → Hatch** `(263,22) → (279,249)`. Click empty paper at `(600,539)` to clear the handles. Hold on the completed pattern inside the opening.

## E · Overall dimensions · 2:53–3:46

1. Double-click **Linear Dimension** `(28,214)`. The preset is the two-point edge-to-label method. Drag from the middle of the bottom edge `(347,453) → (347,497)` for the 16-inch width. Drag from the middle of the right edge `(537,309) → (586,309)` for the 12-inch depth.
2. Choose Selection, then **Layout → Show Dimensions** `(151,22) → (170,90)`. Click the bottom dimension line at `(445,497)`, then Shift-click the right dimension line at `(586,360)`. Both should have handles. In the floater, check **Show units** `(354,192)`, then press the **Units** pop-up at `(427,266)` and release on **fraction** `(446,284)`.
3. With both still selected choose **Size → 18** `(342,22) → (346,114)`. Close the floater `(353,134)` and click empty paper `(620,523)`. Choose **Layout → Hide Gridlines** `(151,22) → (181,57)`. Keep Autogrid active. Show `16"` and `12"` at readable scale.

## F · Rail width · 3:46–4:29

1. Double-click Linear Dimension `(28,215)` again. Press `M` once to switch to the three-point span-and-place method. Drag horizontally from the left outer edge `(153,207)` to the left inner edge `(189,207)`, then click `(176,135)` to place the dimension above the frame. It should show `1 1/2"` using the fractional and 18-point settings from cue E.
2. Choose Selection and click the new label at `(170,135)`. Open **Layout → Show Dimensions**. In that floater click **Arrows inside** `(355,162)` to clear it. Close with `(354,135)`, click empty paper `(620,563)`, and select the label again at `(177,135)`.
3. Drag the number to the right `(175,135) → (240,135)`. Both arrows should now be fully visible pointing inward from outside the witness lines. Click empty paper.

## G · Label and strengthen the outline · 4:29–5:04

1. Choose **Text** `(28,78)`, **Size → 24** `(342,22) → (349,130)`, and **Style → Bold** `(383,22) → (391,57)`. Click `(153,106)` and type `SEED-DRYING SCREEN`. Commit with keypad Enter. Ordinary Return creates a new line in the text tool. Choose Selection and click empty paper `(620,552)` to clear the caption selection before changing text defaults.
2. Choose Text again, **Size → 14** `(342,22) → (349,96)`, and **Style → Plain Text** `(382,22) → (405,41)`. Click `(153,539)`, type `13 x 9 in. clear opening`, press Return, and type `1/8 in. clearance at each cabinet edge`. Commit with keypad Enter.
3. Return to Selection and click empty paper `(630,580)`. Click the top outside edge `(344,165)` and apply **Pen → 0.032 inch** `(263,22) → (288,105)`. Use that heavier pen on the outer rectangle only. Deselect on empty paper `(620,570)`.

## H · Save and finished view · 5:04–5:25

1. For the last shot, choose **Layout → Fit To Window** `(151,22) → (178,314)`. This fits the entire page and drops to about 85% on the rehearsal setup. Double-click the zoom percentage `(40,725)`, enter `125`, and press Return. The zoom centers vertically on the viewport. Drag the vertical scrollbar thumb at `(1000,401)` to `(1000,87)` to return to the top. The title, three sizes and both note lines should be visible.
2. Open **File → Save** `(65,22) → (73,121)`. Leave **Claris CAD** as the format. Wait for the dialog to finish opening and for the default name to be highlighted. Type `Seed-Drying Screen`, check the whole name, then click **Save** `(613,347)`. Let the native filename appear in the drawing window title before cutting to the final hold.
3. Hold on the finished drawing for the last line. The saved native file retains the 125% view after reopening. Use [rehearsal.md](rehearsal.md) for the off-camera reopen and exports.

## Framing and pace

- Capture from the hidden display at 30 frames per second. The working crop on the tested root is **1000×708+12+33** for drawing and palette actions. This removes the Mac menu bar. Use **1000×727+12+14** for actual menu actions, with the top-right clock and Finder icons masked and the lower Control Strip hidden behind the crop or masked. Keep side margins when fitting the 4:3 source to 1920×1080.
- For the readable size checks, use an edited crop rather than changing the drawing zoom before cue H. Suggested root crops at 100% are `550×465+78+75` for the frame and Info floater, `495×405+130+113` for the three dimensions and `390×300+149+157` for the hatch. Keep the mouse and the relevant part of the drawing in frame. Return to the palette view when changing tools.
- For the final drawing, crop roughly `620×625+125+75` at 125% and move the pointer clear of the drawing. Let the 16", 12" and 1½" labels stay readable together for several seconds. Use the recording to show the real drawing actions. Cut after a complete operation when shortening a pause, and let each rectangle, miter and hatch appear with its spoken cue.
