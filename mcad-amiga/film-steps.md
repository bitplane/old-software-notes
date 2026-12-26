# Film directions for mCAD 1.2.5

[Subject and dimensions](description.md) · [Narration](script.txt) · [Reopened picture](picture.png) · [Rehearsal files](rehearsal/README.md)

## Set up the take

1. From the workshop root run `programs/mcad-amiga/new/run-hidden.sh N /absolute/path/to/private-take` with your assigned, free display number for `N`. Start without a third argument. The launcher makes a private Amiga system directory and mounts `private-take/output/` as `Results:`. Use a fresh working directory for each complete take. Wait for the tan screen with a grid and a brown pen pointer.
2. On the launcher’s 1024 × 768 Xvfb screen the FS-UAE window has size 752 × 572 and starts at (136, 98). All points below use **root screen pixels**, counting right and down from (0, 0). Use the tip of the brown Amiga pen. To pick a menu tool, hold the right button, move from the menu heading onto the row, then release. A short right click during object selection cycles the highlight. All stated point clicks use the left button.
3. For a driven take use [actions.py](actions.py), with Python, Pillow, ImageMagick `import` and `xdotool`. Run each cue on the same private display, for example `python3 actions.py --display N --beat 0.7 03a`. The added beat is seconds on target before each click and menu release. Cues preserve the live tool state between calls. At the zoomed view the pen may land a few pixels differently between runs. Match the visible grid intersections on a manual take.
4. The narration rows give chapter, cue ID, spoken line and an extra hold in seconds. The times below use 128 words a minute plus the holds, about 5:12 overall. Time the actual reads with `shared/voice/speak OUT.wav "LINE"`, then place the clicks at the corresponding words. Capture menu holds and intermediate previews so the picture changes while the narrator describes each step. Use 1920 × 1080 at 30 fps for the finished edit.

## Picture and narration

| Cue | Time | On screen |
| --- | ---: | --- |
| 01a–b | 0:00 | Open on the finished sheet, using the actual reopened drawing. Trace the narrow end, the pairs of holes and the broad end as they are mentioned. Cut to the empty editor when he says Amiga. |
| 02 | 0:37 | **Options → GridSnap**. Leave the visible grid on. The enabled menu row reads **GRIDSNAP**. The grid intervals in the initial view represent half inches in this pattern. |
| 03a | 0:56 | **Draw → Line**. Click (257,284), then the upper shoulder (451,284), then the upper wide corner (674,229). Pause on the neck and the sloping edge as they are explained. |
| 03b | 1:13 | Continue the same Line command. Click (674,409), (451,352), (257,352), and (257,284). Repeat (257,284) to finish. The outline is one closed black path. |
| 04 | 1:31 | **Options → Zoom**. Click (228,263), then (438,374). The left end of the vane and its two straight neck edges fill the canvas. Pause on the zoom rectangle before committing if driving by hand. |
| 05 | 1:47 | **Draw → Circle**. Click the grid intersection three spaces right of the left edge and one space below the upper edge, near (394,275). Move to (417,275) and hold the white radius preview. Click to commit. The radius is about half a visible grid spacing. Circles are taken from the pointer position. |
| 06a | 2:11 | **Draw → Clone**. Left-click near the center of the circle at (394,275). The outline turns pink. Right-click once to cycle, hold on the pink circle, then left-click at the same center to accept the selection. The white copy follows the pen from this grab point. |
| 06b | 2:33 | Move straight down to (394,423), four grid spaces down. Hold on the white copy inside the lower edge, then left-click to place it. |
| 07 | 2:47 | **Part → Group**. Click (354,243), then move to (437,454) and hold with the rectangle visible. Click to finish. Enclose both circles fully. |
| 08a | 3:04 | **Draw → Clone**. Click the upper hole near (394,275). Right-click once to cycle from the outline to the holes. Both should turn pink. Left-click that same upper center to confirm the group. |
| 08b | 3:18 | Move across the same row to (670,275), six grid spaces right. Pause on both white circles at the right. Left-click to place the duplicate. The neck should have two rows of two black holes. |
| 09 | 3:34 | **Options → FullPlot**. Then **Options → Zoom** and click (507,318) twice to back out by a factor of two. The vane remains centered, with room for lettering. |
| 10 | 3:48 | **Colors**, second row, second swatch (blue). **LineType**, third sample. **Draw → Line**. Click (334,320), then (680,320) twice. The blue dashed centerline runs through the middle of the neck and broad end. |
| 11a | 4:03 | Pick the top solid sample in **LineType**. Choose **Draw → TextSize**, then click (234,432) and (249,409). Choose **Draw → Cursor**, click the title baseline (334,208) and type `WINDMILL TAIL VANE`. |
| 11b | 4:22 | Choose **Draw → TextSize** again. Click (234,450) and (246,433). For each row below choose **Draw → Cursor**, click its baseline and type the row. Each Cursor placement starts the row, so there is no Return between rows. |
| 12 | 4:41 | **Options → Grid** toggles the grid off. **Options → RePlot** redraws the sheet. **Project → Save As** with the drawer empty, type `Results:VANE.cad` in the file field and press **Return**. **Project → Open** and click **Ok** in **Erase current drawing?** if prompted. With the drawer empty, enter `Results:VANE.cad` and press **Return**. Opening fits the drawing and notes to the window. |
| 13 | 4:57 | Point from the left edge to the first hole centers, then briefly across to the second pair. Move the pen clear of the sheet. Hold two seconds on the finished pattern after the last words. |

### Lettering below the vane

The cue driver uses `11b-size`, then `11b-1` through `11b-4`. Enter these rows in order.

| Baseline | Type |
| --- | --- |
| (334,430) | `15 X 8 IN   NECK 7 X 3 IN` |
| (334,453) | `4 HOLES   1/2 IN DIA` |
| (334,476) | `FIRST PAIR 1 1/2 IN FROM LEFT` |
| (334,499) | `2 IN ACROSS   3 IN BETWEEN PAIRS` |

Use `12-clean`, `12-save`, `12-open`, `12-erase` and `12-load` as separate driver cues. Wait until the erase confirmation appears before `12-erase`, which clicks **Ok** at (188,156). Wait until the **Open Drawing** requester appears before `12-load`. The file requester may prefill a name. Clear it with **Delete** and **Backspace** before typing.

### Where to crop

- Capture the entire FS-UAE window throughout. Keep it in view for the menu moves. Use a steady cut to a close crop after the tool is picked, especially between the two clicks for Circle and before placing either Clone.
- On the native neck zoom, crop around root x = 215–748 and y = 201–453 for cues 05–08. Keep both the grab point and the destination visible. The [group selection](rehearsal/selected.png) and the [white copy](rehearsal/copy-preview.png) show what to hold on. Put a large, short size caption beside the action as each size is spoken. Use **½ in diameter**, **2 in across centers**, and **3 in between pairs** on their own beats.
- On cue 03, frame the outline and briefly hold each size beside the edge it describes. On cue 11b use a close crop of the lettering at root x = 322–860 and y = 408–506. Let each row appear as the narrator names it. Use the clean reopened sheet without captions for the closing hold.
- Crop host borders and desktop out of the film. The on-screen file name uses the guest volume only. Use the description heading and opening paragraph for the title and description. [Description](description.md)

## After the take

Use the drawing from the recorded session for the final test data. The plan’s rehearsal copy is available to check the result or to stage the opening shot.

1. Copy `output/VANE.cad` and capture the picture after the on-screen reopen. Save the raw files under `programs/mcad-amiga/new/testdata/`, with an inventory of the outline, the two groups of holes, the centerline and the stroke lettering.
2. With `VANE.cad` current, use **Project → Plot** and **Project → ..1 Pen** (driver `plot one-pen`). They write `VANE.plt` and `VANE.plt0` through `VANE.pltF` in `output/`. Pens 4 and 5 carry cutting geometry and notes respectively. File 0 initializes the one-pen streams. Keep the whole set.
3. For the reusable strap pattern, choose **Part → Save As**, click the upper left hole near (205,264) in the reopened view, cycle from the outline to the pink pair with a short right click, and confirm with a left click. Leave the drawer set to `part`. Clear the file field and type `strap-holes`, then press **Return**. The part is written to `system/Part/strap-holes` in your private runtime.
4. In your own runtime’s `system/mCAD.prtdef`, set line 2 to `Results:VANE.prn`. Leave the other lines as supplied. After confirming the full sheet is in view, choose **Project → PrtScrn** (driver `print`). It writes a rotated monochrome Epson stream to `output/VANE.prn`. The plot and printer files are device streams. Use the plot and raster layouts in `programs/mcad-amiga/new/format.md` to make previews for the inventory.
5. Put the film, description, script and production tools in `programs/mcad-amiga/new/film/`. Stop your private launcher and its display when finished. Use the launcher’s own terminal or its specific process ID.

The emulator takes menu and point input through the Amiga pointer. If the outline highlights during Clone, use the short right click and verify the pink circle or pair before accepting. If the white clone goes diagonal, keep the pen at the original pick’s row for the second strap. A short right click at the white preview abandons it so Clone can be started again.
