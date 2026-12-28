# Screen rehearsal

The times match [script.txt](script.txt). Coordinates are X,Y on the maximized 1280 × 720 hidden display. Use named controls if your window is placed differently. On this build **File** is at `(16,31)` and **View** at `(53,31)`. The three tabs are **shaded view** at `(45,55)`, **wireframe view** at `(152,55)` and **development** at `(261,55)`. For numeric entry, click the field, press **Ctrl+A**, type the value and move on. Mouse clicks are left clicks. Let the pointer settle at each named setting and pause long enough to read the value.

## 01 · 0:00–0:25 · The sail on the skiff

Start with `rehearsal/pond-600.saildef` open in **shaded view**. Click **Reset view** `(1206,119)`. Drag the bottom slider handle from `(582,669)` to `(685,669)` and the left handle from `(28,370)` to `(28,349)`. The readout is about 35° azimuth and 13° elevation. This angle shows the six alternating panels and Sailcut's small deck reference. Hold on the shape through the program and year. See [the closing view](rehearsal/pond-600-shaded.png).

## 02 · 0:25–0:54 · New definition and rig dimensions

Click **File → New** `(16,31)`, `(33,56)`, then **shaded view** and **Reset view**. Briefly show the stock sail. Click **View → Dimensions** `(53,31)`, `(77,56)`. The **Sail definition** dialog is centred. **Main sail** `(295,106)` is already selected. Set the rig and the ID. A 768 × 432 crop from `(256,50)` includes the rig and outline entries. Start wide so the menu and dialog have context.

| Entry | Value | Field centre |
|---|---:|---|
| Boat length LOA | 4600 | `(707,107)` |
| Distance tack to stem | 1280 | `(707,137)` |
| Tack height | 380 | `(935,137)` |
| Fore triangle base J | 1120 | `(707,166)` |
| Fore triangle hoist I | 3400 | `(935,166)` |
| Mast / Luff rake | 35 | `(935,107)` |
| Sail ID | `Pond skiff main` | `(485,230)` |

## 03 · 0:54–1:34 · Give it its outline

Enter the straight lengths down the left, then the rounds and gaff angle. A good place to pause is after the four lengths and again with the pointer on **Leech round**. Keep the 45 and 55 percent round positions from New. The new sail also keeps its internal 50 percent positions for the foot and gaff.

| Entry | Chord length and field | Round and field |
|---|---|---|
| Luff | `2850` at `(411,297)` | `14` at `(645,297)` |
| Foot | `1650` at `(411,326)` | `35` at `(645,326)` |
| Leech | `3180` at `(411,355)` | `42` at `(645,355)` |
| Gaff | `580` at `(411,384)` | `8` at `(645,384)` |

Set **Gaff angle from luff** at `(918,384)` to `58` degrees. The length fields in this dialog take millimetres.

## 04 · 1:34–2:14 · Cross cut, allowances and Compute

Keep **Cross cut** selected at `(295,493)`. In **Cloth**, enter **Cloth width** `1000` `(925,499)`, **Seam width** `12` `(925,533)`, **Leech hem** `20` `(925,568)` and **Other hems** `10` `(925,602)`. Enter **Twist angle** `10` `(738,581)`. Leave Top/Mid/Foot depth at the New values 6/8/2 and Sheeting angle at 0. A 768 × 432 crop from `(256,238)` shows this part of the dialog including the area and OK button.

Click **Compute** `(806,426)`. The corner box shows tack `(1280,380)`, clew `(2921,551)`, head `(1315,3229)` and peak `(1810,3531)` in millimetres. Hold briefly, close the box with its **OK** `(639,520)` and hold on the area `3.41 m2` near `(646,426)`. The diagonal reads `3123`. Click the definition's **OK** `(878,652)` and let the new sail replace the stock outline. See the [filled dialog](rehearsal/dimensions.png).

## 05 · 2:14–2:45 · Put shape in the sail

Click **View → Mould** `(53,31)`, `(68,79)`. In **Sail mould**, click the up arrow on the **Middle profile → Depth** spinner `(747,365)` three times, spaced out. It goes from `8` to `11`. Keep **Vertical repartition** at `40` and leave the other controls at the values displayed. The old dialog rounds some default profile values to its integers when accepted. The saved top, middle and foot depths are 5, 11 and 2 percent. The [Mould picture](rehearsal/mould.png) shows the final graph and readings. Click **OK** `(835,620)`. On **shaded view**, click **Reset view**, then make the two short slider drags from cue 01. Hold on the four assembled panels and the slanted deck reference.

## 06 · 2:45–3:18 · Flatten the meter-roll pieces

Click **development** `(261,55)`, then **Labeling** `(1221,218)` to turn the numbers on. Point from the foot piece `0` to the top piece `3`. At fit the pieces are at roughly x=470–709, y=145–621. Use a 896 × 504 crop from `(140,132)` for the count, and use the same crop in cue 07. Save through **File → Save As** `(16,31)`, `(43,189)` as `pond-1000.saildef` in your work `outputs/` folder. With the dialog off camera, click **File name** near `(590,519)`, press **Ctrl+A**, type the full output path and press **Return**. Wait for the drawing to return. See [the four numbered pieces](rehearsal/pond-1000-development.png).

## 07 · 3:18–3:53 · Change only the width

Use **View → Dimensions** again. Select **Cloth width** `(925,499)` and replace `1000` with `600`. Hold before clicking **OK** `(878,652)`. Keep the app on **development**. The labels normally stay on across this edit, and **Labeling** toggles them if needed. There are six pieces, `0` at the foot through `5` at the peak. Return to the same framing as cue 06 so the changed seams are easy to compare. The finished, saved definitions differ only in the cloth width. See [the six numbered pieces](rehearsal/pond-600-development.png).

## 08 · 3:53–4:23 · The two lines along the edge

While still at fit in **development**, click near `(650,447)` to centre the join of pieces `1` and `2`, then click **Zoom in** `(1221,152)` three times. Pause after each zoom. At the last stop, point at the nearly horizontal blue line around `(850,429)`, then the neighbouring red line around `(850,417)`. Move to the two vertical outlines at the right to show the outside edge. See the [edge close-up](rehearsal/edge-detail.png). Click **Reset view** `(1221,119)` to return to the full layout before saving.

## 09 · 4:23–4:48 · Save and export

Use **File → Save As** and save `pond-600.saildef`. **Save As** preserves the meter-roll file. Click **File**, hover over **Export development** `(91,235)`, then choose **to DXF** `(205,261)`. Hold the menu open long enough to show the destination. Save `pond-600-flat.dxf` via the **File name** field and **Return**. Use the cropping or cut described in [setup.md](setup.md) for both dialogs. A CAD program can plot these outlines in millimetres at 1:1. The drawing on screen stays in the development view.

## 10 · 4:48–5:10 · Open it and bring the panels together

Choose **File → Open** `(16,31)`, `(36,79)`. In the dialog, load your own `pond-600.saildef` by its absolute path. Let the six-piece layout appear, then click **shaded view** and **Reset view**. Use the two slider drags from cue 01. The sail should match the opening shot. Hold the assembled view at least four seconds beyond the last word. Save the captures before using **File → Quit** `(16,31)`, `(33,267)`.
