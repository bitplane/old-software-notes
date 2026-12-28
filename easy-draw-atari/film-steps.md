# Recording the egg-carton label in Easy-Draw

[Title and description](description.md) · [Narration](script.txt) · [Reopened label](picture.png) · [Rehearsal drawing](EGGLABEL.GEM)

## Set up

Start at the workshop root. Use your assigned free display and a new private folder. This launcher copies the needed files off the original Atari disk, sets up GDOS on the private C: drive and boots straight into Easy-Draw on a hidden Xvfb display. It uses Hatari 2.6.1, EmuTOS 1.4, 4 MB and ST High monochrome. The editor and fonts in this copy work together at that resolution.

```sh
programs/easy-draw-atari/new/film/plan/run-hidden.sh DISPLAY_NUMBER /absolute/path/to/private-take
```

Wait for `EMPTY_1.GEM`, the white page and the arrow cursor. The Hatari window is 640 × 400 at root position (0,0). The coordinates below are screen pixels measured right and down from the top left. Use the tip of the Atari pointer. The instructions assume the initial Letter portrait sheet at **Zoom → Normal**, with snap off. Leave the zoom there throughout construction and typing.

To stage the opening shot, copy the supplied `EGGLABEL.GEM` to `c/` inside a second private take folder and open it with the steps in cue 07. Use a separate empty editor for the first drawing shot. The opening and closing views are of the native drawing in Easy-Draw.

## Mouse and palette

- Hover over a menu heading, wait for the drop-down, move down within it and left-click the desired row. Wait for the page and cursor to settle between operations.
- The standard palette location in this plan uses a right-click at (435,211). The menu title and icons should be visible before selecting a tool. At that position the four relevant icons are **Rectangle** (419,125), **Rounded rectangle** (451,125), **Ellipse** (451,157) and **Text** (451,285).
- A shape drag is a left drag. When you release the button the thin outline can still follow the mouse. Right-click **at the drag endpoint** with the pointer stationary to confirm in place and return to selection. Selected shapes have handles. For a text block that same right-click enters the text editor instead. Its top bar reads `F1:Load Ascii`. Type the line, then right-click once to leave the text editor and check the rendered words.
- Go directly from a completed object to another right-click and choose its tool from the palette. A left-click on blank paper while a tool is still active can start a new object. If a box is following the pointer or an editor prompt is in the top bar, finish that operation before using the menus.

## Label on the sheet

The left column is the basket and the quantity. The right column is headed **FARM EGGS**, with the return reminder and the packing-date stamp box below. The large border is about 5 × 2½ inches at native page scale. The box for the stamp is about 2.57 × 0.51 inches, inside the border. Its interior is white. The lettering is uppercase, in four separate Swiss text blocks. The editor shows 2.26, and its program files and the supplied Supercharged release notes date this release to March 1988.

| Object | Drag from | Drag to |
| --- | --- | --- |
| Rounded trim border | (110,88) | (565,316) |
| Plain date box | (306,239) | (540,285) |
| Left egg, ellipse | (154,185) | (175,219) |
| Middle egg, ellipse | (199,169) | (222,208) |
| Right egg, ellipse | (244,185) | (265,219) |
| Rounded basket | (127,200) | (271,253) |
| `FARM EGGS` | (306,116) | (540,165) |
| `PLEASE RETURN CARTON` | (306,157) | (548,191) |
| `ONE DOZEN` | (145,269) | (257,298) |
| `PACKED ON` | (306,215) | (472,238) |

## Picture and narration cues

The times are starting points for an edit of about five minutes. Use the actual read lengths from `shared/voice/speak OUT.wav "TEXT"`. Keep each drag, keystroke and change of style with the corresponding words. The raw take can leave time for the Atari to redraw. Trim wait time between actions after checking that each intermediate state is legible.

| Cue | Start | Picture |
| --- | --- | --- |
| 01 | 0:00 | Start on the finished illustration and follow the words from basket to date box. Cut to the empty editor on the program introduction. |
| 02 | 0:30 | Hover **Page** (135,8), click **Display** in the **Grid** section (153,107) to hide the dots. Set **Text → 12** by hovering (350,8) and clicking (351,186) while the sheet is empty. Leave **Swiss** and **Normal** checked. Draw the rounded trim border, then the plain date box. Pause once on a floating outline before setting it in place. |
| 03 | 1:15 | With Text, make **PLEASE RETURN CARTON**, **ONE DOZEN** and **PACKED ON** as separate blocks in that order. Keep the text editor bar and lettering visible as the words appear. |
| 04 | 1:58 | Draw the fourth text block, type **FARM EGGS** and leave the text editor. While the handles are still on this block, choose **Text → 24** (400,170), then open **Text** again and choose **Bold** (359,43). Hold until the larger, heavier letters are visible. |
| 05 | 2:37 | Show the ellipse icon, then draw and confirm each egg. The ellipse drag starts at its center and ends at the lower-right point of its sizing box. Open Draw again for each egg. |
| 06 | 3:22 | Draw the basket over the lower ends of the three eggs. With the basket selected hover **Pattern** (460,8), choose **Styles** (460,27) and wait for all the swatches. Choose the weave at (326,141), third column, top row. Hold just long enough for the opaque weave to redraw. [Swatch panel](pattern-picker.png) |
| 07 | 4:02 | Use **File → Save**, then reopen it with **File → Load → REPLACE**. Follow the selector steps below. Show the file name long enough to read it. |
| 08 | 4:42 | Follow the date box and then the trim line with the pointer. Move the pointer away and hold the clean close crop of the reopened label for about three seconds at the end. |

### Save and reopen in cue 07

1. With the normal menu bar showing, press **F1** or hover **File** (87,8) and choose **Save** (96,74). The selector should show `C:\*.GEM`. On a first save type `EGGLABEL` into the active **Selection** field (roughly 292,118). Choose **OK** (219,360). Wait for `EGGLABEL.GEM` in the window title.
2. Hover **File** again and choose **Load** (105,26). Choose **REPLACE** (271,240). In a fresh C: root, `EGGLABEL.GEM` is below the `AUTO` and `GEMSYS` folders at (270,213). Click the filename once, then **OK** (219,360). Select by name if the directory has other files. Wait for the whole label to redraw.
3. Check the four text lines, three egg outlines, woven basket and two outline boxes. The editor can change the white fills of other figures when a saved label is reopened and the trim line width is changed. The rehearsal retains the original outline weight.

## Framing

Record the full 640 × 400 Atari image with the actual GEM pointer. Use the full image when using the menu bar or floating palette. For the completed label, a 496 × 279 crop from (90,72) fits the border and fills a 16:9 frame. In cue 02, a short **5 × 2½ in** caption beside the outline can keep the size legible. For the weave close-up, keep the eggs, the edge of the basket and the selected swatch visible across the cut. For the title and date, crop after picking the tools so viewers can follow the menu path. Render at 1920 × 1080, 30 fps, with crisp monochrome edges. Keep the Atari screen clear of host controls, desktop and paths.

## After the take

Keep the `EGGLABEL.GEM` saved during the take and a picture after the on-screen reopen for `programs/easy-draw-atari/new/testdata/`. This label uses editable vector and text objects and a built-in fill inside the GEM. The take produces one native drawing file. Use the description heading and paragraph for the film title and description. Stop the private Hatari and Xvfb by quitting Hatari through **F12 → Quit** after the take or interrupting the launcher in its own terminal.
