# CYCAS 1.78 Amiga format: additions from the pair drawings

Adds to `../format.md`; drawings in `../testdata/fine/`. Offsets are zero-based, from the start of a record unless said otherwise.

## Style, all records checked (line)

| Offset | Meaning |
|---|---|
| +10 | u8 pen: 1 = pen 1 (black), 4 = pen 2 (yellow), 6 = pen 3 (red), 7 = pen 4 (blue) |
| +11 | u8 line type: 0, 1, 2, 3 for the four buttons (solid first) |

+8 and +9 were 0 in all these files (nonzero in many bundled ones, meaning unknown).

## Curve (type 2)

+30 is the X radius, +38 the Y radius (ELL1 6,3; ELL2 3,6). +46 is the **sweep** (not the start), +54 the **start angle**, radians anticlockwise from +X: circle 2pi, 0; ARC1 pi/2, 0; ARC2 pi/2, pi/2; ARC3 pi, 0. +62 was 0 in all (rotation presumably, not tested).

## Text (type 3)

+32 angle (radians), +40 height (paper mm). Defaults at +48, +56, +64: 1.0, 0.1, 1.5 (by the dialog's settings probably width factor, character spacing, line spacing; not varied).

## Pattern (type 6)

+50 f64 angle of the first line family (radians), +58 f64 spacing (metres). The untouched preset holds 45 degrees and 0.05 with only single precision (3fe921fb545245.., 3fa999998...); typed values are full doubles. +12 was 1 in HATCH1 and 6 in the two later ones: probably the first family's pen, not set on purpose. In the point stream the u16 after each corner varies (0, 2, 33, 220) without meaning seen; only the final (0,0,00ff) is a marker.

## Dimension chain (type 4)

+16 angle: 0 horizontal, pi/2 vertical. Size = 70 + 84 x points. The point's value (+36) is 0 for the first and the segment length for the others (8; 4 and 4).

## Wall (type 5)

With the Wall (diagonal corners) tool the eight corners are the typed rectangle and its copy at Z 2.5; four plan edges; size 446; pen byte 6.

## Settings block (offsets from its start, file length - 8408)

It saves the session's current choices, so two drawings can differ here without differing in geometry.

| Offset | Type | Meaning |
|---|---|---|
| +4 | f64 | scale denominator (100, 50) |
| +12 | u32 | active layer |
| +16 | u32 | current pen (same codes as +10 above) |
| +20 | u32 | current line type |
| +140 | f64 | current text height, mm |
| +3959 | u8 | changed with the hatch preset's pen byte |
| +3964 | f64 | hatch preset spacing |
| +3972 | f64 | hatch preset angle, radians |

## Layers

After New the default names are `Layer 0`..; in the session's first, untouched drawing they are `Ebene 0`... LAYER1 has one table row, number 1.

## Second round: openings, spline, 3D line, polygon, prism, tube, guide line

Offsets are from the start of the record. All values big-endian; points are followed by a u16 (0 in these files).

### Spline (type 7, 84 bytes)

Four XY points at +12, +30, +48, +66, in cubic Bezier order: start, control 1, control 2, end. SPLINE1 holds (0,0), (12,0), (2,4), (12,0), and the curve on screen is that Bezier. The program asks in another order: start, end, 1st point, 2nd point.

### 3D line (type 8, 64 bytes)

XYZ at +12 (start) and +38 (end). The program asks "Base" and "Height" after the end point: start Z = base, end Z = base + height (3DLINE1: 1 and 4; 3DLINE2: 1 and 6). So the typed "height" makes a sloping line.

### Polygon, Prism, Tube (type 9, the same mesh record as Cuboid)

No record type of their own. Material at +12, vertex count u32 +32, face count u32 +36, face sizes from +42, vertices (26 bytes each), then indices.

| Tool | Vertices | Faces |
|---|---|---|
| Polygon, 3 corners (152 bytes) | 3 at Z = base | two: (0,1,2) and (2,1,0), one for each side |
| Prism on the same footprint (290 bytes) | 3 at base, then 3 at base + height | (0,1,4,3) (1,2,5,4) (2,0,3,5) (2,1,0) (3,4,5) |
| Tube, radius 4, 8 segments (690 bytes) | 8 at base from angle 0 clockwise, then 8 at the top | 8 sides, then (7..0) and (8..15) |

POLYG1/2 differ only in Z (1, 2); PRISM1/2 and TUBE1/2 only in the top Z (4, 6).

### Wall openings (in the type 5 record)

u32 opening count at +224. The openings follow the plan edges (start: 302 + 36 x edge count), 244 bytes each, in the order made:

| Offset in opening | Type | Meaning |
|---|---|---|
| +0 | 8 x (XYZ f64, u16) | corners of the hole, four at the bottom, four at the top |
| +208 | u16 | 2 = door, 3 = window |
| +210 | u8 | 1 in the doors, 2 in the windows (meaning not tested) |
| +212 | f64 | base above the wall's base (door 0, window 1.00) |
| +220 | f64 | height (door 2.01, window 1.26) |
| +228 | 16 bytes | zero here |

No door swing or symbol lines were found in the record beyond these fields; bytes 2 and 3 of the header read 01 00 right after the opening was made. Code 1 (plain Opening) has not been drawn.

### Guide line

A line drawn with +GL on is an ordinary type 1 record with pen byte (+10) 5.

### Ellipse tool

Centre, then a corner point: no rotation is asked. ELL3 holds two records, the first with both radii 0 (the corner was clicked on the centre), the second with radii 6 and 2. A rotated ellipse is still not drawn.

## Third round: drawings with one of everything

Made by writing the records ourselves, opening them in CYCAS 1.78 and comparing its EPS stroke by stroke. The records have the same order of values as CYCAS 2's ([cycas/format.md](../cycas/format.md)), which says what every one means. These are the parts that are different or were open above.

### Header

+8 is a u16, the number of the group that something is in, and 0 if it isn't in any. The u8 after a layer's number means nothing, and neither do +2 and the u16 after most points: they're what was in memory.

### Fonts

A number in place of a name: 0 Simpel, 1 Freihand, 2 Rund, 3 SimpelProp, 4 RundProp, 5 Outline. It can't open a drawing with a higher one, as it asks for each text again. The files of the fonts are the same as CYCAS 2's. Simpel and Rund have the same steps for every letter, 54 and 59 hundredths of the height, and the letter is in the middle of that.

| Record | Font | Alignment |
|---|---|---|
| Text | u8 at +30 | u8 at +31: 0 left, 1 right, 2 centre, 3 stretched to the length at +72 (f64) |
| Dimension | u8 at +12 | |
| Room | u8 at +30 | |

### Dimension chain

+13 is the style: 0 the architect's with small raised millimetres, 1 metres, 2 centimetres, 3 millimetres, 4 inches, 5 feet. Above that it writes no figures. +14 is the mark: 0 a slanted line half as long as the figures are high, 1 a circle, 2 an arrow, 3 nothing. A figure that somebody typed has no star in an EPS.

### Openings

+208 is the kind (1 opening, 2 door, 3 window), +210 the sign from 0 to 6, +211 the leaf (add 1 for the other side and 2 for outwards). +228 and +236 (f64) are the width and depth of the stop. All the signs are the same as in CYCAS 2, with and without a stop.

### Patterns

Line type 100 makes a grid of points. There are no colour fillings. A very close pattern looks filled.

### Settings

| Offset | Type | Meaning |
|---|---|---|
| +72 | u32 | 1 shows patterns |
| +76 | u32 | 1 shows guide points |
| +80 | u32 | 1 shows the outlines of rooms |

With the other bytes at 0, apart from the revision and the scale, a drawing opens, looks right and is saved with the same settings. The lists of walls, texts and so on are empty then, until somebody loads some preferences.

On loading it shows the active layer. Which others are behind it isn't in the file. It leaves out layers that have nothing on them when it saves.

### EPS

Only what's selected is in it, and that's from the active layer. An ellipse comes out as a round arc with the X radius, though the screen has it right. The outline of a room is in the pen of whatever came before it.
