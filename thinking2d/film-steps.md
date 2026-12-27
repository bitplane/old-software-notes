# Thinking2D screen steps

Follow the cue numbers in [script.txt](script.txt). Set up the hidden 1120 × 840 session and maximize the program and its drawing as in [setup.md](setup.md). The drill below starts at the blank `Thought1` sheet.

## Framing and pace

| Cue | Approx. start | Screen action |
| --- | --- | --- |
| 01 | 0:00 | Open on the finished panel in the application. Use the clean reopened shot from cue 12. Let the eye find the teal center and the six open rings. Cut to the blank editor. |
| 02 | 0:19 | Show the units menu, Medium Grid button, and two nearby snaps. Keep the status numbers legible. |
| 03 | 0:47 | Show the thickness slider and the Rectangle button. Hold the drag at the far corner for the status readout, then release. |
| 04 | 1:15 | Show one full center-to-rim drag clearly, then the other five. Let the marks appear in three left/right pairs. |
| 05 | 1:40 | Choose gray and Dash. Follow the four connected sides with the mouse. |
| 06 | 2:01 | Show the radial guide starting at the middle, then show the radius drag. Hold both guides briefly. |
| 07 | 2:22 | Choose teal and Filled Circles. Show the center dot and the first few ring marks at working speed. Keep the cursor visible as the ring closes. |
| 08 | 2:52 | Keep the first sloping row in view during the four-step explanation. Carry on around the remaining sides. |
| 09 | 3:25 | Hide and restore the grid, then draw the four witness lines. Go to Measure and release the width drag when the voice reaches the dimension. |
| 10 | 3:50 | Show the proposed width and the typed replacement. Then do the height. Hold both finished sizes separately before returning to the full panel. |
| 11 | 4:20 | Save, close, and reopen. Cut across the picker. With the document maximized, show the white sheet and bring back the outline and the nail marks using Go Forward. |
| 12 | 4:47 | At Last Step, press Play Animation. Give it about 13 seconds. Cut to the clean reopened view and hold through the last line. |

At 120–130 words per minute the voice occupies around 4½ minutes. Use the rest for mouse work and short holds, with a final running time around 5:15. If the pacing changes, move the cue cuts with the narration. Keep the picture active while the narrator describes each action.

For a full interface shot, scale the source to 1440 × 1080 and center it on the 1920 × 1080 frame. Leave room for the two toolbars and bottom status strip. For the clean drawing hold, the complete drawing fits inside screen x260–900, y130–780. Near the width readout, frame x250–815, y555–807 and keep both arrowheads. For the height, first show both arrowheads in the full view. Then use x670–925, y300–555 to include that label with the right edge, nearby nail and punch marks. The measure dialog fits inside x400–720, y320–520. Use these crops in editing. The program's own magnifiers change saved coordinates.

## Controls and coordinates

Screen coordinates below are from the top-left of the whole hidden display, including its window frame. Toolbar positions use the same origin. A drag means press the left button at the start, move while holding it, and release at the end. The logical coordinates define the drawing in High Metric. They use the status-bar convention with Y increasing down the sheet. With both windows maximized and the pan at its initial position, the conversion for any logical point is

```text
screen x = 2  + round(logical x × 96 / 2540)
screen y = 90 + round(logical y × 96 / 2540)
```

Use the screen locations to get onto the intended grid dots. Verify the status readout for critical picks. If the point `(390,250)` fails to read `x 10250, y 4250`, check the client maximize state, High Metric, grid setting and pan before drawing. A new sheet starts at the original pan. The mouse can be parked near `(920,778)` for holds.

| Menu or toolbar | Place on the maximized screen |
| --- | --- |
| File, View, Tools, Lines | x31, 97, 134, 172 at y32 |
| Fill Styles, PenStyles, Options | x222, 284, 343 at y32 |
| Medium Grid, Synchronize Mouse with Grid, Grid Mode | x203, 273, 295 at y52 |
| Play Animation | green triangle (443,52) |
| Straight Lines, Rectangle | x18, 70 at y76 |
| Circle, Filled Circles | hollow and filled circles at x226, 249 at y76 |
| First Step, Go Back, Go Forward, Last Step | x457, 479, 503, 525 at y76 |
| Undo, Refresh, Color, End Lines, Measure | x549, 577, 653, 727, 751 at y76 |

**Color** opens the palette. Use the following basic swatches and click **OK** at (487,562).

| Color | RGB | Swatch pick |
| --- | --- | --- |
| Black | 0, 0, 0 | (462,427) |
| Light gray | 192, 192, 192 | (592,427) |
| Teal | 0, 128, 128 | (540,358) |

### 02. Grid, units and center marks

1. Choose **Options → Units → High Metric**. The running build starts in High Metric. Show its check mark (submenu about 510,52).
2. Click **Medium Grid**, the second grid icon. **Grid Mode** (boxed G) should be on with the grid visible. **View → Free Motion Grid** should be clear so points snap. If it is checked, clear it through the menu. Move across two adjacent dots and verify a logical difference of 250.
3. Clear **View → Centre** (menu pick near 119,120) to keep the nail rings open. Leave **Radial Tool** and **Options → Concentric Mode** off. The dedicated Circle button uses radial input by itself.

### 03. Blank outline

1. Use black and **PenStyles → Solid Pen** (around 277,52). Choose **Options → Modify Options** (around 379,120). On the **Line Thinkness** slider, click its handle near (485,311), press Home then Right twice, and click **OK** (637,582). This gives a three-pixel stroke in the rehearsal.
2. Select **Tools → Rectangle** or the Rectangle toolbar button. Drag from logical `(7250,1500)` at screen `(276,147)` to `(20750,16500)` at screen `(786,714)`. At release the rectangular blank is 135 × 150 mm on the sheet, representing 270 × 300 mm on the tin.

### 04. Six nail centers

1. Open **Options → Modify Options** again, click the first slider handle near (499,311), press Home to return to the thinnest pen, and click **OK**.
2. Select **Tools → Radial Circle** or **Circle** on the lower toolbar. At each center below, drag one grid interval right to set the symbol radius. These open rings locate the centers. The symbol radius is a drawing convention.

| Row | Left center and drag end, screen | Right center and drag end, screen | Logical center Y |
| --- | --- | --- | --- |
| Top | (314,184) → (323,184) | (748,184) → (758,184) | 2500 |
| Middle | (314,430) → (323,430) | (748,430) → (758,430) | 9000 |
| Bottom | (314,676) → (323,676) | (748,676) → (758,676) | 15500 |

The left and right centers are at logical X 8250 and 19750. The blank edges are 1000 logical units from each column, corresponding to 20 mm on the tin. The top and bottom rows are also 20 mm in from their nearest edges.

### 05–06. Gray layout guides

1. Choose light gray and **PenStyles → Dash** (around 268,69). Select **Lines → End Connected Line** (menu pick around 222,120) or **End Lines**. Click and release the top point `(14000,4000)`, then right `(19000,9000)`, bottom `(14000,14000)`, left `(9000,9000)`, then top again. Screen picks are `(531,241)`, `(720,430)`, `(531,619)`, `(342,430)`, `(531,241)`. The first click is recorded as a zero-length step.
2. Select **Circle** again. Drag from the center `(14000,9000)` at `(531,430)` to `(16500,9000)` at `(626,430)`. This makes the single gray circle, 50 mm in radius on the tin. Both guides stay on the drawing and will read pale against the teal marks when the grid is hidden.

### 07. The center and ring

Choose teal. Set **Fill Styles → Solid Fill** (near 247,52) and **PenStyles → Solid Pen**. Select **Tools → Radial Circle Fill** or **Filled Circles** (249,76). Each dot uses the same one-grid-interval drag to the right. For logical center `(x,y)`, release at `(x+250,y)`. Use the following centers in order.

| Pick | Logical center | Screen drag |
| --- | --- | --- |
| Middle | (14000,9000) | (531,430) → (541,430) |
| Ring 1 | (14000,6500) | (531,336) → (541,336) |
| Ring 2 | (15500,7000) | (588,355) → (597,355) |
| Ring 3 | (16000,7500) | (607,373) → (616,373) |
| Ring 4 | (16500,9000) | (626,430) → (635,430) |
| Ring 5 | (16000,10500) | (607,487) → (616,487) |
| Ring 6 | (15500,11000) | (588,506) → (597,506) |
| Ring 7 | (14000,11500) | (531,525) → (541,525) |
| Ring 8 | (12500,11000) | (474,506) → (484,506) |
| Ring 9 | (12000,10500) | (456,487) → (465,487) |
| Ring 10 | (11500,9000) | (437,430) → (446,430) |
| Ring 11 | (12000,7500) | (456,373) → (465,373) |
| Ring 12 | (12500,7000) | (474,355) → (484,355) |

### 08. The outer diamond

Keep the same tool and color. Make the same one-interval drag at each of the following centers. Each row starts at the named corner and ends one mark before the next corner. Twenty filled circles complete the diamond.

| Side | Five logical centers in order | Screen centers in order |
| --- | --- | --- |
| Top toward right | (14000,4000), (15000,5000), (16000,6000), (17000,7000), (18000,8000) | (531,241), (569,279), (607,317), (645,355), (682,392) |
| Right toward bottom | (19000,9000), (18000,10000), (17000,11000), (16000,12000), (15000,13000) | (720,430), (682,468), (645,506), (607,544), (569,581) |
| Bottom toward left | (14000,14000), (13000,13000), (12000,12000), (11000,11000), (10000,10000) | (531,619), (493,581), (456,544), (418,506), (380,468) |
| Left toward top | (9000,9000), (10000,8000), (11000,7000), (12000,6000), (13000,5000) | (342,430), (380,392), (418,355), (456,317), (493,279) |

### 09–10. Witness lines and blank sizes

1. Click **Grid Mode** once for a short clean pattern hold, then click it again to restore snapping. The measurement picks need the grid on. Select light gray, **Solid Pen**, and **Tools → Line** or **Straight Lines**. Drag the four witness lines listed below.

| Witness line | Logical start → end | Screen start → end |
| --- | --- | --- |
| Width left | (7250,16750) → (7250,18000) | (276,723) → (276,770) |
| Width right | (20750,16750) → (20750,18000) | (786,723) → (786,770) |
| Height top | (21000,1500) → (22750,1500) | (796,147) → (862,147) |
| Height bottom | (21000,16500) → (22750,16500) | (796,714) → (862,714) |

2. Set black. Choose **Lines → Measured Line** (menu pick about 221,137) or **Measure** (751,76). Drag the width from `(7250,17750)` to `(20750,17750)`, screen `(276,761)` to `(786,761)`.
3. Release to get **Add Measured Distance ...**. The initial entry is `13500`. Click the text field (518,419), press Home, then Shift+End, and type `270 mm`. Leave **Don't Ask me again** clear. Click **OK** (655,437). The label renders as `270 MM`.
4. Keep Measure selected. Drag the height from `(22500,1500)` to `(22500,16500)`, screen `(852,147)` to `(852,714)`. Replace `15000` with `300 mm` the same way. The label renders as `300 MM`. Both labels state the full-size blank and are entered manually. If a drag or label goes wrong, undo the resulting operation with Ctrl+Z and redraw it. Canceling the input dialog during the trial left a dimension with the default label.
5. Hide the grid for the clean view.

### 11–12. Save, inspect the history and finish

1. Press **Ctrl+S** and save the new drawing as `C:\DRAW\piesafe.2d`. Choose **File → Close** (around 50,86). Press **Ctrl+O**, open the saved file, and keep the filename picker outside the cut.
2. If the drawing opens in a floating child, double-click its inner title bar near (425,135). On the blank first view, turn the grid off with **Grid Mode** if it returned. Click **Go Forward** once to get the outline, then six more times for the nail marks. **First Step** returns to blank. **Go Back** steps backward through the drawing, and **Last Step** jumps to the complete design.
3. Click **Last Step** and capture a clean reopened hold for the opening and close. Then click the top green **Play Animation** triangle. It plays through the current history position. With Last Step selected first, the rehearsal ran from the outline to both measurements in about 13 seconds. Wait for it to finish before issuing another command. The native replay can leave the last measure stroke dashed. For the final clean hold, cut to the reopened Last Step shot you captured before playing the animation.
4. Keep the six open rings, 33 teal dots, and the two blank size labels in the final composition. The [reopened rehearsal](rehearsal/picture.png) is the framing reference.
