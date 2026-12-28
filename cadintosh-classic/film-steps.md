# Screen steps

The coordinates after a CADintosh prompt are drawing millimeters, X right and Y up. Type each pair with its comma, then press Return. Enter each standalone number or string followed by Return as well. Pixel positions, where given, are relative to the guest's 800 × 600 canvas, with the top left at `(0,0)`. Use the named menu or visible icon if a palette has moved.

## 00:00–00:32 · New and set up the sheet

Open CADintosh and finish the **Try it** wait before recording. Start on **File → New** (Command–N) and accept **Drawing Data** with the name fields empty. A stock start opens several palettes. Close Layer Filter, Color, Pattern, Sets, View, Symbol, Information and Coordinates using their title-bar close boxes. Leave the Toolbox open at the upper right. Collapse the Mac Control Strip if it covers the left end of the bottom bar, using its tab (initially about `172,588`). This cleanup can also be done on a throwaway drawing before the take. Keep the first recorded New dialog over the CADintosh window or begin after accepting it, so Finder and its notes stay outside the take.

Choose **Options → Drawing**. **Unit of the complete drawing** is already **mm** in the stock start. Set the separate **Unit of dialog edit fields** from **inch** to **mm**. Leave the bottom scale at **1:1**, pen 1 and solid line. The reference stays at the origin.

## 00:32–01:08 · Rounded board outline

1. Control-click in the upper half of the sheet. Use **Special → Rounded Rectangle**. The stock menu is easy to open at `(515,220)`. Hover over **Special** at `(630,425)`, move left into the submenu at the same height, then click **Rounded Rectangle** at about `(420,474)`.
2. Enter `0,0`, `300,90`, and radius `8`. The outline can run past the right edge at the initial zoom.
3. Click **Zoom all**, the **Z** at the top right, about `(789,62)`. The 300 mm board fits across the sheet. Draw from here without panning until the symbol and main holes are placed. A fit in this build leaves the board fairly low on the sheet.

## 01:08–01:53 · Five-hole pattern

Click the circle icon at the top right of the Toolbox, about `(762,90)`. On a stock palette this is **Circle → Center and Radius**. The prompt is **Select or enter center point**. Give these five center/radius pairs. The tool repeats after each radius.

| Center | Radius |
| --- | ---: |
| `24,25` | `3` |
| `36,25` | `3` |
| `48,25` | `3` |
| `60,25` | `3` |
| `72,25` | `3` |

Hover by the first center as the narrator gives its position. Let the five holes appear one by one. At the stock fit the row runs from about `(100,480)` to `(213,480)`. The bottom prompt and first few circles benefit from their own crop.

## 01:53–02:31 · Turn the five circles into one symbol

1. Choose **Symbol → Symbol from Window**. At **Select window corner or enter window size**, type `arc` and press Return. This selects circles as arcs and highlights all five. The rounded rectangle is a Special Element, so it stays out of the selection. Make the symbol at this stage, before placing the four end holes.
2. At **Select additional elements, type return to end**, press Return again on the empty input.
3. At **Select reference point or enter coordinates**, type `24,25`. At **Enter symbol name**, type `pitch5`. The five visible holes now belong to the first placement of the symbol. Its grab point is the first center.

Keep the Symbol menu and red selection visible as they are discussed. The red selection can take a moment to finish drawing. Use the typed selection command above for the take.

## 02:31–03:20 · Repeat and finish both rows

Choose **Symbol → Insert** (Command–E), type `pitch5` and enter the seven insertion points in order. Each point places one set of five. The stock trial keeps the insertion point prompt active and uses angle 0 and scale 1. If a saved preference asks for angle or scale, enter `0` and `1`.

| Positions on the lower row | Positions on the upper row |
| --- | --- |
| `84,25` | `24,65` |
| `144,25` | `84,65` |
| `204,25` | `144,65` |
| | `204,65` |

Press Escape. Return to **Circle → Center and Radius**. Place circles at `264,25`, `276,25`, `264,65`, `276,65`, each followed by radius `3`. The right edge is 24 mm beyond the last center. There are 40 holes from eight symbol placements and four standalone holes. If verifying the count, **Symbol → List** reads `pitch5 (8)`. Close its dialog after a short look.

## 03:20–04:04 · Label the tracks

Open **Options → Text/Note/Item Number**. Set **Height** to `5` mm, click the **middle-center Catch Point** in the nine-point diagram, and keep the stock **Charcoal** font. Click **OK**. Select the **TEXT** icon in the Toolbox, about `(764,120)`, for **Text → Horizontal Text**. Give a position and then its text. With the middle-center catch point the labels are centered on X and at Y 45.

| Position | Text |
| --- | ---: |
| `24,45` | `0` |
| `84,45` | `5` |
| `144,45` | `10` |
| `204,45` | `15` |
| `264,45` | `20` |
| `276,45` | `21` |

Between points, sweep the cursor along the row at a pace that matches the narration. For the finished track, give the viewer at least two seconds with the starting and finishing labels in view.

## 04:04–05:33 · Dimension and title the drawing

1. Set **Options → Dimension → Individual → Text Height** to `4.5` mm and **Decimal Places** to `0`. Leave the stock arrows. Hold Shift and drag upward in white space above the board to make room below. A drag from about `(420,278)` toward `(420,143)` was sufficient in rehearsal. Use **Redraw** (the **N** directly below **Z**, about `789,76`) if a pan leaves parts undrawn.
2. Select **Dimension → Horizontal** with the left icon in the third row of the Toolbox, about `(731,150)`. Each dimension needs two measured points and a placement point. The bottom status reports the last measured value.
3. Hold that dimension icon for the flyout and move left to the **second icon in the top row** (vertical, about `633,151`), then release. Enter the vertical triples. Click **Z** to bring the left-side dimensions into view. The outside spans refer to the virtual square corners of the rounded blank.

| Tool | Value | Point 1 | Point 2 | Placement |
| --- | ---: | --- | --- | --- |
| Horizontal | 300 | `0,0` | `300,0` | `150,-28` |
| Horizontal | 24 | `0,25` | `24,25` | `12,-12` |
| Horizontal | 12 | `24,25` | `36,25` | `30,-12` |
| Vertical | 90 | `0,0` | `0,90` | `-28,45` |
| Vertical | 25 | `0,0` | `24,25` | `-12,12` |
| Vertical | 40 | `24,25` | `24,65` | `-12,45` |

4. Reopen **Options → Text/Note/Item Number**, change **Height** to `8` mm, keep the middle-center catch point and click **OK**. Use **Horizontal Text** at `150,115` for `Horseshoe scorekeeper`.
5. Set text **Height** to `5.5` mm and put `44 holes dia 6    /    4 corners r8    /    mm` at `150,101`. Escape after entering the note. Click **Z** and Shift-drag the drawing upward slightly if needed to center it.

The six sizes are small in a whole-window shot. Hold the full width for **300**, then punch in on the lower left for **24** and **12**, and on the left and first hole for **90**, **25** and **40**. Use the mouse to trace from the matching witness line to its number. In the final-frame reference the left callouts are within canvas X `40–260`, Y `205–445`. Crop around the actual witness lines and keep the prompt in the full-window segments. CADintosh may partially redraw during a move. Use **N** and wait for the holes to reappear before cutting to the next shot.

## 05:33–05:57 · Save and final look

Use **File → Save** (Command–S), **Format: Normal**, name `scorekeeper.cad`. Set the location to **Saved HD → scorekeeper** in the guest. The title bar should show the new name. Toggle the Toolbox off with Command–K after saving to expose the whole right corner. Redraw if needed and rest the mouse in white space. Hold the full drawing as the narrator returns to the two players and the end hole. Perform the exchange saves and reopen checks after the take, using [setup.md](setup.md).
