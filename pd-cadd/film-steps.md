# Recording plan

Open on the finished carrier with the rim guides visible. Build it from an empty drawing. End on the reopened cutting view. The narration is in [script.txt](script.txt), and the title, description and model dimensions are in [description.md](description.md). The saved examples and screen landmarks are in [rehearsal](rehearsal/README.md). Allow about five minutes. Read the calls to action against the live prompts. Wait for the spoken number before entering it and leave each resulting shape on screen long enough to read. The script's last column gives the short holds after each line.

## Set up the session

1. Copy `programs/pd-cadd/new/setup` to your private work directory. Copy all five files from [inputs](inputs/) to `dos/PDC` in that copy before launch. The ASCII files have DOS line endings. They are the original coordinate and lettering inputs used on camera.
2. Make `dos/PDC/SCRIPT` in the copy for the coordinate export. Run the copied `tools/desk.sh DISPLAY_NUMBER` on a free display assigned to you. Use the supplied configuration, a 1024 × 768 hidden display and the 640 × 480 PD CADD window at (0, 0). Get to `Enter Command`, move twice inside the drawing canvas and keep the cursor there for typing.
3. Capture the PD CADD window only, with the full 640 × 480 screen for the main shots. Fit it at 2× nearest-neighbour in a 1920 × 1080 frame, centred with black margins. Capture at 30 fps. Use the actual `Zoom Window` close-up for the rim dimension. For a prompt that needs an insert, crop the lower-left prompt and enlarge it to 3×. Keep the command and geometry in time with the voice.
4. Rehearse with `./replay.sh DISPLAY_NUMBER CUE [SCREENSHOT.png]` from this plan, or use the manual instructions below. Each cue continues where the preceding one left off. The optional `coords` cue goes after `06c`, before `07`. The replay uses [input.sh](input.sh), a copy of the workshop's held-click helper. It runs faster than the narration. For the live take, use individual inputs or break the cue at the matching spoken beat.
5. If a run loses the command prompt, press Esc and check the most recent landmark before continuing. A repeated `DI` adds geometry to the drawing. Clear any practice drawing with `ED`, Y, or restart from a clean copy for a full retake. The drawing uses the original program's window and prompts throughout.

Pairs in the tables are **X11 pointer pixels**, relative to the window at (0, 0). Use a held left click unless marked right. PD CADD's crosshair draws at a lower pixel Y than the X11 pointer's Y. Read the guest crosshair and prompts if the pointer mapping differs. Model coordinates in the [drawing description](description.md) use millimetres. Type command keys without Enter. Press Enter after inputs such as names, offsets and numbers.

## Build the board

| Cue | Screen action | Landmark |
| --- | --- | --- |
| 01a–b | Use a lift from the final take with rims on. Hold the wide drawing, move the cursor toward the grip on the first line, then point successively to a cut circle and its larger rim on the second. Cut to the blank when the narration turns to the program. | Four grey openings inside cyan rims and a white handhold. |
| 02a–b | Show **File > Data In**. Select the menu item or leave the menu with Esc and type `DI`. Enter `BOARD.DI`. The file sets `mm`, draws the eight border segments and fits them. Type `DP`, then `0`, to display whole millimetres. Repaint with `RG` if the filename window leaves a trace. | White blank, about x127–512 and y18–403 in the guest image. Keep this fit through cue 07. |
| 03 | **File > Data In** (`DI`), `FIRST.DI`. Show the circle appearing as the narrator says the radius. | One grey circle in the lower left. |
| 04a | **Window > Win Copy** (`WC`). Click (185, 328), then (275, 402). In the video pause at the box around the centre, with the circumference crossing the selection. | `Locate copy source` after the second corner. |
| 04b | Left-click (228, 367) as the source point. At `Locate copy destination`, type `124,0` and Enter. Enter `1` at `Enter Number of copies`. The point you pick to copy from can be approximate because the typed displacement is relative to that point. | Two holes across the lower row. |
| 05 | `WC` again, corners (185, 328), (460, 402). Source (228, 367). Type `0,136` and Enter, then `1` and Enter. | The second row appears with the same spacing. |
| 06a | `DI`, `GRIP.DI`, then `RG`. | White square-ended handhold centred between the rows. |
| 06b | Click the white palette cell at (635, 8). Move to (309, 245), then (318, 252) to return to canvas. **Draw > Fillet Radius** (`FR`), `8`. **Snaps > Fillet** (`FL`) once for each of the four pairs below. Show the first two picks clearly, then keep the other three changes visible. `RG` cleans up. | Four rounded corners and short vertical flats at the ends. |
| 06c | **Draw > Block Create** (`BC`), window corners (235, 210), (403, 282). Right-click (260, 272) to snap the reference at the lower-left tangent. Type `HANDHOLD`. **File > Blk Save** (`BS`), `HANDHOLD`. | The block picker returns to `Enter Command`. `HANDHOLD.BLK` appears in `dos/PDC`. |
| 07 | **Draw > Layer Select** (`LS`), `3`. `DI`, `RIMS.DI`, then `RG`. | Cyan dashed rims, one centred on each cutting circle. Current layer 3. |
| 08a | **Zoom > Zoom Window** (`ZW`), corners (255, 315), (384, 420). Set **Text > Text Size** (`TZ`) to `5`. | Lower pair fills the canvas. The cyan edges flank the middle. |
| 08b | **Dimension > X-direct** (`DX`), right-click (242, 241), then (397, 241), at the vertices on the facing rim flats. Place the dimension with left-click (320, 300). Hold the resulting number through the clearance explanation. `ZL` returns to the board for the sentence about the rows and the grip. | `24mm` in the close-up. Dimension graphics belong to layer 3. |
| 09 | `LS`, `2`. `DI`, `MARKS.DI`. `ZA` and `RG` fit the board and the notes at its right. Then **Draw > Layer Hide** (`LH`), `3`. `ZA`, `RG`. | Lime centre marks and readable sizes. The cyan rings and their dimension vanish together. |
| 10a | **File > Dwg Save** (`DS`), `POTBOARD`. Then **File > Dwg Load** (`DL`), `POTBOARD`. `ZA`, `RG`. The cutting view should reopen with layer 3 hidden. Briefly repeat `LH`, `3` to show the rims come back. | `POTBOARD.DWG` in the status box. |
| 10b | Toggle layer 3 off again with `LH`, `3`. `ZA`, `RG`. Leave the plain cutting view on the last line. Park the pointer clear of the drawing. | A full board and its four sizes. |

Fillet picks for cue 06b, working clockwise from the upper left:

| Corner | First side | Second side |
| --- | --- | --- |
| Upper left | (277, 223) | (248, 239) |
| Upper right | (365, 222) | (392, 242) |
| Lower right | (392, 253) | (365, 272) |
| Lower left | (249, 253) | (277, 272) |

## Keep the drawings

Keep the files produced by the recording run. Save the DWG with layer 3 hidden, as in cue 10a. Use the reopened cutting view as its picture and consider an additional view with rims visible. The handhold is a line block. To check the block independently, quit (`QU`, N if asked to save, then Q if offered), make `dos/PDC/BLK` in the private copy, copy the saved `HANDHOLD.BLK` into it and restart. In a fresh drawing use `BL`, `HANDHOLD`, then `BP`, `HANDHOLD`, click in the canvas, and press Esc. Fit with `ZA` and take its picture.

For the coordinate example, use the `coords` cue after saving the block with the board still in the original fit. **File > Data Out** (`DO`), enter `BOARDPTS`, then use four right-clicks at (127, 461), (512, 461), (512, 35), (127, 35). These are the ends of the two vertical stock edges, starting at the bottom of the left edge and going counter-clockwise. The first pick sets the origin at nominal (0, 8). Escape closes the file, and `RG` clears the temporary marks. The demo writes `SCRIPT\BOARDPTS.DO` with offsets (260, 0), (260, 244), (0, 244). The origin line can contain floating-point roundoff. For its picture, open **File > Shell** (`SH`) and enter `TYPE SCRIPT\BOARDPTS.DO`. Use `EXIT` to return. Keep this outside the film cut.

Put the native DWG, reusable BLK and coordinate list with their pictures in the film job's test data, with a note describing the cutting geometry and layers. The demo disables plotting, DXF output and Save TXT. It can produce `.DWG`, `.BLK` and `.DO` by the routes above.
