# mCAD 1.2.5 format: additions (29 Dec 2026)

These add to [../format.md](../format.md). They come from the pairs in
[../testdata/fine](../testdata/fine/README.md). Files are ASCII text, so fields
are given by line, not by byte offset.

## Questions asked, and what the pairs settle

The list was made before drawing: which number is which pen; which number is
which line type; the order of the trailer lines; whether grouping changes the
file order; vertex counts and direction of circles and arcs; negative and large
coordinates; what the edit commands write; whether text can carry a line type;
what an empty drawing looks like; how much a load and save changes numbers.

### One object

```text
X Y          one or more lines, five decimals, one space
*L n         only if the line type is not solid
*>           only if the next object is in the same group
*C n         always
             empty line
```

The trailers are written in that order: `*L`, `*>`, `*C` (GRPSTYLE.cad). The
manual's example shows `*>`, `*C`, `*L`, so a reader should accept any order.

### Pens

`*C n`, n = 0 to 15, is the swatch in the Colors menu counted along the rows:
row 1 is 0-3, row 2 is 4-7 and so on (PENS.cad: line n from the bottom was drawn
with swatch n). Pen 4 is the default. Pen 0 is the background colour in the
supplied palette: the object is in the file but cannot be seen.

### Line types

No `*L` is solid. `*L 1` to `*L 6` are the second to seventh samples of the
LineType menu, top to bottom (LTYPES.cad: y=600 solid, then `*L 1` to `*L 6`
going down in steps of 60).

### Groups

A group is a run of consecutive objects; all but the last have `*>`. Grouping
objects that are not next to each other **moves them together in the file**:
THREE.cad holds A, B, C; after grouping A and C, GRP13.cad holds A, C, B.
UnGroup removes the `*>` lines (UNGROUP.cad equals LINES2.cad).

### Circles and arcs

- A circle is 37 points (36 steps of 10 degrees, last = first) whatever its
  radius (CIRCSML, CIRCMED, CIRCBIG). It starts at the point clicked to set the
  radius, in that direction from the centre, and runs counterclockwise
  (CIRCTOP starts at the top).
- An arc is a point every 10 degrees from the starting angle to the end angle,
  in the direction the pointer swept: ARC90 (counterclockwise) 10 points,
  ARC90CW (clockwise) 10, ARC270 28 or so, ARC180 20. When the sweep is a hair
  over a multiple of 10 degrees there is a last, almost zero-length, step
  (ARC180, ARC270). Readers should not assume distinct neighbouring points.
- Nothing records a centre or radius.

### Numbers

- GridSnap gives exact grid values apart from the program's own float
  conversion: 400 is written `400.00001`, 600 `600.00002`, -600 `-600.00005`,
  3520 `3520.00007`. Compare with a tolerance (about 1e-6 of the value).
- Negative coordinates have a leading minus (NEG.cad); values in the thousands
  are written in full (BIG.cad).
- GridSnap did not apply to circle and arc clicks, to Move, Size, Point edit or
  the horizontal position of a Clone in these drawings.

### Edits

- Rot +90 / -90 turn about the centre of the bounding box and keep the point
  order (ROTP90, ROTM90).
- Color and SetLType change only the trailer and keep the object's place in the
  file (RECOLOR, RELTYPE). Move keeps the place too (MOVED).
- Clone appends the copy at the end (CLONE).
- Erase leaves no trace (ERASE2).
- SetLType on lettering writes `*L` on the text strokes (TEXTSLT). Text typed
  while a dashed type is current is solid and has no `*L` (TEXTDASH equals TEXTA).

### Empty drawing

Saving after New writes a file of **0 bytes** (EMPTY.cad). A reader should
return no objects.

### Loading and saving

Open then Save As moves some numbers in the last digit: 1e-5 in most changed
files, up to 2.5e-4 at about 3000 units (testdata/fine/resaved: ARC270,
ARC90CW, BIG, FONT).

**A drawing whose points all have the same X crashes mCAD 1.2.5 on Project
Open** (LINEVERT.cad, two tries; the first showed error 80000005, a divide by
zero). A single horizontal line (LINE.cad) opens.

### HP-GL (from the reopened drawings)

- `*C n` becomes `SPn;` (PENS.plt, including SP0). `*L n` becomes `LT n;`
  before the path and `LT;` after it; solid has neither (LTYPES.plt).
- ..1 Pen: file `.pltn` holds pen n's paths and selects `SP1;` (PENS.plt0-F).
- The drawing's bounding box is centred on (5000,5000):
  sx = min(9330 / width, 7045 / height), sy = 1.419 sx, in plot units per
  drawing unit (fitted to the plots here, to within rounding).

### Reader

`../read_mcad.py` read all 43 drawings, the 0-byte one included, unchanged.
