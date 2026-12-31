# KCF / LIB format of Key CAD Complete 6.0

Worked out from our own saves (`../testdata/` and `../testdata/fine/`); reader: `tools/kcf.py`.
Little-endian. Turbo Pascal types: strings have a length byte, numbers are 6-byte **Real48** (exponent byte
with bias 129, 39-bit mantissa, sign in the top bit; exponent 0 = zero). **Lengths are stored in metres**
(1 ft = 0.3048), whatever the drawing's units and scale.

## File
`0F "KeyCad Drawing" 1A`, 4 bytes `00 00 C9 00`, then records from offset 0x14: `u16 type, u16 length,
length bytes`, ended by type 1, length 0. **A tape (type 40) has 6 bytes more than its length word says.**
A .LIB has the same header and only symbol definitions (types 6 and their elements).

Order in a drawing: type 2, 3, the layers (11), views (12), 13, 14, 15, symbol definitions (6), then the
elements in drawing order (later ones are drawn on top). The first element is the green sheet outline, saved
as an ordinary path (0,0)-(width,height). Erased objects are not kept.

| type | what |
|---|---|
| 2 (48 bytes) | 8 Real48: view origin x, y (m), unknown (201.0), pixels per metre, grid x, y, snap x, y (m) |
| 3 (2 bytes) | `01 00` in all our files |
| 11 (17 bytes) | layer: pstring name in 13 bytes, +13 u8 shown, +14 u8 protected, +15 u16 colour (VGA index: 4 dark red, 8 smoke, 9 cobalt, 10 lt-green, 11 sky-blue, 12 scarlet, 13 purple, 14 yellow, 15 white). 16 layers, more with Pen > Create |
| 12 (33 bytes, x8) | named views "View-1".."View-8" |
| 13 (150 bytes) | settings, not decoded |
| 14 (66 bytes) | current settings: +10 u16 decimals (3), +12 u16 units (below), +38 ff ff ff ff when thickness NONE is current; rest not decoded |
| 15 (23 bytes) | flags (0/1), not decoded |
| 6 | symbol definition: +0 u16 number of element records that follow and belong to it, +2 pstring name |

Units (type 14 and dimension records): 1 MM, 4 INCH, 6 FEET seen; from the order in the dialog 2 METER,
3 KM, 5 FT.IN, 7 YARD, 8 MILE, 9 NONE.

## Elements
Every element starts with 14 bytes:

| + | type | what |
|---|---|---|
| 0 | u16 | line style: 0 SOLID, 1 DASHED, 2 HIDDEN, 3 PHANTOM, 4 DOT, 5 DASHDOT, 6 CROSS, 7 DBL-SLASH, 8 SLASH, 9 FENCE, 10 FENCE2 (the order in KEYCAD.LIN; 7, 8, 10 not saved by us). Dimension: units |
| 2 | u16 | low byte thickness: 0 slim, 1 thick, 2 fat; whole word FFFF = NONE (nothing is drawn). High byte: number of segments (path, spline, tape) or text font (0 primary, 1 secondary). Dimension: flags |
| 4 | u16 | fill: 0 none, 1 Blank, 2 Solid, 3.. bitmap patterns, +128 = see-through; 67 + n = hatch n of Brick, Cross, Grid, Horizontal, Parque, Plus, Rectangle, Slash-Left, SlashRight, Vertical (67, 68, 69 and Vertical seen) |
| 6 | u16 | layer, from 1 |
| 8 | Real48 | dash space (0.125 ft x drawing scale: 0.5 ft at 1 in = 4 ft) |

Then, from offset 14 (all Real48 unless said; x, y first):

| type | layout after x(+14), y(+20) |
|---|---|
| 17 line | dx +26, dy +32 |
| 19 circle / ellipse | r +26, 0 +32, aspect +38, 0 +44. Vertical radius = r / aspect |
| 20 text | char width +26, height +32, cos +38 and sin +44 of the angle (ccw), pstring +50 (CP437). x, y is the left end: centred and right text is already shifted |
| 22 Bezier | end dx dy +26, control point dx dy +38 (both from x, y) |
| 23 arc | r +26, aspect +32, start +38, end +44: radians **clockwise**; drawn counter-clockwise from end to start |
| 24 polygon | r +26, aspect +32, angle of first vertex +38 (clockwise radians), number of sides +44 |
| 25 symbol placement (52 bytes) | scale x +26, scale y +32 (plain factors), angle +38 (radians ccw), 0 +44, u16 +50 = number of the definition, from 1 in file order |
| 28 dimension | dx +26, dy +32, text height +38, width +44, u16 +50 = 1 |
| 30 path (rectangle, polyline, freehand, generated, joined) | u16 +26 (0 or 1, meaning unknown), u16 count +28, count pairs dx, dy from +30, each from the previous point |
| 33 spline (through the points) | as the path; u16 +26 varies (0, 1, 2) |
| 34 coordinate label (52 bytes) | char width +26, height +32, cos +38, sin +44, u16 0. The text is made from x, y |
| 35 angle dimension | radius +26, aspect +32, start +38, end +44 (clockwise radians) |
| 38 leader | x, y = tip; bend dx dy +26; direction +38 (radians); arrow size +44; u16 0 |
| 40 tape | u16 +26, width +28, u16 count +34, count pairs dx, dy from +36 (centre line) |

**Dimension flags** (+2): bits 0-1 are set; bits 4-5: 0 parallel, 1 ordinate (a radius dimension has the
same), 2 horizontal, 3 diameter; bits 6-7 arrow: 0 Notch, 1 Delta, 2 Wire, 3 Half. **Slash has no code**:
a Slash dimension is saved as Notch. The value shown is not stored; it is made from dx, dy. Radius,
parallel and angle dimensions are followed by ordinary line records (ticks, centre mark).

## Symbols
Library > Make stores copies of the chosen elements, relative to the reference point. A placed symbol inside
the selection is copied out as plain elements, so definitions do not nest. Edit > Mirror > FLIP on a placed
symbol only moves its reference point to the mirrored place; scales stay positive and the symbol is not
mirrored. Edit > Scale changes scale x, y of the placement. Edit > Explode / Library > Explode turns a
placement into elements. The list in Library > Use is alphabetical; the file keeps the order of creation.

## Open
Records 3, 13, 15 and most of 14; the u16 at +26 of paths, splines and tapes; type 2's third value.

## Exports (`../testdata/fine/*.DXF` beside every drawing)
DXF: AutoCAD text, metres. **It loses a lot**: every entity is on layer "LY1", line style always CONTINUOUS,
colour numbers are not the layer colours (-1280 for layer 1), an ellipse becomes a CIRCLE, dimension lines
and their text, angle, coordinate, leader and tape are left out (only the tick lines remain); spline,
Bezier and polygon become polylines; symbols are exploded. Text height is 0.7 of the character height, with
width factor = width/height.
PLT: HPGL text (from Plot to file), 1016 units per foot-on-paper inch. PCX: Z-Soft bitmap of the screen.
SCR: the "BIN: Basic BSAVE" export. PIC: Lotus-style vector. WPG: WordPerfect graphics. KEYCAD.LIN /
KEYCAD.PAT: plain text (AutoCAD .lin / .pat style) with every byte +1.
