# Home Plan Pro drawing: additions

Goes with the notes on the format in `format.md`.

## What had no drawing before (list made first)

Open questions of the format notes:
- kind 11 never seen. Not yet drawn: contiguous lines, dimensions, curves; dimension between two parallel walls; column of text
- constant fields at 22 and 33 of each object; the 1 at 74 of the header
- figure pages between 9 and 18
- header 58 seen at two zooms only

Kinds of object and edits without a drawing:
- flipped, moved, resized, deleted, reordered objects
- a divided wall
- circle, ellipse, rectangle, wall, dimension typed through Auto Draw
- column of text

Settings without a drawing:
- line colour and line style on anything but lines
- wall thickness and framing as pairs that differ in one thing; wall colours
- window thickness, door opening angle
- the same plan at two zooms; a metric/inch pair

## Figure pages, settled (testdata `pages.pln`, i32 at 58 of kind 14)

| Tab | Buttons, top to bottom: page number |
|---|---|
| Pre-Drawn Figures | Furniture 1, Kitchen 2, Cabinets 3, Bath 4, Euro Bath 5, Office 7, Yard & Garden 6, Utilities 8 |
| Pre-drawn Symbols | Plumbing 9, Electrical 10, Indust. Elect 11, Heat / AC 12, Alarm #1 13, Alarm #2 14, Fire Alarm 15, Misc. Symbols 16, Rise / Run 17, Theater Lights 27 |
| Windows and Doors | Windows #1 18, #2 19, #3 20, mm Windows 1 21, 2 22, 3 23, Italian Wind 24, Doors 26, Bifold Elevations 28, Cafe Elevations 30, Closet Plan View 29 |

The number at 62 was 0 for the first cell of every page. 25 belongs to no button.

## Settled by the pairs in `new/testdata`

Offsets are within the 323-byte record. `tools/readpln.py` (`python3 -I tools/readpln.py FILE.pln ...`) reads the header, records and points after `format.md` and these additions. It reads all 41 drawings. All were opened again in the program and compared with what was drawn.

- **Contiguous lines, dimensions, curves and wall-to-wall dimensions add no new kind.** They write kinds 0, 1, 35 and 1. Kind 11 is still unseen.
- **Record order is drawing order.** Delete removes the record (`threedel`). Bring to Front moves it to the end (`threeord`). Move changes only 1 to 16 (`threemov`).
- **Flip** changes only the points from 58 on (door: x of each at 58, 66, 74 when horizontal, y at 62, 70, 78 when vertical). x1, y1, x2, y2 stay. So x1, y1 of a door is not always its hinge: the hinge is x1 + point 0. Flipped arcs came out 30/32 inch off in x (`arcfh`). Text is not changed by a flip.
- **Line style** on a group: width at 17 (thick 5), style at 21 (dashes 1). The wall takes them too. Text takes neither.
- **Colour** on a group: lines, rectangle, ellipse, arc, door, dimension at 25. Window: 25 too, which was 00 00 80 (navy) before. **Wall: at 49 (its fill), not 25.** Text: at 82.
- **Text column** (`column1`) only rewrites x1, y1, x2, y2.
- **Walls.** 98 = whole inches, 102 = thickness in 1/32 inch: 6 -> 6, 192; 8 -> 8, 256; 6 16/32 -> 6, 208. 90 spacing (16, 24), 94 framing thickness (2, 4). Outline colour at 25 (`wallout`), fill at 49 (`wallfill`). The centre-line setting is not stored (`wallctr` = `wall6`).
- A line converted to a wall has **negative** thickness: 98 = -6, 102 = -192, far corners at y -6144 (32 x 192) (`threewal`).
- **A divided wall** is two kind-10 records. In both, the last two of the 4 corners have y = 0, as in walled rectangles: the thickness is only at 98 and 102.
- **Header 58** follows the zoom: 32, 64, 1 (`zoom1` to `zoom3`). Changing the zoom moved the drawing to ruler 0, which is at 24 x (header 58) units: 1536, then 24.
- Header 74 was 1 and object bytes 22 and 33 were 4 and 1 in everything here. Still open.

- **Window thickness has no field.** `window4` against `window8` differs only in the y of the 8 points (i32 at 62, 70, ... 118, counted from y1). Pane: half the thickness to each side (4 in: 98 to 102; 8 in: 96 to 104). Outer box: 5 times that (90 to 110; 80 to 120). A reader gets the thickness from points 1 and 2.
- **Door opening angle has no field.** `door0` (90 degrees) against `door45` differs only in point 2, the end of the open door: i32 at 74 (x) and 78 (y). 90: 0, 36 inches from the hinge. 45: 815, 815 units, 25.47 inches each.
- **Text after "Create a Column"** (`column1`): x1,y1 are the new places. x2,y2 of the 2nd and 3rd text are not x1 + width and y1 - height any more: they look like the old box moved as far as the whole column was. Don't trust them.
- **Fast text** clicked at y 100 is stored with y1 = 75 (24 point Arial).
- **Bezier handles** (`contbez`): clicked at 120,60 180,140, stored as 150,75 150,125 (and the same for the second curve). The program draws what is stored. Why they differ is open.

## Not done

- No drawing of: converting a plan to metric (F9 gave no result we could confirm), a new metric/inch pair, column text with double space, resize and turn of single objects, typed sizes for circle, ellipse, rectangle.
- `wallctr` and `walldiv0` are byte for byte like `wall6`, but for the header's date.
- The DXF, EMF and BMP exports were made and their files are there. Their contents were not compared with the records (only the AutoCAD version word of the r14 files was checked).
