# Geometry and page controls

Tested in US-1.29 in ST High, on the default A4 page, with B: as writable storage. Coordinates in parentheses in the control tables are 640 × 400 screenshot pixels. Plain measurements in the fixture descriptions are drawing units.

## Exact points

With a drawing tool selected, move into the page and press **Tab**. In **X-coordinate?**, type X and press Return, wait for **Y-coordinate?**, type Y and press Return. The point is consumed by the active operation as if clicked. Wait for each prompt before typing. The display origin is the top left of the paper on the default setup. X increases to the right and Y increases down the page. A circle entered at (80,60) mm with its circumference point at (110,60) mm was centered on (80,60) with a radius of 30 mm. The ellipse tool used the same sequence for a center (80,60) mm and a point (115,80) mm giving horizontal and vertical radii of 35 and 20 mm. X and Y entry are shown in the X prompt and the Y prompt.

## Tool bar 1

Reading from left to right, the drawing tools in the upper row are Circle (140,355), Ellipse (175,355), Circular Arc (212,355), Elliptical Arc (248,355), Rectangle (283,355), Square (319,355), Vertical Parallel Lines (355,355), Horizontal Parallel Lines (390,355), Line (427,355), and Line Drawing (462,355). The lower row at y=385 uses the same X centers for Concentric Circles, Concentric Ellipses, Circle Segment, Ellipse Segment, Triangle, Horizontal Parallelogram, Vertical Parallelogram, Polygon, Rays, and Freehand Lines.

| Control | Checked operation |
| --- | --- |
| Circle | Select it, enter center and circumference point. Used Tab for each with exact coordinates above. See [CIRCLE](../testdata/geometry/CIRCLE.CAD). |
| Ellipse | Select it, enter center and point giving both radii. Radius point is a corner of the ellipse's bounding rectangle. See [ELLIPSE](../testdata/geometry/ELLIPSE.CAD). |
| Circular Arc | Enter the same first two points as Circle. Move the mouse horizontally to choose **Starting Pos** and click, then move horizontally again to choose **Ending Pos** and click. Watched the preview while choosing 142° and 339°. The finished arc went over the top of the center. Start, end, [reopened](../testdata/geometry/ARC.png). |
| Elliptical Arc | Same stages as Circular Arc, but the second point describes both radii as in Ellipse. Start, end, [reopened](../testdata/geometry/EARC.png). |
| Rectangle | Click the two opposite corners. Drew from (152,67) to (204,108). The corner passed to the tool is an actual vertex. Selected tool. |
| Square | Click the center, then move to size and click again. Clicked center at (252,91) and sized toward (266,106). Selected tool. |
| Vertical Parallel Lines | Click opposite corners, then enter the line count in **How many lines? (>0)**. A count of 4 drew the two edge lines and two evenly spaced interior lines. The manual says a spacing alert can offer correction if the requested lines overlap. Count prompt. |
| Horizontal Parallel Lines | Same corner-and-count operation horizontally. Chose (257,67) and (297,107), entered 4 and got four lines with equal spacing. Count prompt. |
| Line | Select it and enter two endpoints. Stage-one fixtures checked point-and-click entry, and [SOLID](../testdata/geometry/SOLID.CAD) used Tab at both endpoints. |
| Line Drawing | Click the first point and then each vertex. The test entered (148,66), (170,99), (186,68), and (208,95), giving three connected lines. Right-click stopped placing segments and kept all three. Completed chain. |
| Concentric Circles | Clicked center (351,92), then circumference points (363,92) and (374,92). Right-click finished the series and kept both circles. Result. |
| Concentric Ellipses | Same repeated construction with two radii per click. Clicked (448,92), (459,100), (473,107), then right-clicked. Both ellipses used the same center. Result. |
| Circle Segment | Clicked center, radius, start angle and end angle. The tool closed the circular arc with two straight edges to the center. Result. |
| Ellipse Segment | Same as Circle Segment, with the second point sizing both ellipse radii. The tool closed the elliptical arc with two straight edges to the center. Result. |
| Triangle | In US-1.29, clicked the first two corners and observed the third point following the cursor, with a sketch of all three sides and three lengths in the readout. Clicking the final corner committed it. The test used (147,157), (185,183), (151,200). The printed manual compresses this into a two-click description. |
| Horizontal Parallelogram | Click both ends of the horizontal base, then click the offset corner to complete the two slanted ends. The test used (309,113), (340,113), (350,78). Selected tool. |
| Vertical Parallelogram | The first pair defines the vertical base, and the third point controls the angled sides. Used (400,76), (400,111), (431,121). Selected tool. |
| Polygon | Clicked the center and a point giving the bounding ellipse. Then moved horizontally to set its rotation and clicked. In **How many corners? (>0)**, entered 6 and pressed Return. The manual describes the stored outline as separate side lines and notes that more than 30 sides looks like an ellipse. Count prompt. |
| Rays | Click the center and a point defining the bounding ellipse. In **How many rays? (>0)**, entered 7 and pressed Return. Seven rays were drawn around a common center. Count prompt. |
| Freehand Lines | Press and hold the left mouse button while moving the cursor, then release. A short jagged trace followed the mouse path at the bottom of the sheet. Trace. |

See the original printed manual pp. 4-15 to 4-32 for the names and extended geometry workflows. Tool positions above are from the running program. [Abacus manual scan](https://www.atarimania.com/st/files/beckercad_us_1_29_abacus_software_manual.pdf)

## Shared tools

The [TEXT tool and its settings](settings.md) are in a separate set of tests.

- The arrow at (585,355) selected a line on a click over the stroke and showed endpoint handles and a midpoint. Its readout reported a 50 mm line at 0° with the 0.35 mm pen. Opened **Line defaults** with Ctrl+L, set the second line pattern, closed the dialog, selected the line, pressed **L** and clicked empty space to deselect. The selected object changed style in place. Before and after. The saved [DASH](../testdata/geometry/DASH.CAD) differs from [SOLID](../testdata/geometry/SOLID.CAD) in one byte.
- The grid icon at (514,385) toggled the visible dot grid, and the icon inverted when active. At the default settings the spacing is 10 mm. The manual says the grid also snaps drawing input to its spacing, even when very dense settings prevent the grid from being drawn. Visible grid.
- The bottom row of single arrows undid and restored the most recent freehand stroke segment. Holding the double arrow at the top left for about 0.4 s hid most of a sheet of geometry, and the opposing double arrow restored the strokes. The narrow blank strips flanking the arrows hid the entire sheet (left at x=11) and restored it (right at x=114). Both actions were tested without leaving the drawing. One segment hidden, restored, sheet hidden, sheet restored.
- Clicked **ZOOM** at (585,385), then clicked two page points (123,51) and (400,203). The zoomed window had horizontal and vertical scrollbars. The bottom-right outlined-box icon reverted to the preceding whole-page view. **1:1** also opened a large scrollable view. The top-left close box on the zoomed window returned to the normal page. Zoom, previous zoom, 1:1, closed zoom.
- Rapid clicks from mid-page directly to toolbar tiles sometimes stayed in the previous operation. Crossing into the gray right gutter first, approaching the toolbar from its right side, waiting for the arrow and clicking was more reliable. An incomplete multi-point operation can also require the right mouse button or Clr/Home before selecting the next tool.
- The rightmost dotted rectangle opened **Which objects do you want to use the editing functions on?** with **Active**, **Visible**, and **Group**. Selecting **Active**, then clicking (135,59) and (214,108) around the connected chain on MORE, gave **The range contains 3 objects!** in the title area. The trash can prompted **Do you really want to delete the marked range?**. Range choice, count, confirmation. See also [Range and Work](range-work.md).
- **Yes** deleted the three marked strokes. The right blank restore strip left them deleted, unlike objects temporarily removed by the left arrow controls. After Yes, after Restore all.
- Clicking a circle rim with the arrow selected the nine conic handles in a square pattern, with the center handle at the circle's center. This screen showed the two radii, both 16.2 mm. The manual describes moving or copying from the center, and resizing from side and corner handles. Selected circle.

## Keyboard

- Entering X and Y points with **Tab** was checked with both endpoints of SOLID and both points of CIRCLE and ELLIPSE.
- In drawing mode, **Right** moved the crosshair and changed the readout. **Shift+Right** also moved it. The multiplier described by the manual was inconclusive in this test with a rotated current cursor direction. Before, Right, Shift+Right.
- In the same drawing mode **Escape** rebased the cursor's readout to X=0 and Y=0. **Shift+Escape** restored the page-relative origin and the same crosshair then read approximately X=92.7 and Y=68.8 mm. Escape, Shift+Escape. The US-1.29 disk README describes these as returning to the original position or moving to the upper-left corner. Use the two readouts to check which reference applies.
- **Space** and **Shift+Space** each moved the crosshair to a line or conic point in the test. The manual identifies the former as snapping to the next point and the latter as snapping to the next endpoint. Space, Shift+Space.
- After placing the first point of a line, hold Shift and press **Tab**. The **Length of line?** prompt accepted 50, and **Angle of line?** accepted 0. Two Returns produced a horizontal line 50 mm long. Before the first point, Tab still gives X/Y input. Length, angle, result.
- The US-1.29 release README assigns the top-row **0–4** to Hairline, 0.25, 0.35, 0.50 and 0.70 mm. In drawing mode, **0**, **4**, then **2** changed the page title to Hairline, 0.70 and 0.35 mm. Hairline, 0.70 mm.
- The same README assigns numeric keypad digits to the line patterns. The emulated keypad Down event left the solid pattern selected in this test. Choosing the pattern directly in **Line defaults** worked for DASH.CAD. Line defaults after the keypad event.
- **F5** opened **Cursor movement angle?** and accepted 0. **F6** redrew the test page. The manual lists **Clr/Home** for cancelling an active function. See [Range and Work](range-work.md) for the macro keys. Cursor movement angle.

## System and program information

F7 in US-1.29 opened **System-Information** on MORE. It showed 297 × 210 mm, 24 objects in use and 32,476 free, 0 objects in copy memory and 5,000 free, current scale mm, drawing scale 1:1, Font 1 STANDARD, Font 2 unused, and zoom factor 1:2.071. Close the top-left box. System-Information.

Hovering over the Atari logo opened a desk menu with **BECKERcad Info…**. The item opened **Program info** showing US-1.29 and Jürgen Meyer. Desk menu, version and author.
