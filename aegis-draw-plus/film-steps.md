# Rehearsal and camera plan

## Set up the Amiga

Run [prepare.sh](prepare.sh) with an empty private work directory as its only argument. It copies the extracted Aegis DRAW Plus 2.01 files and the workshop's FS-UAE setup. From that directory run `tools/session.sh NUMBER` with a free, assigned hidden display number. The rehearsal used 960 × 720. In the input or capture shell, set `DISPLAY=:NUMBER` and `XAUTHORITY="$PWD/run/Xauthority-NUMBER"` using the same number. Give Workbench time to boot. Double-click **Data**, then **DrawPlus**. [replay.sh](replay.sh) has a `boot` stage for these two clicks once the Data icon appears. Wait for the header to show `HOOK` and for the rulers to finish painting. Send `stop` followed by a newline to `run/control` when finished. The session script stops its own emulator and display.

For the opening shot use the finished [TOOLRACK](drawings/TOOLRACK) in a separate take. Copy it into the private `guest/` directory before boot, then use the reopen procedure below. Start the construction in a fresh session with a blank drawing. The replay stages drive real mouse and keyboard input. Call each one from the work directory, in order, and hold at each completed state for the matching narration. All positions here and in the script refer to the uncropped 960 × 720 source. Use the recorded application output for the film.

Hold the right button for menus. Move to the named item, across to a submenu if there is one, then release. Use the left button for all canvas points. Hold each click about 0.12 seconds and leave about 0.15 seconds between the two clicks of a double-click. After a redraw or a requester, wait for the red crosshair. For editable fields, click past the last digit, Backspace over the existing value, then type the new one.

## Take list

Use the matching takes in [script.txt](script.txt). The times are approximate edit lengths, including reaction holds. Adjust to the spoken takes.

| Take | Time | Replay stages | On-screen action |
| --- | --- | --- | --- |
| 01 | 22 s | Reopen procedure | Establish the whole finished sheet. Move in on the lower-left rack and rake heads, with `4 IN CLEAR` legible on “four inches.” |
| 02 | 24 s | `page`, first half | Drag the drawing window's lower-right sizing gadget from (841,486) to (898,576). **Options > Format**. Leave X and Y at 0 and Scale at 1, set Width 64 and Height 37, then **Modify**. **Display > Full Display**. |
| 03 | 21 s | `page`, second half | **Preferences > Data Snap > Off**. Leave Grid Snap on. **Options > Grid Size**, X=1 and Y=1, then **Modify**. End at the first corner of the fork. |
| 04 | 26 s | `fork` | **Tools > Polygon**. Click the vertices in the order below. Double-click the last one and hold on the two-inch mouth. |
| 05 | 24 s | `group` | **Edit > Group**. Click (8,22) then double-click (16,12). At **Type Name**, click the strip, type `FORK` and press Return. |
| 06 | 25 s | `array` | **Edit > Array**. Use the same selection box. In **Array Area** set Width 20, Height 0, Angle 0, **# Of Copies** 2. Click **Modify** on the cue “there they are.” Widen to frame the row of forks. |
| 07 | 20 s | `rail` | **Tools > Rectangle**, then (4,21) and (60,24). Hold briefly on the two ends and the clean junctions with the forks. |
| 08 | 25 s | `pitch` | **Options > Line Weight**, top sample. **Options > Font Size**, Width 1.1, Height 1.6, then **Modify**. **Tools > Dimension**. Pick (12,26) then (32,26). Wait a beat. Pick (32,26) and (52,26) for the second dimension. Keep both figures readable. |
| 09 | 23 s | `title blue` | **Options > Font Size**, 1.9 × 2.6. **Tools > Text**. Click (4,31), type `GARDEN TOOL RACK` and press Return. **Preferences > Layer**. Click column B row 0, then **OK**. The status must show L:B0. In **Colors**, choose the vivid blue in row 2 column 2. |
| 10 | 35 s | `tooth rake neighbor` | Make the rake head and copy it as detailed below. Close on the first head while drawing it. Widen as the second arrives. |
| 11 | 31 s | `clearance units`, then toggle the layer | Add the gap bracket and notes below. Start close on the two tips and the four-inch label. Switch to the whole rack for the layer toggle. |
| 12 | 27 s | `save`, then reopen | Show the file requester, the extensionless filename, the reopened drawing and a last hold on the whole sheet. |

### Vertices and labels

All values in this section are drawing coordinates in inches. The replay file has the corresponding host clicks. With the resized window and Full Display, origin is near source pixel (106,477), ruler X steps about 12.1 px per inch and Y rises about 11.1 px per inch. Grid Snap brings the mouse to the whole-inch point. Use the uncut 960 × 720 capture for replay, even if you crop later.

- **Fork.** Visit (9,21), (9,13), (11,13), (11,19), (13,19), (13,13), (15,13), (15,21). Double-click (15,21) to close. Group before adding the rail, so the selection includes only the fork. The two array copies are translated 20 and 40 inches across.
- **Rake tooth.** With the blue pen and B0 active, use **Tools > Line** from (4,7) to (4,5). Double-click the endpoint. **Edit > Array**, click (3,8) then double-click (5,4). Width 2, Height and Angle 0, **# Of Copies** 8, **Modify**.
- **First head.** **Tools > Rectangle** from (4,7) to (20,8). **Tools > Line** for braces (6,8), (12,11), (18,8). Double-click the last point. With Line still active, pick (12,8) then double-click (12,12) for the stem.
- **Second head.** **Edit > Array**. Click (3,13), double-click (21,4), Width 20, Height and Angle 0, **# Of Copies** 1, **Modify**. The selection finishes below the fork. The rectangles now span X=4–20 and X=24–40.
- **Clearance.** **Options > Font Size**, 0.85 × 1.25. **Tools > Line**, then (20,5), (20,4), (24,4), double-click (24,5). **Tools > Text**, then place `4 IN CLEAR` at (18,2), `HEAD SPANS` at (44,8), and `BELOW RACK` at (44,6). Press Return after each. The bracket follows the tooth tips at X=20 and X=24.
- **Units label.** **Preferences > Layer**, cell A0, **OK**. **Colors**, first swatch (black). With the small font size, place `TOP VIEW / IN` at (46,31). Press Return.
- **Layer reveal.** **Display > Layers Shown**, click B0, **OK**. Keep A0 active. Wait for the repaint to finish and the red crosshair to return, about eight seconds in the rehearsal. Then use the same menu and cell again to restore B0. The dialog's B0 cell is source pixel (312,155) and **OK** is (328,384). Compare the screen references below.

## Save and reopen

1. **Project > Save As > Drawing**. Click past the end of the drawer field at (600,159), clear `Drawings` with Backspace and press Return. Wait for the list to refresh. In **file**, type `TOOLRACK`, then click **OK**. When the native file is ready it is at `guest/TOOLRACK`. The title should be the bare name.
2. **Project > Open > Drawing**. In a fresh process the default path may ask to insert `DF1:`. Click **Cancel** at (295,187) and dismiss **Wrong Diskette?** with **OK** at (191,212). Clear the entire drawer field with Backspace, press Return to list the program drawer, then enter `TOOLRACK` in **file** and click **OK**. Accept **Kill Existing Drawing?** if asked after saving. If the reopened window is small, wait for the first redraw and use the same lower-right resize drag as in take 02. **Display > Full Display** restores the overview. Allow the title, geometry and rulers to settle before capturing.
3. The guest may create a Workbench `.info` companion plus FS-UAE metadata. The native drawing for the handoff is the extensionless file.

For the filmed drawing's companion files, use **Project > Save As**. **Part** offers the stock definition `FORK`. **Part List** writes a text count of three. **IFF Bitmap** takes a basename and appends `.hpic` at this resolution. **Colors** appends `.hcol`. **Settings** takes an explicit filename. For **Plot**, pick **HP 7475A** under **Project > Pick Plotter**, then **Save As > Plot**, answer **No** to **Plot Drawing to Scale?** to fit the sheet, and name the plot file `TOOLRACK.HPGL`. Wait for each file to finish before copying it. Keep B0 displayed for the full drawing image.

## Framing and rhythm

- Capture the hidden X display at 30 fps. The app bounds at full view are approximately x=52–905, y=19–551. Crop out the emulator surround for the overview and fit that area into the 1920 × 1080 output with its proportions intact. Keep the title and pointer in the frame for menu actions. Use the cursor-free finished geometry for the end hold.
- Push in with an edit or a source crop. Approximate source boxes are x=181–317, y=226–349 for the fork, x=239–750, y=154–246 for the pitch, and x=235–507, y=340–465 for the gap. Use surrounding tool geometry to establish where each close-up belongs. Let the pitch numerals and the gap label sit fully readable for at least two seconds.
- Show the box before the Array requester, then let the copies arrive as the narrator finishes the instruction. Keep the button press and the redraw together. Trim waits after the drawing has settled and cut across repeated field editing if needed. Avoid letting several minutes of finished geometry sit under instructions for actions that already happened.
- Match [first fork](screen/fork.png), [three forks](screen/array.png), [pitch](screen/pitch.png), [rack only](screen/rack-only.png) and [reopened full sheet](screen/reopened.png). Do a 1920 × 1080 playback check of the two pitches and the four-inch gap before the final export.
