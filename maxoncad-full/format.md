# Drawing files written by MaxonCAD 2.5

These observations come from files saved by the full program. The first
comparison uses two disconnected, asymmetric lines. The program wrote all three
drawing formats from the same open drawing. The native and legacy examples
have identical line coordinates after conversion to millimetres. The
reader in `tools/read-mcd.py` prints native records and the verified part of
the legacy format as JSON. It leaves drawing files untouched.

## MaxonCAD 2.0 option

The first 16 bytes are `MXCDDRAW`, a big-endian unsigned word of 32 bits for
the version, and another for the byte count after the header. The program's
Save As choice says MaxonCAD 2.0. The header word is **1** in the two-line file.

Records have a four-byte tag followed by a big-endian 32-bit payload byte
count. The payload is padded to a word boundary when needed. Container
payloads contain more tagged records. The two-line file has the top-level
records `VARS`, `PENS`, `LIBS`, `FONS`, `LYRS` and `GO2D`. Empty
`LIBS` and `FONS` have zero-length payloads. The nested records in `VARS`
include `ORIG`, `RULR`, `GRID` and `AXIS`. `RULR` holds a big-endian
64-bit float of 1.0 for a 1:1 drawing. The four floats in `GRID` are 1000.0
in the default drawing. The interpretation of all grid and axis fields
needs more examples.

In header version 1 a `LINE` payload is 24 bytes. Its first two 32-bit
values are layer and pen indexes. Four IEEE 32-bit floats follow in
start-X, start-Y, end-X, end-Y order. The units are micrometres and Y
increases upward. The later-created line was written first in the example.

The `LAYR` payload begins with a 32-bit layer index, a 16-bit flags word
and a 16-bit pen index, followed by the NUL-terminated layer name. The
automatically created layer takes the name entered in New Drawing, which
can be different from the saved filename.

## MaxonCAD 1.x option

The empty file and the two-line file begin with
a 32-bit two. There is no ASCII magic. Both have the big-endian
`ffffff01` marker at offset 4 and `ffffff02` at the end. Four words follow
the first marker. In the two-line file, `ffffff03` starts the layer with
its NUL-terminated name padded to a four-byte boundary, then a 16-bit
flags word and a 16-bit pen index. `ffffff04` ends the layer.

Each line uses a four-byte record word beginning with byte 01 and four
signed 32-bit integers. The two-line export stores `01000001` for both
records. The four integers use the same coordinate order and micrometre
units as the floats in the 2.0 file. Other record types need more work.

## DXF option

The program writes ASCII group pairs with CRLF line endings. The two-line
file starts with TABLES, then ENTITIES and EOF. It includes definitions of
six line patterns and the drawing's layer. The layer name is uppercased.
The four LINE coordinate groups 10, 20, 11 and 21 hold decimal
millimetres. E.g. native X = 142478 and legacy X = 142478 both appear
as 142.478 in DXF. The export has no HEADER section in this example.

## Curves

The `curve` drawing has a circle, two circular arcs, an axis-aligned
ellipse and a turned ellipse. Its MaxonCAD 2.0 file uses header version 1.

| Object | 2.0 tag | Geometry after layer and pen | 1.x leading byte |
|---|---|---|---|
| Circle | `CIRC` | Centre X, centre Y, radius | 02 |
| Circular arc | `CARC` | Centre X, centre Y, radius, start angle, end angle | 03 |
| Ellipse | `ELLP` | Centre X, centre Y, X radius, Y radius | 04 |
| Rotated ellipse | `RELL` | Centre X, centre Y, two radii, rotation angle | 06 |

The 2.0 geometry uses big-endian IEEE 32-bit floats. Length fields
are in micrometres, and angles are radians. An arc crossing the 0° ray
had an end angle greater than one turn. The legacy fields are signed
32-bit integers. For legacy angles, divide by 2³⁰ and multiply by 2π to
get radians. A quarter-turn is `10000000` in hex. Legacy distances can
differ by one micrometre from the 2.0 export.

The DXF kept the circle and arcs as CIRCLE and ARC entities. Both ellipses
became polylines, with 66 VERTEX records between them.

## Groups and dimensions

In the `outline` drawing the rectangle is a `GRP ` of kind 1 with four
`LINE` children. The open polygon is kind 2 with three lines. The regular
hexagon is kind 4 with six lines. The group word at offset 8 gives its
kind. The word at offset 12 gives the number of immediate children.
Both offsets are relative to the group payload. The tagged children start
at offset 26 in these outline groups.

In the `plate` drawing the horizontal dimension has group kind 6 and the
radius dimension kind 7. Both have a longer group prefix of 62 bytes with
dimension settings. The horizontal dimension contains two ordinary
extension lines, a dimension line `MLIN` and a `TEXT` record. The
radius dimension contains `MLIN` and `TEXT`. The text in those records
is the displayed figure, `117` and `R15` in this drawing. `MLIN` starts
with the same coordinates as `LINE`, then carries extra data for its
position and arrowheads. The exact dimension settings are still open.

A `TEXT` payload in a header-version-1 drawing, offsets from its start:

| Offset | Type | Meaning |
|---|---|---|
| 0, 4 | u32 | layer, pen |
| 8, 12 | f32 | X, Y of the anchor, micrometres |
| 16 | u32 | alignment: 1 left, 2 centred, 4 right (not the font) |
| 20 | f32 | character height, micrometres |
| 24 | f64 | width factor |
| 32 | f32 | rotation, radians |
| 36 | f32 | slant angle, radians: 0.2618 (15°) in every file, upright or italic |
| 40 | u32 | font index, naming a `FONT` record in `FONS` |
| 44 | | NUL-terminated ISO 8859-1 text, then one style byte for each character, then filler |

Style bytes: 1 plain, 3 underlined, 5 italic. So bit 1 (2) is underline and bit 2 (4) italic.
Each line of a multi-line entry is a record of its own, the last line first.

## Stroke attributes

Each `PEN ` has a 32-bit index followed by three 16-bit fields for
width index, pattern index and colour index. From top to bottom in
`strokes` these triples are (0, 0, 1), (0, 0, 3), (0, 2, 3) and
(3, 2, 3). The changes were colour, then pattern, then width. The four
`LINE` records refer to those four pens respectively. The 1.x records
hold the same triples in the last three bytes of their opening word.

## EPS output

The **EPS Ausgabe** button writes a PostScript 2.0 document with an
A4-sized bounding box by default. Its Creator field says `MaxonCAD 2.0`
even though the title box identifies version 2.5. The simple export
uses a 0.1 coordinate scale and integer `moveto` and `lineto` operands.
The first line of `angle` spans 309.4 PostScript points, matching the
original 109.140 mm to the export's precision. The file is presentation
output and has no native layer or entity records.

The rectangular hatch writes a kind 3 group of 51 finished line strokes
and a kind 1 group of four boundary lines. DXF contains 55 ordinary LINE
entities. The 1.x format puts its group definitions before the layers
in `ffffff0e` records. Each has a 32-bit leading field, then 16-bit
kind and member count fields. A grouped line begins with byte 41
and has a 32-bit group index between the pen bytes and coordinates.

## Symbol library

The separately saved library has magic `MXCDLIBY`. Its version and
payload length use the same header layout as the drawing. The `SYDF`
record begins with a word-aligned NUL-terminated name, then four
32-bit floats for the local bounding rectangle. The library symbol
contains four ordinary LINE records with coordinates relative to
its fixed point. The first corner of `pad` is (0, 0).

A drawing that places the symbol has a `LIBS` container containing
`LBRF`. Its two word-aligned strings name a library location and
filename. The `SYRF` child maps a 32-bit reference index to a symbol
name. Version 1 `SYMB` placements hold layer and pen, two 32-bit
position floats, four 64-bit matrix components and the 32-bit
symbol reference index. The two instances tested used the identity
matrix. Their DXF export expands each symbol to four lines.

## Raster output

The 72 DPI IFF is an ILBM FORM with one plane and ByteRun1 compression.
The TIFF has a big-endian directory and PackBits compression. Its single
strip uses one continuous stream with a fresh run sequence on each row.
The file omits the StripByteCounts tag. A libtiff reader rejected it,
while direct row decoding consumed the full strip. The IFF and TIFF each
decode all 842 rows and have 249 set pixels.

The first symbol experiment stored the chosen guest volume in the reference.
Reopening the library with an empty path field and then saving a new drawing
made the reference path empty. The `placed` fixtures use this second setup.

The 1.x symbol reference uses marker `ffffff0b`, followed by the
path and name, each NUL-terminated and padded to a four-byte
boundary. Marker `ffffff0d` precedes the referenced symbol name,
and `ffffff0c` ends that library reference. A placement begins with
byte 0a and stores two signed 32-bit coordinates, a 32-byte transform,
and the symbol index. The identity transform in these fixtures uses
`7fffffff 00000000` for both diagonal terms. The reader reports the
legacy transform words as stored.

The `layers` fixture puts the newer layer first in `LYRS`. The
drawing assigned `detail` index 1 and the original layer index 2 at
save time. Their flags are 0x53 and 0x51. The active layer was
`detail`. The line on the original layer still references that
layer's new index.

## Point marks and freehand

The `marks` drawing has three `POIN` records. After layer and pen,
each holds two 32-bit position floats and a 32-bit style field.
The dot uses 1, the cross 2 and the circle marker 4. Neither 1.x
nor DXF exported any of the three markers.

Its elliptical arc is `EARC`. The fields after layer and pen are
centre X and Y, the two radii and two angles. Legacy uses leading
byte 05 and the same fixed-point angles as circular arcs. DXF saves
its outline as a polyline.

A native `POLY` contains the starting point and a 32-bit delta
byte count after layer and pen. The following pairs of floats are
X and Y displacements from the previous point. In this file the
four-byte inner count is excluded from the outer payload size.
The 1.x export uses leading byte 08, an integer start position,
a count in 16-bit words and a two-byte field before the pairs of
signed 32-bit displacements. The reader handles the integer variant
observed here. DXF stores the freehand line as a second polyline.

The plain **Postscript Ausgabe** button writes the operators for the
page followed by `showpage`. For `angle`, the content between the
EPS page marker and trailer matches the plain stream before
`showpage`. The plain stream carries neither the EPS bounding box
nor the drawing title.

## Plot output

The plotter dialog can write HP-GL to a file. In **Plotterparameter**
replace the device name in **Gerät** with a filename and then choose
**Plotten**. The default 0.025 mm plot step gives 40 coordinate units
per millimetre. For `angle`, the plot opens with `IN;SC;`, sets a
11880 by 8400 coordinate window, and uses absolute `PA` coordinates.
The two `PD` runs follow the two lines. The horizontal line spans
4365 plot units, or 109.125 mm. The stream ends with `PG;`.

The 1.x symbol library has the same leading word 2 as a 1.x drawing,
with marker `ffffff07` at offset 4. Inside that library, `ffffff09`
starts a symbol. The name is NUL-terminated and padded to four bytes,
followed by four signed 32-bit bounding coordinates. In the line
entries that follow, the first 16-bit field is 1, then a second
16-bit field and four signed 32-bit coordinates. `ffffff0a` ends
the symbol and `ffffff08` ends the library.

## Found with the one-change drawings (testdata/fine, 2027)

- Typed coordinates are rounded to 0.01 mm before they are stored (20.0254 becomes 20030, 30.5005 becomes 30500). Large values keep float32 precision (250000.5 mm is stored as 250000496).
- `LAYR` flags: 0x01 visible, 0x02 active, 0x50 editable. Seen: 0x53 active, 0x51 other editable layer, 0x01 locked (B off), 0x00 hidden (switching S off also switched B off).
- Pen triple (width, pattern, colour): default (0,0,1); `c3` gives colour 3, `m4` pattern 3, `d4` width 3.
- A moved origin (Neuer Nullpunkt) changes only what is typed and shown: geometry is stored in absolute coordinates.
- At scale 1:50 geometry is stored in real-world micrometres, not paper units.
- A deleted line leaves no record. Polygon segments are stored with start and end swapped, last segment first.
- `GRP ` kinds seen: 0 user group and exploded symbol, 1 rectangle, 2 polygon, 3 hatch, 4 regular polygon, 6 horizontal or vertical dimension, 7 radius, 9 diameter.
- Dimension `MLIN` extra data ends with a u32 end style (0x44 arrows, 0x88 slashes) and a u32 2000, which is the default arrow length of 2.00 mm.
- `SYMB` matrix [[a, b], [c, d]] is row by row: turned 30° gives [[0.866, -0.500], [0.500, 0.866]], scaled 1.5 and 0.5 gives [[1.5, 0], [0, 0.5]], mirrored about a vertical line gives [[-1, 0], [0, 1]] with the position mirrored too. The stored sine and cosine are only good to about 5 decimals.
- In 1.x files the angle of a turned text is the usual 2^30 fraction of a turn (45° is 08000000), followed by the style bytes as in 2.0.
- Reopened in 2.5: 1.x files lose the text font; DXF files lose font, italic, underline, line width, layer visibility and dimension slash ends.
- The 1.x reader does not decode the grouped dimension line (marker byte 0x4d) or whatever marker ffffff0f starts (seen in the exploded symbol).
