# TurboCAD 4 drawings (.tcw): additions

These add to `notes/format.md` (the first 70 drawings). Same program: TurboCAD v4 trial, 4.0 build 35.1 (IMSI, 1997).

## What had no drawing before (the list this work started from)

Open questions: sections 0x08 and 0x10; layer property 7; the sixth number of a circle (a shear?); pictures and embedded objects; custom properties.

Kinds of object: parallel and perpendicular lines; double-line polygons, turned box, parallel, perpendicular; circles by 2 and 3 points; arc by 2 points; fixed-ratio ellipse and arc; single (unattached) dimensions; exploded and unused blocks; ten line styles.

Settings: one-property pairs for colour, width, width units, line style, dash scale, pen alignment, database ID, note, vertex lock, selection, reference point; each layer setting on its own; fills on one box; hidden text, non-ASCII, two-line, long and empty text; Z coordinates; negative coordinates; units other than mm and inch; drawing settings (grid, origin, angle units).

## Additions

Stream `Contents`; sections and property keys as in `notes/format.md`. Settled by pairs of files in `new/testdata/` that differ in one thing. "Offsets" below are keys in the tagged list, not byte positions: the stream has no fixed offsets.

### Layer property 7 is the column "Order"

Options > Layers has a column **Or...** (Order). Setting it to 5 writes `7=5` in the layer's record (`lay` / `layorder`). Layer 0 has `7=0`; a new layer leaves it out. What the program does with the number is not tried.

The layer record: 1 name, 2 visible (written `0` when off, `layoff`), 3 locked (`4`, `laylock`), 4 frozen (`2`, `layfroz`), 5 colour as BGR (`laycol`: 0x7093db, tan), 6 line style name (`laysty`: BORDER; `UNDEFINED` when none), 7 order. The layer ends at property 1.

### New property 0x1B, type 0x12: a reference point

`lnref` has a reference point set by script (`TCWGraphicReferencePointSet`). The object gets, after its points and box, key 0x1B with type **0x12: three f64** (2, 2, 0). Older readers stop here. `tcw.py` here reads it (one line changed: type 0x12 like 0x11).

### Circles, ellipses and arcs: the six numbers

Data after a circle is `r1, r2, t0, t1, turn, 0`. A point of the curve is `C + R(turn) · (r1 cos t, r2 sin t)`, from t0 counterclockwise to t1; `t0 = t1` is the whole curve. t is the ellipse's own parameter, not the angle seen from the centre. Checked against the stored start and end points in `ellrot`, `ellmirr`, `ellshear`, `arcshear`.

- **There is no shear.** A sheared ellipse (`ellshear`: turned by 30, then twice as wide) is stored with new radii 3.683886 and 1.08581 and turn 0.2163447. The sixth number stays 0.
- So its four points are no longer at the ends of the axes: centre, start, end and fourth are the *images* of the old ones, two conjugate half diameters. Take the axes from the six numbers, not from the points.
- Whole ellipses may have any `t0 = t1` (0, the turn, or pi/2 with r1 < r2 in `ellmirr`). r1 isn't always the larger.

### Object flags (0x0E), bits seen

| Bit | Seen in |
|---|---|
| 0x00000004 | selected when saved (`lnsel`) |
| 0x00000020 | set on paths whose properties were set by script (`lnred`, `lnwid`); not on an untouched line |
| 0x00000040 | on circles and texts, and on a line with `LimitVertices` (`lnlimit`) |
| 0x00800000 | pen alignment 1 (`lnalign1`) |
| 0x01000000 | pen alignment 2 (`lnalign2`) |

What alignments 1 and 2 look like we couldn't tell: the pictures are the same as `lnwid`.

### Pens

- Width is `width` (0x03), in the space 0x0D: absent is 0, the world (`lnwidw`); 1 (`lnwidp`); 2, the default (`lnwid`). The script's documentation calls them world, paper and device, which disagrees with "2 paper" in `notes/format.md`. At 1:1, `lnwidw` and `lnwidp` are drawn a little narrower than `lnwid`.
- Scripts cut a width to a whole number (0.05 and 0.2 became nothing).
- Selection, database ID: `DatabaseID` set by script left no trace.

### Text

- A two-line text keeps `\r\n` in the string (`txttwo`), and the box in the file is one line high, though both lines are drawn.
- An empty text is an object with no text property and a box of no width (`txtempty`).
- Hidden is bit 8 of 0x11 (`txthide`).
- Characters are Windows 1252 (`txtlat`: ü ° ± Ø €).
- An exploded text is a group of filled paths, its outlines (`txtexpl`).

- **The outline points (kinds 0x52, 0x53) give a text's size, not its box.** After `TextSize` 1 by script, `txtsize` has a box 1 high but points 0.5 high, and reopens 0.5 high.

### An object's layer

Property 1 on the object is the layer's name (`layer='PART'`); absent at first means layer 0. A layer hidden or frozen isn't drawn (`layoff`, `layfroz`).

### Long strings: property 0x28, type 0x19

A text of more than 255 characters isn't property 0x0F of type 1 (u8 length). `txtlong` has key **0x28**, type **0x19**: a u16 length, then the characters (300 of them, no ending zero). `tcw.py` here reads type 0x19. Where exactly the program changes over isn't tried.

### Explode

Blocks, groups and dimensions become plain objects (`blkexpl`, `grpexpl`, `dimexpl`). The block definition stays in section 9 (`blkexpl`, `blkunused`).

### Drawing settings (section 1), one at a time

| Setting | Variable | Pair |
|---|---|---|
| World units ft, m | `$LUNAME`, and `$LIMMAX` is rewritten in that unit | `ln`/`unft`, `unm`/`unmetre` |
| Metric | `$LUNITSYS` 2, `$LUNAME`, `$LUPAPER1`, `$LUPAPER3`, `$PSCALESYS` "Absolute", `$LIMMAX` | `ln`/`unm` |
| Format Architectural | `$LUNITS` 4, `$LUNITSYS` **9**, `$DIMRND` 0.25 | `ln`/`unarch` |
| Precision 4 | `$LUPREC`, `$DIMRND` 0.0001 | `ln`/`unprec` |
| Degrees, minutes, seconds | `$AUNITS` 1 | `ln`/`angdms` |
| Clockwise | `$ANGDIR` 1 | `ln`/`angcw` |
| Angle base 90 | `$ANGBASE` | `ln`/`angbase` |
| Show grid, isometric, spacing | `$GRIDS`, `$GRIDTYPE`, `$GRIDORTHOSTEP` | `gridshow`, `gridiso`, `gridsp` |
| Grid origin 1,2 | `$GRIDORTHOORIGIN` | `gridorig` |
| Zoomed in | `$VPXMIN`, `$VPXMAX`, `$VPYMIN`, `$VPYMAX` | `ln`/`lnzoom` |

`$LUNITSYS` is therefore not just 1 or 2: it was 9 with the architectural format.

**Changing the unit doesn't change the numbers of what is already drawn**: the line stays (1,1)-(4,3) in `unft` and `unm`. Neither does the grid origin or the angle settings.

An attached dimension is made again in the new format: "3.00" becomes "3" in `dimarch`.

### Still not known

Sections 0x08 and 0x10 (empty in all of these too). Pictures, embedded objects, custom properties.

### What the script functions didn't do

`TCWDrawingPropertySet` for colour, width or current layer changed nothing in the file. `TCWLayerPropertySet` returned an error. `TCWDoubleLinePerpendicular` made a second double line of no length (`dblperp`).

## Paper space (2 January 2027, `testdata/paper/`)

The program has no paper space of its own in any window, but its DXF filter reads one.

- **An object is in paper space when bit 0x40000000 of its flags (0x0E) is clear.** 0x30000003 for a paper line, 0x30000043 for a paper text, circle, arc or point; model objects have the bit set. In all 164 older drawings every drawn object has 0x70000000.
- Paper and model objects are all children of the one root object in section 0x0A. Section 0x07 doesn't appear. `$TILEMODE` stays "1".
- Imported paper objects are stored first, whatever their order in the DXF (`paper`: ids 2, 3 paper, 4, 5 model).
- Bit 0x20000000 is something else. Clear on model objects from a DXF without a paper viewport (0x50000003, `model-only`); set on drawn objects, on paper objects and on model objects that an AutoCAD viewport has moved (`paper-mview`). It doesn't change what a frame shows.
- A TurboCAD frame (kind 4, flags 0x70000043) shows model objects only: `paper-viewport` against `model-only-viewport`.
- An AutoCAD `VIEWPORT` in the DXF isn't stored. The model objects are transformed through it once, into paper positions (`paper-mview`), and their own positions are lost.

Flag words as byte offsets in the stream `Contents` (each is the 4 bytes after `0E 07`, little-endian; objects in stored order):

| File | 1st | 2nd | 3rd | 4th | frame |
|---|---|---|---|---|---|
| model-only | 0x2137 = 50000003 (line A) | 0x217E = 50000043 (circle) | 0x2223 = 50000003 (line B) | 0x226E = 50000043 (text) | |
| paper | 0x2137 = 30000003 (line B) | 0x217E = 30000043 (text) | 0x2243 = 50000003 (line A) | 0x229B = 50000043 (circle) | |
| paper-mview | 0x2137 = 30000003 | 0x217E = 30000043 | 0x2243 = 70000003 | 0x229B = 70000043 | |
| model-only-viewport | 0x2172 = 50000003 | 0x21B9 = 50000043 | 0x225E = 50000003 | 0x22A9 = 50000043 | 0x236E = 70000043 |
| paper-viewport | 0x2172 = 30000003 | 0x21B9 = 30000043 | 0x227E = 50000003 | 0x22D6 = 50000043 | 0x237B = 70000043 |

Adding the view and the frame also adds the view to section 0x0B, a line style `$AUXILIARY` to section 5, and changes the order of the two line families of our hatch pattern `OURWALL` in section 0x11.

`psdxf.py TEMPLATE.dxf OUTDIR` writes the three source DXFs.
