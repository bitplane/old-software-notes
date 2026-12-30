# BeckerCAD ST exploration checklist

Checked items have a running-program observation below. Unchecked items were seen in the editor menus, read in the Abacus manual, or found on the disks as stated. Menu order and spelling come from US-1.29 in ST High. The manual's chapter 4 starts at PDF page 126. Its command descriptions sometimes use names different from the live menus.

## A. Files, startup, export and output

The [File menu](screens/menu-file.png) is in the order below. Setup, prompts, tests and format details are in [files-output.md](files-output.md).

- [x] Start US-1.29 and 1.2 in ST High. Both reached `NEW.CAD`, Layer 1, Pen 0.35 mm. Reproducible launch and input scripts are in [how-to.md](how-to.md).
- [x] **BECKERcad Info...** in the [Atari desk menu](screens/menu-desk.png) shows author, publisher and version. [Program info](screens/output/desk-info.png).
- [x] **New drawing** (Ctrl+N). “New drawing? The old drawing will be deleted!” Return chose default No. Yes cleared a disposable drawing and showed NEW.CAD. [Dialog](screens/output/new-dialog.png).
- [x] **Open** (Ctrl+;). Both versions reopened their own drawings from B: after a cold launch. 1.2 displayed the US-1.29 [diagonal](../testdata/outputs/OUTLINE-CAD.png), and US-1.29 displayed the 1.2 [horizontal line](screens/output/cross-12-into-129.png). An occupied drawing triggered the [discard confirmation](screens/output/open-from-loaded.png).
- [x] **Save** (Ctrl+S). In NEW.CAD the [name question](screens/output/save-first.png) offers Yes or No. No opens the selector. For a named file Save overwrites and produces a `.BAK`, verified in the [selector](screens/output/rename-picker.png) and on B: after exit.
- [x] **Save as…**. Both versions wrote a 194-byte native drawing to a 720 KB FAT12 floppy on B:. In 1.2 an unqualified name produced a file with no extension. [1.29 selector](screens/save-selector-129.png), [1.2 selector](screens/save-selector-12.png). US-1.29 saving to Hatari GEMDOS C: raised “Insufficient memory available on the selected disk to save the graphic data!”
- [x] **Save picture**. Select two screen corners, then use the [`*.PIC` selector](screens/output/picture-selector.png). US-1.29 produced [32,000 raw monochrome bytes](../testdata/outputs/OUTLINE.PIC) and a [full-screen write preview](screens/output/picture-done.png). Host reread confirmed 640 × 400.
- [x] **Plot** (Ctrl+P). 1.2 wrote [HP-GL](../testdata/outputs/HPGL.PLF) and [Epson HI-80](../testdata/outputs/EPSON.PLF) using File/Trimmed, with `.PLF` auto-named next to the source. PS.PLT gave [“Plotting error!”](screens/output/12-plot-ps.png) and one [68000 error dialog](screens/output/12-change-cad.png). US-1.29 displayed “Plotting error!” with each bundled driver.
- [x] **Delete file**. Choosing the disposable SCRATCH.CAD in the [selector](screens/output/delete-picker.png) and pressing Return immediately deleted it in US-1.29.
- [x] **Rename file**. Selecting OUTBOX.CAD in the selector and entering SCRATCH.CAD in [“New filename?”](screens/output/rename-dialog.png) changed its FAT name.
- [x] **Quit**. The [“End program?” confirmation](screens/output/quit.png) warns that saving is manual. Yes returned to the [GEM desktop](screens/output/desktop.png).
- [x] **ITEM SELECTOR**. Drive, filename, Selection field, Escape, explicit extension, Return, Cancel, and a typed Directory path and wildcard worked. Double-click opened `PLATE.CAD` on the guide retest. Parent box and scrolling remain open. [Driver list](screens/output/driverdir.png) and [double-click test](guide-verification.md#measured-plate-tutorial-and-item-selector).
- [x] **BC_OUT.PRG** and GDOS. Tested floppy and GEMDOS starts, Information, CAD Open, Overview, Form length, printer prompts and Metafile. On writable A: the supplied GDOS FX-80 driver wrote a [parallel print stream](../testdata/outputs/FX-PRINT.PRN), and Form length wrote [B_OUTPUT.PAR](../testdata/outputs/B_OUTPUT.PAR). On writable mapped C: the bundled device 31 driver wrote [GEMFILE.GEM](../testdata/outputs/GEMFILE.GEM) after adjusting its filename termination on a private copy. Exact setup, test status for print modes and reopened previews are in [files-output.md](files-output.md).
- [x] **Display modes**. US-1.29 rejected [ST Low](screens/output/stlow.png). [ST Medium](screens/output/stmedium-opened.png) starts with RGB and Hatari's `--tos-res med` and opened LINE12.CAD. ST High runs both releases. The numeric keypad Enter color timing toggle is described in the disk READMEs.

## B. Geometry and common controls

See [geometry and page controls](geometry.md) for the continued hands-on checks, exact coordinate entry, fixture outcomes and remaining items.

The first toolbar is visible in both [drawing screenshots](../testdata/README.md). Both toolbars share the left and right controls. Grouped here by icon position, reading left to right, with names from the publisher's manual.

### Icon bar 1

| Row | Checklist |
| --- | --- |
| Upper | ☑ Circle, ☑ Ellipse, ☑ Circular Arc, ☑ Elliptical Arc, ☑ Rectangle, ☑ Square, ☑ Vertical Parallel Lines, ☑ Horizontal Parallel Lines, ☑ Line, ☑ Line Drawing (connected) |
| Lower | ☑ Concentric Circles, ☑ Concentric Ellipses, ☑ Circle Segment, ☑ Ellipse Segment, ☑ Triangle, ☑ Horizontal Parallelogram, ☑ Vertical Parallelogram, ☑ Polygon, ☑ Rays, ☑ Freehand Lines |

The Line icon in the top row at (428, 353) inverted when selected. The crosshair appeared on entering the page. Clicked once to start, moved to the other point while the length and angle updated, and clicked once to finish. US-1.29 displayed X=57.6, Y=40.7 mm at the first point and X=177, Y=121.5 mm, L=144.2 mm, a=325.9° at the second. 1.2 displayed 152.4 mm for the horizontal cut. Each retained one line after opening from disk. See [LINE129](../testdata/LINE129.png) and [LINE12](../testdata/LINE12.png).

### Shared icon areas and page controls

- [x] Select **1** / **2**. Started on 1, clicked 2 in US-1.29 and the advanced tool icons appeared. [Icon bar 2](screens/toolbar-2.png).
- [x] Single and double left/right arrows and blank fields. Single arrows stepped through a freehand trace. Double arrows stepped repeatedly while held. The narrow blank fields hid and restored the entire sheet. [Evidence](geometry.md#shared-tools). Persistence across saves is open.
- [x] **TEXT**. Placed original 10 mm vector lettering, used Return for a second line, Backspace to remove a character and Escape to leave entry. [Text tool and defaults](settings.md#text).
- [x] Trash can. Marked three strokes, confirmed deletion, and tried Restore All. The strokes stayed deleted. [Evidence](geometry.md#shared-tools).
- [x] Arrow. Selected line and conic handles and applied line defaults to an existing line with L. [Evidence](geometry.md#shared-tools). The manual describes right-button duplicate, Backspace deletion and mode-specific handling of other objects.
- [x] Range marking frame. Saw Active, Visible, Group, and an Active range of three objects. [Evidence](geometry.md#shared-tools) and [Range tests](range-work.md). Right-button edge cases are open.
- [x] Drawing grid toggle, **1:1**, **ZOOM**, previous zoom and page close box. These were exercised in US-1.29. [Evidence](geometry.md#shared-tools). The grid's snap behavior is specified by the manual.
- [x] Drawing keyboard. Checked Tab, arrows, Space and Shift+Space, Escape and Shift+Escape, Shift+Tab line length and angle, main keys 0/2/4 for width, F5 cursor-key angle and F6 redraw. [Evidence](geometry.md#keyboard). For the macro keys see [Range and Work](range-work.md).
- [x] **F7** in 1.2 opened **System-Information** on LINE12.CAD: drawing size 297×210 mm, one used object, 32,499 free objects, zero copy-memory objects and 5,000 free, current scale mm, drawing scale 1:1, Font 1 STANDARD, Font 2 unused and zoom factor 1:2.071. [1.2 dialog](screens/system-12.png) and [US-1.29 dialog](screens/geometry/system-129.png) with 24 used objects and 32,476 free on MORE.

## C. Advanced toolbar and layers

See [the advanced drawing and layer checks](advanced.md) for command-by-command results, screenshots and open checks, and [the native fixture pairs](../testdata/advanced/README.md) for saved and reopened evidence.

[Icon bar 2](screens/toolbar-2.png), left to right by row. Names from the publisher's manual.

| Row | Checklist |
| --- | --- |
| Upper | ☑ Plumb Line, ☑ Trim First Line, ☑ Trim Both Lines, ☑ Break Line, ☑ Rounding Corners, ☑ Create Chamfer, ☑ Pull Lines, ☑ Pull Corners, ☑ Change Line Length, ☑ Angle |
| Lower | ☑ Three-Point Circle, ☑ Three-Point Arc, ☑ Concentric Circle/Arc (circle tested), ☑ Tangent between Point and Circle, ☑ Tangents between Two Circles, ☑ Break Open Circle/Arc (circle tested), ☑ Trim Line at Circle ([guide retest](guide-verification.md#trim-line-at-circle)), ☑ Draw Ellipse from Rectangle, ☑ Ellipse Within a Rectangle, ☑ Crosshatch |

[Layers menu](screens/menu-layers.png). Inspect layer names, current/active/inactive/visible behavior, flags, persistence and which layers the different mark/measurement/export operations see.

- [x] **Overview** (Ctrl+[), including the US-1.29 point-pattern active-layer marker.
- [x] **Add**. Automatically assigns the next number and makes it current.
- [x] **On**. Makes a numbered layer current without hiding the previous current layer.
- [x] **Remove**. Enter a number and confirm “Are you sure?” on the disposable loaded drawing to remove its objects.
- [x] **Activate**. Shows a specified layer with the working layer still current.
- [x] **Deactivate**. Hides a specified layer. The current layer produces an alert.
- [x] **All off**. Hides the other layers and leaves the current layer visible. The visibility change was reset on reopening.
- [x] **All on**. Restores the hidden layers to the display.

## D. Range, symbols and Work

[Range menu](screens/menu-range.png). Most transformations were disabled until a range is selected. [Range and Work observations](range-work.md) include the procedures, screenshots, saved artifacts and remaining checks.

- [x] **Load symbol** (Ctrl+F1). Loaded `WTRI.SYM` from B:, observed the ghost, and placed it by the upper-left bounding-box corner.
- [x] **Save symbol** (Ctrl+F2). Saved the selected original triangle as `WTRI.SYM`; the selector asked for a name and no separate insertion point.
- [x] **Cut** (Ctrl+F3). Copied to F1 at the Function keys prompt, preserving the original.
- [x] **Paste** (Ctrl+F4). Pressed F1 at the prompt, then placed the floating copy by mouse.
- [x] **Copy**, **Move**. Both floated the marked geometry. Copy kept the source and Move replaced it with the placed range.
- [x] **Turn** (Ctrl+D), **Rotate** (Ctrl+R), **Mirror (X-axis)** (Ctrl+V). Turned by 30°, made two copies at 30° steps from a picked pivot, and mirrored with a horizontal guide.
- [x] **Shape** and **Mirror (Y-axis)** (Ctrl+H). Reduced a triangle proportionally using the dotted preview and mirrored it across a vertical guide.
- [x] **Fix** (Ctrl+F). Protected the marked triangle against range edits; **Delete fix** offered Yes/No to remove protection.
- [x] **Delete fix** and **Change lines** are visible in the Range menu once a range has been defined. Delete fix prompted for confirmation, and Change lines asked whether to apply the current defaults to the range.

[Work menu](screens/menu-work.png).

- [x] **Group** (Ctrl+G). Grouped three triangle lines; CAD bytes change in three group IDs. Group selection chose all three.
- [x] **Ungroup element**. Picked one side of the cold-reopened triangle, then selected the other side in Group mode. The visible geometry stayed in place and the group contained two objects. Nested groups were not tested.
- [x] **New library** (Ctrl+B). Created `WLIB.LIB` on the private current drive C:.
- [x] **Interpreter** (Ctrl+I). Entered, saved, reopened and ran an original four-line macro. Checked Find, Link, Free, Help, New and Exit, and assigned and ran the file from the main CAD screen.
- [x] **Parts list**. **Save**, **Delete**, **Cancel** offered. Saved the original ASCII `WTRI.PRT` with `WTRI.SYM 1`.
- [x] **Load fonts** (Ctrl+Z); **Display fonts** (Ctrl+Y). Loaded WGLYPH into Font 1, checked F7 and the preview grid. Font 2 and font path persistence remain open.
- [x] **VF_EDIT.PRG**. Drew and assigned a fresh glyph, saved `WGLYPH.FNT`, then reopened it after a cold launch. Tested vertical/horizontal mirror, Undo, Grid and Quit; remaining details are in the [font notes](range-work.md#font-editor).

## E. Measurement and drawing settings

[Measure menu](screens/menu-measure.png). [Settings results](settings.md) records the procedure, values, screenshots and untested variants for the options below. [Original fixture drawings](../testdata/settings/README.md) survived a full emulator restart.

- [x] **Manual**; **Auto** (Ctrl+X); **Diameter** (Ctrl+O); **Radius** (Ctrl+Q); **Special**; **Angle** (Ctrl+W). Drew and read all six types, including both Auto offsets.
- [x] **Parameters** (Ctrl+M). Scale 1:1 → 1:2 survived cold reopen. Unit, Precision, all eight units, both Inches/Feet display modes and all three end marks inspected on the dialog.

[Parameters menu](screens/menu-parameters.png).

- [x] **Page format**. Tested preset A3 Portrait as 297×420 mm. The dialog controls sheet size and orientation.
- [x] **Utilities** (Ctrl+A). Toggled rulers and display inversion, changed Grid to 20 mm and Curve to 15 mm.
- [x] **Screen setup**. Hid and restored measurements and text. All available toggles are listed in the settings notes.
- [x] **Lines** (Ctrl+L). Inspected the eight pattern samples and five pen widths, and changed style and width in running program.
- [x] **Crosshatch**. Changed vertical 5 mm to diagonal grid 7 mm. Applied default pattern separately in group C.
- [x] **Text** (Ctrl+T). Used Font 1, Normal, 10.0 mm and listed all dialog choices.
- [x] **Load**, **Save**. Wrote BCAD.PAR beside the executable and verified both automatic startup load and manual Load.

## Edition and private reference index

- The corresponding 1.2 and US-1.29 disk sets have different `BCAD.PRG` binaries and system readmes. Both fixture files declare the native header `"BCAD V1.2"`. The auxiliary programs and their described GDOS files are shared.
- Abacus printed manual `reference/manual.pdf` in the work folder. Example operation chapters are PDF 45–126, toolbar and menus are approximately PDF 127–216, macro instructions follow, and keyboard layouts are near the end. `reference/manual-search.txt` has numbered page markers for locating matching scan pages.
- The auxiliary `README2.DOC` and each version's system `README` are in `extracted/` under the job folder. See [how-to.md](how-to.md) for re-extraction.
