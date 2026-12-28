# Screen steps

Allow about 6 minutes 15 seconds. The times are edit targets. Record whole operations and align the first visible mark, new half, moving panel and dimension text with their narration. Hold each settled result for a beat. Shorten waits for task dialogs and file I/O first.

Use the numbered sections in [script.txt](script.txt). Each backticked command, coordinate or value followed by another entry takes its own Enter. **Enter** by itself accepts a default or ends a selection. Keep the mouse visible during clicks and selection. Before a clean hold, move it away from the drawing and into the command area.

Pixel points in parentheses are **Xvfb pixels at 1280×800**, with FelixCAD and its drawing window maximized. On a different layout use the named controls and the described edges. Click the bottom command area if the typing cursor has moved. Esc returns to the main `>` prompt when a command keeps asking for more input. Top toolbar controls used here are New (blank page, 47,65), Open (folder, 73,65), Save (floppy, 126,65), and Undo (blue bent arrow, 264,65).

The full drawing view is `ZOOMWIN` → `-230,-82` → `830,437`. This frames the work with room for the title and dimensions. Whenever the instructions say restore the full view, use those entries.

## 01 · 0:00–0:26 · Introduce the cover

Start on the main FelixCAD window with Startup Assistant dismissed. Open a blank file with **New**. In the New File dialog leave **Load Template** clear. Replace the default name with `C:\FCAD5LT\TROUGHCOVER.flx` using Home, Shift+End, then type and Enter. The resulting drawing should have layer **0**, a black canvas and a `>` prompt. Restore the full view.

## 02 · 0:26–0:50 · Start the left outline

Enter `POLYLINE` → `0,0` → `300,0` → `300,140`. Let the horizontal bottom and the first piece of the joint appear separately. After typing, move the pointer to the **Arc** option above the drawing.

## 03 · 0:50–1:20 · Turn the pipe notch

Click **Arc** (173,93), then **3Point** (433,93). Enter `260,180` at the second-point prompt, then `300,220` at **End point**. The arc starts at the last point of the polyline and runs into the left panel. The command returns to straight segments after this three-point arc.

Enter `300,360` → `0,360` → `_C`. Close makes the return edge to the start. Hold on the complete outline before introducing Mirror.

## 04 · 1:20–1:43 · Mirror the other half

Enter `MIRROR`. Pick the far-left vertical edge halfway up (350,415). It highlights magenta as one object. Press Enter. At the axis prompts enter `300,0` → `300,360`. This command keeps the source and finishes after the second point. Let the new half and the full pipe opening sit on screen.

## 05 · 1:43–2:17 · Draw the first handhold

Enter `ZOOMWIN` → `-45,80` → `364,280` and hold briefly on the enlarged opening. The new slot will be to its left.

1. Enter `POLYLINE` → `184,164`. Click **Arc**, then **3Point**. Enter `200,180` → `184,196` to round the right end.
2. Enter `116,196` for the straight upper edge. Click **Arc**, then **3Point** again. Enter `100,180` → `116,164` to round the left end.
3. Enter `_C` to draw the lower edge and close the slot.

## 06 · 2:17–2:43 · Define the reusable part

Enter `PARTDEF` (**Parts > Define Part**). In **Part Selection**, name it `HANDHOLD`, click **Replace by Instance**, then **OK**. At the base-point prompt enter `150,180`. Pick the top straight edge of the handhold (660,380) and press Enter. The original slot outline turns into the first part instance at the same place.

## 07 · 2:43–3:03 · Place the second handhold

Restore the full view. Enter `INSERTQ` (**Parts > Paste Internal Part 1:1**). Select **HANDHOLD** in the part list, click **OK**, then enter `450,180`. Let the right handhold appear as the narrator finishes the sentence.

## 08 · 3:03–3:30 · Pull the halves apart

Enter `MOVE`. Pick the left outer edge (350,412) and the bottom straight edge of the left handhold (511,440). Verify that both highlight. Press Enter, then give `0,0` as the base and `-70,0` as the second point. Enter `REDRAW` straightaway to repaint the shared edge left behind on the right panel.

Hold on the separated result while the narrator explains the open notches. Click **Undo** or enter `U` once, then enter `REDRAW`. Check both panels meet at the joint again. The remainder of the film uses the assembled drawing.

## 09 · 3:30–4:05 · Make the sizes readable

1. Enter `LAYER` (**Options > Layer Manager**). Type `ANNOTATION`, click **New**, then click the **ANNOTATION** row. Click **Color**, choose cyan (fourth swatch in the top row, 513,326), and click **OK** in Colors. Click **Current** and **OK** in Layer Manager. The properties bar now shows **ANNOTATION** and a cyan swatch.
2. Enter `DIMTYPE` (**Detail > Dimension Type**). In **Dimension Text**, set **Height** to `16` and **Distance to dimension line** to `3`. Leave the text style at **STANDARD**. Click **OK**. In **Lines and Arrows**, set **Extension Lines > Distance** to `4`, **Extension Lines > Extension** to `5`, and **Blocks > Size** to `8`. Click **OK** in that window and again in **Dimension Type**. Use Home and Shift+End when replacing numeric field contents.
3. Enter `DIMZIN` → `8` to suppress trailing zeroes. Keep the shot on the mouse and fields during the settings changes. Shorten any pauses between dialogs.

## 10 · 4:05–4:30 · Dimension the full cover

| Command | First point | Second point | Dimension line |
| --- | --- | --- | --- |
| `DIMHOR` | `0,0` | `600,0` | `300,-44` |
| `DIMVER` | `0,0` | `0,360` | `-61,180` |

After placing each line, press Enter alone to accept the measured text. Press Esc to clear the repeated dimension prompt. Point to **600** and **360** on the canvas as they are mentioned.

## 11 · 4:30–5:05 · Dimension the openings in close-up

Enter `ZOOMWIN` → `12,64` → `534,320`. The cutouts fill the canvas, with enough room for the large cyan numbers. Dimension them in this order.

| Command | First point | Second point | Dimension line |
| --- | --- | --- | --- |
| `DIMVER` | `300,140` | `300,220` | `365,180` |
| `DIMHOR` | `100,180` | `200,180` | `150,242` |
| `DIMVER` | `116,164` | `116,196` | `53,180` |

After each line, accept the measured text with Enter alone and press Esc. Add the radius note with `DTEXT` → `94,275` → `12` → `0` → `R16 BOTH ENDS` → **Enter** alone. Hold the close view long enough to read **80**, **100**, **32** and the radius note.

## 12 · 5:05–5:34 · Label and save the plan

Restore the full view. For each row type `DTEXT`, the insertion point, height, rotation `0`, and the text. Press Enter again on the empty text prompt to finish.

| Insertion point | Height | Text |
| --- | --- | --- |
| `0,394` | `20` | `SPLIT TROUGH COVER` |
| `468,394` | `15` | `PLAN IN MM` |
| `338,106` | `12` | `PIPE CLEARANCE` |
| `40,44` | `12` | `CENTERED IN EACH HALF` |

Click the floppy **Save** button. The full view stays with the drawing.

## 13 · 5:34–5:54 · Export the handhold

Enter `PARTEXP` (**Parts > Write Part File**). In **Export Part**, set the filename to `C:\FCAD5LT\HANDHOLD.flx`, leave **FLX Drawing** selected, and click **Save** or press Enter. In **Export Parts**, select **HANDHOLD**, then click **Part**. **ARROW** is the dimension arrow block. Leave it alone.

## 14 · 5:54–6:15 · Reopen and finish on the plan

Enter `CLOSE`, click the folder **Open** button, and give `C:\FCAD5LT\TROUGHCOVER.flx`. Use the full view if it needs restoring. Let the mouse indicate the opening, then the two handholds, and settle in the command area for the final hold. The [rehearsal folder](rehearsal/README.md) shows the closing frame and the close-up.

After the shot, also open the exported `HANDHOLD.flx`, use `ZOOMWIN` → `-85,-42` → `85,42`, and take its testdata picture. Keep the two newly saved FLX files from the take with their pictures for the filming deliverables.
