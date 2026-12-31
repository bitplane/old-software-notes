# Claris CAD 2.0v3 format: additions

Additions to [file-format.md](file-format.md), from the pairs in `../testdata/fine/`.

## What had no drawing before these (list made before drawing)

Open questions of file-format.md:
1. Style tables (pen width, pen/fill pattern, dashes, arrows, colour) undecoded.
2. Flags byte (selected, locked, grouped) and the pen, pattern and style bytes.
3. Coordinates and angle words of lines in other directions; reversed lines.
4. The bytes between the heaps and the objects (tutorial files only): which objects make them.
5. Library entry coordinate words.

Missing kinds: square, rounded and round-ended rectangle, ellipse, circular arc
with other sweeps, elliptical arc, point, spline, freehand, polygon (open and
closed), double lines, regular polygon, fillet, chamfer, label, paragraph text,
chain, datum, ordinate, angular and radial dimensions, centre mark, group.

Missing settings: pen width, dashes, arrows, pen and fill pattern, colour, text
size, style and font, lock, ruler scale, units, hidden layer.


## Findings from the drawings (31 December 2026)

Offsets are in the data fork. Names in backticks are files in `../testdata/fine/`.

### Where the objects start
Between the sixth heap and the first object lies a block of 0 to 32 bytes or more, whose size and
content follow the **last command** (the Undo data). Descriptor words 18-20 are non-zero when it is there.
It was 2 bytes after a pen width change (the old size), 4 after To Back, 6 after a pattern change,
16 after Group, 22 after a dash, arrow or Rotate, and 32 after Scale (a whole old object record,
so it looks like a live one: `ln-scaled50`). The reader takes the last offset from which all the
layers' records are plausible.

### Object record (32 bytes)
| Offset | Meaning | Seen in |
|---|---|---|
| 16 | flags: 0x02 deleted (record stays in the file), 0x20 locked, 0x40 has a chunk in heap 4; 0x04 and 0x10 vary with what was done last (not decided) | `ln-deleted`, `fillet-r025`, `ln-locked` |
| 17 | low 5 bits kind: 1 text, 2 line, 3 rectangle, 4 rounded, 5 circle/ellipse, 6 arc, 7 freehand, 8 polyline/spline, 13 wall, 14 point, 26/27 group | |
| 18 | ruler number of the object (1; 2 after 'replace rulers' = Yes) | `ln-ruler-4ft` |
| 19 | pen size: 1 = 0.1 mm, 2 = 0.35, 3 = 0.7, 6 = 0.064 inch | `ln-w*` |
| 20-21 | pen pattern: 0x0006 black, 0x000a grey, 0x4005 = colour 5 (blue) | `ln-penpat`, `col-redblue` |
| 22-23 | fill pattern: 0 none, 0x0006 black, 0x000a dark grey, 0x4003 = colour 3 (red) | `col-fillred`, `rect-fill*` |
| 24 | line: high byte is the dash style (1 = Dashed Line), low 3 bytes the angle in radians, 16.16, signed, clockwise on screen | `ln-dash`, `ln-rev`, `ln-45` |

Type byte high bits: line 0x20 = drawn towards the left, 0x40 = rising or upwards; polyline 0x20 = closed;
rounded 0x20 = round ends. Bounds of a wide or arrowed line include the stroke.

### Chunks in heap 4 (after the 8 byte chunk head; all 16.16, pairs are y then x, from the object's top left)
- **Polyline, freehand** (`poly-*`, `freehand`): one word 0, then the points. A closed polygon does not repeat the first.
- **Spline** (`spline`): the first word is the number of control points, then those, then the points of the drawn curve.
- **Arc** (`arc-90`, `arc-180`, `ellarc`): word, start and sweep in degrees (0 = 12 o'clock, clockwise), start point,
  end point, then the box of the whole ellipse (top, left, bottom, right). The earlier `radius_pt` was the end point's y.
- **Turned rectangle** (`rect-rotated`): word, angle in radians, then the box before turning.
- **Double line** (`dblline`): kind 8 with four points (two segments). Wall, rounded corner radius and arrows: not decoded.

### Layers and text
- Layer descriptor word 0: bit 31 = hidden, bit 30 = locked, the rest the ID (`layer-hidden`, `layer-locked`).
- Just before the first layer descriptor: the text styles, 18 bytes each: uses, line height, ascent, font ID
  (3 Geneva, 20 Times), face (1 bold, 2 italic), one pad byte, size in points, six zero bytes (`txt-*`).
- Dimensions are groups of lines and a text object holding the shown string (`dim-*`); members have a
  float such as 0x3f800000 in the tail word. Their meaning is not decoded.

### Still open
Ruler definitions (80-bit numbers in the header, `ln-ruler-*`), dash and arrow definitions, arrow chunk,
wall chunk, corner radius (`rrect`: word 24 is 0x1b000), ruler zero (`ln-origin`), group bytes 24-31,
library entry coordinates. The earlier `seed-drying-screen` files in `../testdata/` are still not read.
