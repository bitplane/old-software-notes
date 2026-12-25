# MTcad `.dra` and `.par`: our drawings against the format page

Compared with `formats/m/mtcad-drawing.md`. All from MTcad 2.22, version byte 5. "Checked" means seen in a drawing of ours whose contents we typed in.

## Checked, and the page is right

- The header, the four combinations of blocks, and the record starts. Files of ours have the second byte 2 (small picture) and 3 (picture and layer names).
- Records of 27 bytes: lines, circles, arcs, texts, copies, linked drawings, linked text files.
- Arcs run anticlockwise from start to end, in millionths of a degree, whatever order they were clicked in. An arc from 90 degrees round to 0 is stored as start 90000000, end 0. A full circle is 0 to 360000000.
- The order of the nine base points of a text, 0 to 8.
- Line types 0 to 4: solid, dotted, dashed, chain, chain with two dots.
- Dimensions, hatching, ellipses, curves, arrows, break lines, leaders, balloons, doors and double lines are plain lines, circles and texts. A dimension's number is a plain text. Only the shared group number holds a dimension together, and nothing marks the group as a dimension.
- The coordinates are the real size. The scale only sits in the header: the same drawing at 1:100 and 1:50 has the same records.
- Text is Shift JIS, up to 13 codes in a record.

## Wrong on the page

- **Offset 111, 32 bytes.** The page says a set bit means that points can be picked. A set bit means that points on the layer can **not** be picked. It is the same way round as the locked bits. In a new drawing all are 0, and all can be picked.
- **"Text that runs downwards" (bit 4).** The bit turns each letter 90 degrees to the left. The text still runs along its angle. At angle 0 it runs to the right with its letters lying down. Normal upright Japanese writing is this bit with an angle of 270 degrees. The maker's own plan uses it that way.

## New

- **Unit byte (163): 0 mm, 1 cm, 3 m.** It's a power of ten. No 2 was seen.
- **Precision byte (164): 0 to 4, for 1, 0.1, 0.01, 0.001 and 0.0001** of the unit. So one step of the coordinates is `10 ** (unit - precision)` mm.
- **Scale (159): negative for enlargements.** 2:1 is stored as -2. 1:1 is 1 and 1:100 is 100.
- **Colours:** 1 blue, 2 green, 3 cyan, 4 red, 5 magenta, 6 yellow, 7 white. 8 to 15 are set by the user in the program and all show as cyan until then. They aren't in the drawing.
- **A point is a circle with radius 0.**
- **How a linked drawing holds its scale.** It's part of the name: `s100,1.5,0.5` is `s100.dra`, 1.5 times as wide and 0.5 times as high. Without the numbers it's 1. This answers the page's open question.
- **The program can also fit the scale.** The linking box has a tick 縮尺調整 (fit the scale). While it's on, a link is also drawn (scale of the parent) / (scale of the linked drawing) times as large, so a 1:50 drawing in a 1:100 one doubles. **The tick isn't in the file.** It belongs to the running program, and is on at every start. With it off, the same file showed the same link at its single size. The width, height and box in the record were written with the tick as it was when the link was placed. A reader should fit the scale, as the program does after a start. Fitting together with a typed scale wasn't tried.
- **Where a linked drawing goes.** The program takes the two numbers at offsets 9 and 13 of the first record as an offset. A point p lands at `(x, y) - (the two numbers) + turned(scaled(p))`. The numbers aren't turned or scaled by the link's own scale. A circle takes the x scale only. Checked in two ways:
  - In our three links the numbers were the lowest x and y of the linked drawing. Then we added a line to `s100.dra` that made its lowest point 0,0. Both links to it stayed where they were, and the new line stuck out to the left. **So the program uses the stored numbers, and doesn't work the lowest point out again.**
  - In many of the maker's files they aren't the lowest point, but look like letter sizes: 200 and 1100 in `ROOM3.DRA`. MTcad 2.22 takes them off all the same. The two plotters there come out where the sum says, one of them partly outside the wall. If they were left out, or replaced by the plotter's real lowest point 0,0, they'd be 200 to the right and 1100 higher.
- Those two numbers are the lowest x and y in our links, not in all files. **A reader that wants the program's picture has to use the stored numbers.** One that works the lowest point out from the linked drawing gives what the maker probably meant *(a guess)*, but not what 2.22 shows.
- **A link held at another base point.** The object's own width and height (second record) then count too. Take the base point's place in a box of that size whose left bottom is 0,0: left top is 0, height; the middle is half of each. Then `p` lands at `(x, y) - (the two numbers) - turned(base point's place) + turned(scaled(p))`. The base point's place is turned with the link, the two numbers aren't. The stored sizes already hold the link's scale. Checked on screen in 2.22:
  - `links-base.dra` holds `s100` at the left top and at the middle, each at 0 and at 30 degrees. All four were within a pixel or so (one pixel is 32 units).
  - Two of the maker's room plans have a link held at the left top, one at 0 and one at 90 degrees. Both fit too, to a pixel (12 and 20 units).
  - After `s100.dra` had been changed so that its box grew, the links in a copy of `links-base.dra` hadn't moved. So the stored width and height are used, like the two numbers.
  - Only left bottom, left top and middle were tried. A typed scale together with another base point wasn't.
- **A linked picture** (kind 4) has x and y at the left bottom, both sizes of the first record 0, and the size on the drawing as width and height of the whole object. The text is the file name with its ending, `flag.bmp`. It keeps the picture's proportions if asked to.
- **Names of linked files had no folder**, for drawings, text files and pictures from the drawing's own folder. By the manual others have the full path (not tried). The program looks for the picture in the folder that was used last, and not where the drawing is. After a file had been saved elsewhere, it wasn't found until the drawing was opened a second time.
- **A linked text file** has the name with its ending. Its base point was 2, left top. Width and height of the whole object are the box that was drawn for it.
- **Layer 255 holds helper lines.** Every ellipse and free curve writes the lines through its corner points there, white and dotted, in the same group as the curve. The program then turns layer 255 off in the header. A reader that ignores the bits at offset 47 shows them. They're also useful: the first two lines of an ellipse are its real axes, and the lines of a curve are its real corner points. Users can draw on 255 too, and show it, so it isn't safe to throw the layer away.
- **The 32 bytes after the layer names say which layer groups are switched on, one byte for each group.** With the first two on they were 01 01. When the list of layer groups is closed with OK, the shown layers become those of the groups that are on.
- Layer groups are counted from 1 on the screen, and from 0 in the file.
- **Width and height of the whole object are 0 in a plain text.** Only copies, links and pictures have them.
- **Scraps.** The last number of a line, the end of the second record of a text, and unused codes of a text aren't cleared. They hold parts of older objects. The number of lines is a scrap in copies.
- **A copy's colour** was 3, whatever the current colour was, and giving it another did nothing. It shows the colours of the original. Its layer is its own.
- **The width of letters depends on a setting.** 全角=半角幅 makes Latin letters as wide as Japanese ones. We found no field for it in the file.
- A copy that was turned has its angle in the first record, 30000000 for 30 degrees. Several copies placed at once share a new group. The distances are as on the page. A copy turns round the lower left corner of the original group.
- **A copy holds no shapes.** It's the group's number, its first record, the distance, the angle and the size of the box. All tests below started from `copies.dra`.
  - **Which shapes it shows:** the records of the group from its first one on, up to the first record that isn't in the group. In `copies-changed` the original's two changed lines had gone to the end of the file, in the right group. The program left them out of all eight copies, on the screen and in the DXF, also after a restart.
  - **The number of the first record can be wrong.** After 実体更新 and saving, `copies-updated` had 34 there, in a file of 32 records. The original really began at 28. The program showed all copies right, so it looks for the group when it opens a file. In a trial file of the same kind (32 instead of 28), opening and saving once more put the right number in. So a reader should go by the group, and take the first record with that number.
  - 実体更新 writes the original together at the end again, and gives every copy of it the new first record and height. The turned copy follows like the others.
  - Without the original, the copies stay in the file unchanged, and nothing is shown. Their first record, 4, is another object by then, one of the copies, and the program doesn't show that either. So the group has to match.
  - A copy can be moved by itself. Its x, y and distance change, and nothing else. The circle in a copy couldn't be picked to change it.
- **A linked drawing is read when the drawing that links it is opened.** A change to `s100.dra` showed in `links.dra`. Without `s100.dra` there was no message box. A crossed red box stood there, with x, y as its corner and the stored width and height, and over it ﾘﾝｸﾃｷｽﾄ(c:\...\s100.dra)がみつからない ("can't be found"). So the box can be drawn without the file.
- A `.par` has its coordinates counted from the base point that was given when it was saved, so that point is 0,0. Its header is the drawing's.
- The group number for new objects in the header is the last one used. Free numbers can be skipped.
- The comment was empty in all our drawings, and no command to write one was found.

## Export

- **DXF** has the real sizes in the drawing's unit: metres in a metre drawing. LINE, CIRCLE, ARC, POINT and TEXT, with a colour number, the line type by name, and the layer by number. Copies and linked drawings are written out as single lines. Layer names, groups and hidden layers aren't there. Linked texts and pictures aren't either. Drawings shown as an overlay **are** written into the DXF as if they were part of the drawing.
- Colours 1 to 7 become 5, 3, 4, 1, 6, 2, 7, and 8 to 15 stay.
- **A turned link is exported wrong.** It comes out scaled but not turned, 0.05 degrees instead of 30. The angle seems to be cut to 16 bits: 30000000 is 50048 more than a multiple of 65536, and 0.050048 is what the DXF has. With another base point, the base point's place is still turned by the full angle in the DXF, and only the contents aren't. So the DXF of `links-base.dra` has the two turned links in a place where the screen doesn't show them.
- Texts in DXF have the left bottom as their base point, moved there by the program. The space between letters is lost, and vertical text becomes single letters.
- Read back in, our own text DXF kept places, sizes, angles and colours. A layer called 1 became layer 0 with the name "1".
- **HP-GL** (`.plw`) has 0.025 mm steps on paper, with the scale worked in, and pen 1 for all colours as delivered. Every letter is one `LB`.

## Guesses and open

- Whether an overlay ever scales. The manual says no, and all of ours were 1:100.
- What a part placed with a scale looks like. It's written out as single objects in one group, so nothing special should be left.
- Text sizes "as printed" (a setting) weren't tried.
- No file of version 4 was made or seen.
