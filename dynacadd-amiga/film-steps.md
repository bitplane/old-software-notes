# Cream-can cradle rehearsal and recording plan

Use [script.txt](script.txt) for the eight narration blocks and [description.md](description.md) for the release title and description. Aim for 5–6 minutes. Open the [completed sheet](reference/README.md) for the first few seconds, then record a build from an empty drawing. The model is two wooden V-notched boards on two skids. The end view shows the round can touching both slopes and clearing the deck. The isometric view lets the viewer distinguish the two boards and see how the skids run under them.

## Set up

From the workshop root, start a private installation on an assigned hidden display. Use separate session directories for the opening-shot reference and for the live build.

```sh
bash programs/dynacadd-amiga/new/film/plan/run-film.sh /path/to/private/session DISPLAY_NUMBER
```

The launcher copies the four-disk edition’s application files from disks 1, 2 and 4 and boots Workbench 3.1 and DynaCADD 2.04.04. It uses FS-UAE 3.2.35 with the A1200/1230 preset, a 68882 and 8 MiB fast RAM. Allow the software-rendering and expansion-ROM messages to fade before the take. In FS-UAE, **F12+Q** closes the window and the launcher stops its X server.

All pixel coordinates below refer to the entire 1280×1024 hidden display and the tip of the guest pointer. The CAD screen runs approximately from (127,102) to (1151,920). For FFmpeg X11 capture, use `1024x820+127,102` and `-draw_mouse 0`. X11 capture then includes the Amiga’s own cursor. Preserve aspect ratio in the 1920×1080 edit. Show the title strip and left tool pads while a tool is chosen. Cut closer for numeric entry and the fit check. For the closing sheet, an approximately 790×490 crop starting at (350,350) has both views and their labels. For the clearance sentence, crop to the left view around (355,415) through (725,805). These are crops from the application, and the reference screenshots retain the full display coordinates.

Move the mouse to the drawing area before entering positions. Type command tokens in English, with a **Space after every word**, including the last. **Return**, `x,y` or `x,y,z`, **Return** gives an exact point. Type a single number and **Return** in the calculator or layer requester. In the main CAD screen a right-click or **semicolon** finishes a chain or accepts a selection. On the title strip, hold the right button, move to the menu row, then release. Blue-grey ink on a command icon means its option is selected. Black ink on the same icon means the option is off.

The [point helper](point.py) sends relative movements to FS-UAE and can click the indicated guest coordinate. The [rehearsal commands](rehearse.sh) enter the seven construction stages separately. Use the live interface for the first point, the clicks that select the main tools, and the projections. The helper can take over repeated coordinates while you record, or you can enter the table by hand. A stage expects the preceding stage’s drawing state and the original sheet framing. With `FILM_DISPLAY` set to the assigned display (including its leading colon), run `bash rehearse.sh STAGE` from the plan directory. The stage names in order are `views`, `outline`, `thickness`, `board-caps`, `copy`, `skids`, and `skid-caps`. To target a single icon, for example, run `python3 point.py click:256,210`.

## 01 · 0:00–0:22 · Show the job

Start on the completed sheet. Move the cursor over the two sloping edges, then point briefly to the gap beneath the blue circle. Cut to the live installation at the drawing parameters. Save the file pickers and startup for off-camera setup if the establishing shot already shows the program name.

## 02 · 0:22–0:58 · Set up the two views

1. Use **Teil laden** (378,421). In **Teil aktivieren**, type `Cradle` into **Datei** and press Return in `CAD:Parts`. Use **Zeichnung laden** (378,457), type `Sheet`, and press Return. Keep A4 landscape, drawing units **cm** and drawing scale **1 cm to 1 cm**. Click **OK** (382,662). The launcher starts in 2D.
2. Type `EDITVIEW DEFVIEW CVIEWSCL `. Enter `0.34` in **Taschenrechner**. Type `CVIEWGCP ` and click **Vorne** (414,490) in **GCP-Auswahl**. With the pointer in the sheet, enter `7.3,6.4` for the view origin and `0.6,2` and `14.8,19.3` for the bounds.
3. Repeat **EDITVIEW → DEFVIEW**, set **CVIEWSCL** to `0.28` and **CVIEWGCP** to **Iso** (570,524). Enter origin `24.4,9.3` and corners `15.1,2` and `29.1,19.3`. Show the second frame appearing.
4. Click **2D** at (256,210) so it reads **3D**. On the title strip choose **GCP** (744,109) → **Vorne** (771,148). A view controls what you see. The GCP controls what the three coordinates mean. Keep the working pointer in the left view for model entry, near (530,695). In this plane the entered coordinates are width, height and depth in cm. Positive local depth runs along negative world Y.

## 03 · 0:58–1:40 · Draw the first board outline

Click **Insert** (153,139), then **Line** (204,254). **INSERT LINE** does the same job. Use exact 3D positions in this order. Show the first few point requesters and keep both views visible as the V appears.

```text
-18,0,0   18,0,0   18,16,0   12,16,0
  0,4,0  -12,16,0 -18,16,0  -18,0,0
```

Finish with **semicolon**. The width is 36, the height is 16, and either slope changes height by 12 over the same horizontal distance. Each shoulder is 6 wide.

## 04 · 1:40–2:38 · Give it thickness and close the ends

1. Click **Transform** (307,139), **Project** (307,325) and **PROJDEPTH** (152,441). Enter `3`. Set **PROJFACES** (254,441) on. Click **ALL** (203,556), move the pointer back over the left view, then confirm with **semicolon**. The isometry shows the seven side faces around the board. Hold for a moment when the profile becomes a board.
2. Close the two broad sides with the six faces below. Start `INSERT FACE ` afresh for each row. Enter the listed positions in sequence. After **three** positions, press **semicolon** to complete a triangle. Four positions automatically make a quadrilateral. Starting the command again clears the old rolling edge before the next face. The two small seams in the broad sides are edges of the fitted faces.

| Depth | Corners in order, written as width,height |
| --- | --- |
| 0 | `-18,0` · `0,4` · `18,0` |
| 0 | `-18,0` · `-18,16` · `-12,16` · `0,4` |
| 0 | `0,4` · `12,16` · `18,16` · `18,0` |
| 3 | `-18,0` · `18,0` · `0,4` |
| 3 | `-18,0` · `0,4` · `-12,16` · `-18,16` |
| 3 | `0,4` · `18,0` · `18,16` · `12,16` |

Show one triangle and one quad at normal speed. Condense the repeated requesters with cuts, leaving the profile and the mouse visible at the beginning and end of each short run.

## 05 · 2:38–3:15 · Copy the board

Type `TRANSFORM TRANSLATE ` or click **Transform** and the two-object arrow at (307,254). In the lower options pad click the **Copy** icon (203,442), which shows two solid rectangles. Hover text reads **Objekte kopieren**. Set the **TRANSFACE** cube at (305,441) **off**. Select **ALL**, move into the end view and confirm. Enter `0,0,0` followed by `0,0,22`. End with **semicolon** and show the two separate boards in the isometry. The boards occupy depth ranges 0–3 and 22–25, giving a 19 cm space between the inside faces. A connecting surface between the boards indicates that **TRANSFACE** was still on. Undo and repeat the copy with the cube black.

## 06 · 3:15–4:08 · Lay two skids underneath

1. Click the Layer family (153,209). Type `EDITLAYER SELLAYER `, enter `1` in **Layername eingeben** and press Return. This activates the skid layer and temporarily switches the boards off. In the end view, enter `INSERT BOX `, then `-15,-3,-2` and `-11,0,-2`. With the box tool still active, enter `11,-3,-2` and `15,0,-2`. Each skid is 4 wide by 3 high. Both start at depth −2.
2. Use `TRANSFORM PROJECT PROJDEPTH `, enter `29`, and check that **PROJFACES** is on at (254,441). The Copy face switch and the Project face option must each be checked before use. Click **ALL**, move over the end view, and confirm. Only the isolated skid layer is selected. The skids end at depth 27.
3. Close the ends with `INSERT FACE `, starting fresh for each row. Enter these four sequences.

| End | Four 3D positions |
| --- | --- |
| Left skid near depth −2 | `-15,-3,-2` · `-15,0,-2` · `-11,0,-2` · `-11,-3,-2` |
| Right skid near depth −2 | `11,-3,-2` · `11,0,-2` · `15,0,-2` · `15,-3,-2` |
| Left skid at depth 27 | `-15,-3,27` · `-11,-3,27` · `-11,0,27` · `-15,0,27` |
| Right skid at depth 27 | `11,-3,27` · `15,-3,27` · `15,0,27` · `11,0,27` |

4. Click the Layer family again. Enter `EDITLAYER LAYERON ` and `0`. Both skids should now run under both boards and project 2 cm past each end. Show the return of the boards in the isometry. Retain a few seconds of the full wireframe before the next cut.

## 07 · 4:08–4:50 · Produce the visible-edge sheet

1. Remain in **3D**. Enter `EDITLAYER SELLAYERT ` and `2`. This makes layer 2 current and keeps layers 0 and 1 visible. The active pen is black. Open **Setze** (435,109) → **Hidden Line** (500,311). In **Hidden-Line Parameter**, turn on **Erstelle 2D-Objekte** (640,453) and **Flächen zusammenfassen** (640,523). Keep **Zeige alle Objekte** off. Keep view buttons **1** and **2** blue (671,560 and 706,560). Turn buttons **3** and **4** off (743,560 and 777,560). Click **OK** (550,599).
2. Type `EDITVIEW HIDEFACE ` or click the lower-right icon of the View command pad (306,359). Wait for **Entferne verdeckte Linien** and the watch cursor to finish. The visible lines are placed on layer 2. This calculation is part of the shot. Trim the wait if needed and hold on the result.
3. Type `EDITLAYER SELLAYER ` and enter `2` to isolate the generated lines. If a blank **Layername eingeben** stays open, click the field (620,506), type the value again and press Return. Switch to **2D** (256,210). Enter `EDITLAYER SELLAYERT ` and `3` so the new drawing annotations occupy layer 3 and the visible edges stay on screen.

## 08 · 4:50–5:55 · Check the can and the deck

1. Use **Setze → Papierfarbe** (550,384), then white **2** in **Farbauswahl** (670,444). White provides contrast for the blue pencil line and text. Use the **Setze → Stiftparameter** menu (500,219) or **Right Amiga+P**. In **Aktuelle Stiftparameter**, select pen **3** (567,392) and width **2** (644,548), then **OK** (645,675). Draw `INSERT CIRCLE CIRRAD `, calculator radius `4.08`, center `7.3,13.52999`. Draw `INSERT LINE ` from `0.92,5.38` to `13.85,5.38` and finish the chain. This line is the wagon deck.
2. Return the pen to black **1** (338,392), width **1** (491,548). The text goes on the 2D sheet. Set `INSERT TEXT TEXTHEI ` to `4.7` mm, `TEXTWID ` to `3.9` mm, and choose `TEXTCENT `. Wait for each calculator to open, check the value, then press Return. For each line below type `TEXTLOC `, type the text in **Texteditor**, accept with **Ctrl+Return**, then enter the origin as an exact 2D point. Click **A** (204,324) to return to the Text group if you switched families.

| Text | Position |
| --- | --- |
| `24 CM DIA.` | `7.3,13.28` |
| `12 CM DECK CLEARANCE` | `7.3,4.18` |
| `END VIEW` | `7.3,2.9` |
| `ISOMETRIC` | `21.95,2.9` |

3. Give the title its own size. Start `INSERT TEXT TEXTHEI ` again and set it to `6`. Set `TEXTWID ` to `4.8`, select `TEXTCENT `, and open a fresh **Texteditor** with `TEXTLOC `. Place `CREAM CAN CRADLE` at `14.85,19.0`. If the view rectangles or origins are visible, switch off **Tools → Rahmen**, **GCP**, and **Ursprung** at menu y129, 148 and 166. Move the mouse out of the sheet and open the View family to clear the drawing prompt.
4. Keep the end crop up for the fit check. The center of a 12 cm radius circle touching both 45° slopes sits at height `4 + 12 × sqrt(2)` or `20.97056` cm. Its bottom is at `8.97056` and the deck is at `−3`, giving `11.97056` cm of clearance. The end view uses factor 0.34, so the sheet radius is `4.08`, the center height on paper is `6.4 + 0.34 × 20.97056`, and the deck height on paper is `6.4 − 0.34 × 3`. The two labels give model sizes. Point to each contact in order and then move from the circle’s bottom to the deck. Wait until the narration reaches the isometry before cutting back to the full sheet.
5. Use **Datei → Teil sichern** or **Right Amiga+S**, then **SPEICHERN** (842,506) when prompted. The master consists of `Cradle.PRT`, `Cradle/Sheet.DWG` and `Cradle/Sheet.DPT` in the private `CAD:Parts` directory.

## After the take

Reopen the mastered part and sheet after restarting the emulator. If **Auto-Start** names the correct part and sheet, choose **AUTO**. Otherwise use **Nein**, then **Teil laden** → `Cradle.PRT` and **Zeichnung laden** → `Sheet.DWG`. Keep the matching **DPT** alongside the DWG. Record a picture with layers 2 and 3 visible. To inspect the editable model, use `EDITLAYER SELLAYER ` → `0` followed by `EDITLAYER LAYERON ` → `1`. The two views are still defined. For a model-wireframe picture, turn **Rahmen**, **GCP** and **Ursprung** on again if desired. Restore the presentation using `SELLAYER ` → `2`, then `LAYERON ` → `3`.

For the finished film’s test data, keep the native triplet together. Open **Datei → Datei-Transfer** (**Right Amiga+X**) and use the lower **Export aus DynaCADD** rows. With layers 0–3 visible, click **DEF 3.0** (399,523), type `Cradle` in the filename field in `CAD:Transfer`, and press Return. This was checked with the reopened rehearsal part. The DEF contains all 38 3D faces and all 280 generated visible edges, as well as the can, deck and labels. Use **DXF 2D** (559,523) for the visible-edge sheet and annotations and **DXF 3D** (720,523) with model layers 0 and 1 visible. For the 3D surface exports on the same panel enable layers 0 and 1 and write Imagine, Sculpt, LightWave, VideoScape and Caligari. The **Print, plot and write coordinates** section of the [DynaCADD guide](../../guide.md) gives the driver and Disk settings for the listed output types. Plot or print with layers 2 and 3 visible for the finished sheet. The final drawing has no standalone point entities, which are the inputs for the point-list output. Check EPS title metadata and remove any workstation path. Check the 2D exports against the end-view overlay and the 3D exports against the two boards and the two skids. The on-screen transfer panel and filesystem picker belong outside the narrated take.
