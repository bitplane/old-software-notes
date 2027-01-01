# Aegis DRAW 2000 V1.00 file format

The archive has twelve native drawings and 218 native part files.
The reader consumed all 230 files through their final terminators.
It also reads the newly saved fixtures. The samples report the same
signatures and field order as the current writer, with different
entity size fields. DRAW Plus 2.01 uses the sample sizes too. The
sizes do not count bytes in the text and should not be used to skip
a record.

~~~sh
python3 -I notes/tools/read-draw-2000.py testdata/FORMS
~~~

## Native files

Native files are ASCII. Tokens are separated by whitespace except
where quoted values abut another token. A backslash before a quote
represents a literal quote. FORMS confirms this with its short label.
Record boundaries come from the fields and terminators. Several
records use newlines to make the output easier to read.

A drawing starts with 81086, four drawing-format fields, one integer,
one real and a quoted drawing name. The four format fields are the
lower-left X and Y followed by the width and height. The default origin
(0, 0) makes these last two values look like maximum coordinates. SHEET
was saved through Options > Format with origin (-10,-5), width 120 and
height 85. The corresponding rectangle extends to (110,80). The reader
exposes the four raw fields under `drawing_bounds`.

The integer was zero in all checked files. The following real is
the scale, measured in drawing units per inch for the tested HP 7475A
scale plot. SHEET stores 10. The line at (20,15) to (85,45) becomes
(3000,2000) to (9500,5000) when plotted to scale, after subtracting
the sheet's lower-left corner and multiplying by 1000/10. The supplied
profiles hold the device conversion factor. X increases right and
Y increases up.

The drawing header is followed by the part table and the drawing
entity list. Each part table entry begins with a signed integer key,
then a part header and part entity list. The part table ends with
-1. A standalone part begins with 81186 followed by its part header
and entity list. A part header contains an integer, a quoted name
and four local bounds. Entity lists end with -1.

Every entity starts with its type, size field, four bounds, then
five integers for color, layer, line pattern, weight and flags.

| Type | Sample size | V1.00 writer size | Fields after the attributes |
| --- | ---: | ---: | --- |
| 1 Path | 36 | 52 | Repeated 1, X, Y, then 0. Closed paths repeat their first point. |
| 2 Circle | 44 | 72 | Center X and Y, radius |
| 3 Text | 56 | 92 | Anchor X and Y, three reals, quoted text |
| 4 Dimension | 56 | 96 | Two XY endpoints, then two reals |
| 5 Part reference | 60 | 96 | Quoted part name, insertion X and Y, two scale reals, angle and final integer |
| 6 Arc | 52 | 88 | Center X and Y, radius, start and end angles in radians in the tested quarter circle |
| 7 Ellipse | 52 | 88 | Center X and Y, X and Y radii, angle |

LINE stores its two vertices in reverse click order. Rectangle,
polygon, line and freehand all use paths. The freehand sample in
FORMS has flag 8. The dimension in FORMS has final values 3.21429
and 3.21429. The nearby text has final values 5, 10 and 0 after its
anchor. The two final values of a dimension are the label's character width and height (see below).

The reader uses the shared layout confirmed in the samples and
fixtures. It keeps raw parameter values and checks terminators and
the end of the file. Unknown entity types and path opcodes raise an
error. The reader does not expand part transforms or render.

STYLE and LAYERS record the line pattern and weight as separate
integers. The tested dashed line stores pattern 2 and weight 3.
For the hatched rectangle the pattern field is 4 and flag 1 is set.
Thus at least this fill uses the pattern field as well as the
flags field. The cyan layer B0 circle is color 6 and layer 1.
The default light-gray line is color 3 and layer 0.
The stock files use color indices 0 through 15. They provide
examples of layer indices 25 and 50 in addition to the low indices.

GROUPED includes one definition and one reference, both named CLIP.
The definition's local bounds are (-70, -35, -5, -5). Inserting it
at (90, 50) with scales (1, 1) and rotation 0 gives drawing bounds
(20, 15, 85, 45). The same two paths also appear in CLIP.part.
PARTFORM was made from GROUPED with Edit > Numeric. The saved
CLIP reference has insertion (106.286, 117.455), scale fields
(0.826667, 0.999995) and angle 0.436333 radians, corresponding to
25 degrees. The saved definition is the same CLIP geometry.
Use both scale fields when instancing a definition. BREAKOUT was
made by exploding GROUPED's CLIP on layer B0. It stores the two
world-space paths on B0 and has no type-5 entry. The now-unused
stock definition is still present, with its header integer changed
from 0 to 65535.

ANGLES and SMOOTH store the same four path vertices. SMOOTH sets
flag 2 and renders as a curve. The application can reverse a
path's serialized vertex order when it reopens and saves a
file. Compare the geometry when checking derivatives of
PRECISION.

Mouse Polygon repeats its first vertex at the end. Exact Polygon
entry with only three different X,Y pairs saved an open path
in PRECISION. Exact Ellipse entry takes full width and height. The native record holds half those values as radii.

## Other output

The HP 7475A fit plot writes ASCII HP-GL. FORMS.hpgl uses LT, SP,
PU, PD and PA. The program can plot the enabled grid before the geometry. The
fixtures have the grid hidden.
The label and dimension are plotted as strokes. The drawing name
appears in the plain-text part list alongside its part counts.
Neither HP-GL nor the part list is offered in Project Open.

IFF Bitmap writes a FORM ILBM of 640 × 400 pixels with four
bitplanes, a 16-entry CMAP and a ByteRun1 BODY. BMHD includes
an aspect pair of 5:11 and a page size of 640 × 200. The exported
image covers the app window and includes rulers and the status
line. Some files include one zero pad byte in the declared BODY,
which the decoder reports after consuming all the rows. The
complete files all decoded, including the ones with this padding.

Colors writes a 96-byte FORM ILBM with BMHD and a 16-color CMAP.
It has no BODY. Settings writes an ASCII file starting with 111786.
The saved fields include plotter programs, palette values and
default drawers. Both outputs are program settings resources.
The saved palette's BMHD had implausible size and depth fields.
Those bytes may contain leftover memory. The program accepted that
palette after restart. Loading the saved settings after restart
restored the saved tool and grid visibility.

The Epson HI80 profile writes a different ASCII plot stream.
LINE.epson starts and ends with DF. LT selects the line pattern and
SP selects a pen. MA moves to the start of the line and DA draws
to the endpoint. Coordinates are comma-separated integer pairs.


LINE.pixy, LINE.dmp, LINE.apple and LINE.sp1200 plot the same diagonal
with four other supplied profiles. The PIXY 3 stream uses M and D
after a B60 header. The HI DMP 52 MP and Enter Computer SP1200 both
use AU and AD, with different startup commands and separators. The
Apple A profile has a semicolon-terminated stream, with MA and DA
as move and draw commands. All four were written by V1.00.

## What the one-change drawings in testdata/fine settle

`python3 -B -I notes/tools/check-fine.py` compares all 76 with the typed numbers (70 compared, 6 read only). Open
files as Latin-1: a text may hold bytes above 127 (`text-highbyte` has 0xA8).

File bytes: signature line `81086 X Y width height 0 scale "Drawings/name"`, then one line `-1 ` when there are no
parts. Every entity line is `type size x0 y0 x1 y1 colour layer pattern weight flags`, followed by its own fields;
a path's points follow on tab-indented lines `1 X Y`, closed by `0`. The list and the file end with `-1`.
Numbers are written with six significant digits (`901000`, `1.00000e+18`).

| Field | Values |
| --- | --- |
| colour (token 7) | 0-15, the swatch counted by rows. Default 3. HP-GL pen is colour + 1 |
| layer (token 8) | A0 0, B0 1, P0 15. Stock files also hold 25 and 50, which fits row x 25 + column (A1, A2) |
| pattern (token 9) | line pattern 0-8 in menu order. On a filled shape it is the fill pattern 0-7: solid, horizontal, vertical, fine grid, falling, rising, crossed, grid |
| weight (token 10) | 0-3, menu order. Default 0 |
| flags (token 11) | 1 filled, 2 smoothed, 8 freehand |

- Text: `anchorX anchorY width height angle "string"`, angle in radians counter-clockwise; `"` and `\` are escaped
  with a backslash. Characters the stroke font lacks leave the bounds at 1e18 1e18 -1e18 -1e18.
- Arc: start and end in radians, drawn counter-clockwise from start to end (90 to 0 is three quarters). Turning an
  arc adds to both angles. A turned ellipse has its third number set.
- Dimension: two end points, then character width and height, reduced from Font Size when the span is short. The
  label text and the unit are not stored: it is computed from the points when drawn.
- Units: nothing in the file records them. In Feet mode a typed 20' is stored as 20 and 1'8" as 1.66667, so the
  numbers are feet.
- Layer visibility (Layers Shown) is not stored in the drawing.
- Part reference: `"name"X Y scaleX scaleY angle 0` (no space after the closing quote). A mirrored reference has
  scaleY -1 and angle 3.14159. Under unequal scales the program still draws a circle in the part as round.
- The reference that Edit > Group leaves behind has colour 0; one placed with the Part tool has colour 3.
- Grouping a selection that holds a reference expands it into the new definition. The old definition stays in the
  table with header value 65535.
- The part's insertion point is the second corner of the Group box; local coordinates are relative to it.
