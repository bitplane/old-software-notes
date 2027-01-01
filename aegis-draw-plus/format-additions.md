# Aegis DRAW Plus 2.01 file formats

The native writer and reader were tested with the Amiga build identified
as Aegis DRAW Plus V2.01 on screen. The archive's three sample drawings
also decoded to their end. The delivered fixtures were made from scratch
and saved by the program.

Run the reader to get structured JSON.

~~~sh
python3 -I notes/tools/read-draw-plus.py testdata/BRACKET
python3 -I notes/tools/read-draw-plus.py testdata/CLIP.part
~~~

## Native drawings and parts

The files tested are ASCII. Numbers use decimal floating-point or integer
text and may be separated by spaces, tabs or newlines. Newlines alone do
not delimit records. Quoted strings can meet an adjacent value without
a space. The observed files end with a space after the final terminator.
The reader reports unexpected tokens, unknown entity types and trailing
data. Strings escape the quote and the backslash with a backslash.

| Starting token | Layout after that token |
| --- | --- |
| 81086 | Four drawing bounds, one integer, one real, quoted drawing name, part table, then drawing entities |
| 81186 | Part header and local entities |

X increases to the right and Y increases up. The four drawing-format
values are written in the order of the Format requester's X, Y, Width
and Height fields. For example, SHEET writes (-10, -5, 180, 105)
for those inputs, whereas NUMEDIT uses the defaults (0, 0, 168, 120).
Changing Format Scale from 1 to 2 changes the second value after
those four fields. The intervening integer remained 0. The quoted
header includes the drawer when one is supplied at save time.

A drawing's part table begins with a signed integer. A value of −1
ends the table. Otherwise the integer is followed by a part header and
a list of local entities. The observed part header has an integer,
a quoted part name, then its four local bounds. A standalone part uses
the same header and list after its magic number, without the drawing's
leading table integer. Each entity list ends at its own −1. The two
successive −1 tokens in GROUPED end CLIP's local entities and then
the part table. Both integer fields preceding CLIP's name were zero.

### Entity records

Every observed entity starts with the type, the size field, four bounds,
and five integer attributes. The size field is constant for each
observed type. The two-point line and the longer freehand path both
have size field 36. The field is consistent with an internal structure
size. It does not match the size of the serialized record.

| Type | Size field | Payload after common fields |
| --- | --- | --- |
| 1 | 36 | Path. Repeated triples of 1, X, Y, followed by 0. Line, rectangle, polygon and freehand all use it. Closed outlines repeat the starting point. |
| 2 | 44 | Circle center X and Y, then radius |
| 3 | 56 | Text anchor X and Y, three real values, quoted text. TAB stores 5, 10, 0 after its anchor. |
| 4 | 56 | Two endpoints, then two real values. BRACKET stores 5, 10 after its endpoints. |
| 5 | 60 | Quoted part name, insertion X and Y, two scale values, angle field and an ending integer |
| 6 | 52 | Arc center X and Y, radius, start angle and end angle. The first-quadrant arc stores 0 and 1.57080, confirming radians for this case. |
| 7 | 52 | Ellipse center X and Y, X and Y radii, then an angle field |

Since the finer test set (`testdata/fine`) the five attributes are known:

| # | Meaning | Values seen |
| --- | --- | --- |
| 1 | Colour index, the position in the 4 x 4 Colors menu | 0 black, 4 green, 5 blue, 7 magenta, 11 yellow, 15 grey |
| 2 | Layer, row x 25 + column | A0 = 0, B0 = 1, A1 = 25, Y9 = 249 |
| 3 | Line pattern, or fill swatch when the filled bit is set | line 0 solid, 1 to 8 as listed in the menu; fill 0 solid to 7 |
| 4 | Line weight | 0 thinnest, 2 default, 3 thickest |
| 5 | Bit flags | 1 filled, 2 smoothed, 8 freehand |

Other facts from that set, by entity:

- **Text** (type 3): anchor, then font width, font height and angle in radians
  (counterclockwise), then the string. Inside the quotes `"` is written `\"` and `\`
  is written `\\`. The Text tool keeps 30 characters. Return on empty text stores
  nothing.
- **Dimension** (type 4): the two picked points in pick order, then font width and
  height. Nothing else is stored: the number is worked out from the points, and the
  Units setting (English, Decimal, Feet) is not in the drawing. When the font is wide
  for the span, both sizes are stored as length / 14 (80 units: 5.71429; 60: 4.28571).
- **Arc** (type 6): start and end angle in radians, always swept counterclockwise from
  start to end. Picking 90 degrees first and 0 second gives a 270 degree arc.
  Across zero the start is the larger number (5.49778 to 0.785397).
- **Edit > Numeric** rewrites coordinates. It adds the angle to text and ellipses and to
  both arc angles. Halving only the width halves a text's font width and moves a
  circle's centre, leaving its radius.
- **Part references** (type 5): a mirrored instance is stored with Y scale -1 and angle
  3.14159. The part's local coordinates are relative to the second corner of the
  Group box. Grouping a part instance with other objects copies its geometry into the
  new definition, so no reference is nested; the old definition stays in the file.
- **Part table**: each definition is `0`, then an integer that was 0 except for the
  definition used up by a second Group (65535), then the quoted name. A definition
  whose last instance was erased is still written.
- **Large numbers are written wrong.** Numbers carry six significant digits
  (`%.6g` style: `100.000`, `5.49778`, `1.23457e+08`), but a value from one million
  to ten million comes out with its last digit gone and no exponent: a Format
  width typed as 1000000 is `100000` in the file and 2000000 is `200000`
  (`format-million`); line ends that should be 1000010 and -1999990 are `100001`
  and `-199999` (`num-far`). A reader cannot tell these from real values.
- **Back** moves the entity to an earlier place in the list (drawn first).
- **Array** writes the copies before the original, last copy first.

The older description follows. The five attributes start with color and layer. Black, blue and magenta
were written as 0, 5 and 7. A0, B0 and B1 wrote 0, 1 and 26,
consistent with a 25-column row-major numbering scheme.
The fourth field is line weight. The default weight is 2 and the
thinnest setting is 0. The third and fifth fields changed with the
pattern and fill settings in STYLE. The fifth field is 2 for the
smoothed path in CURVES. The ASCII path retains the input vertices,
while its bounding box includes the curve's overshoot. The fifth field
is 8 in the freehand path in MARKS. The path point order is the writer's order. The
same magenta line was stored in reverse point order after loading and
saving it as part of BOX.

CLIP's local extents are (−30, 5, −5, 15). In GROUPED, insertion at
(155, 65) translates those extents to (125, 70, 150, 80).
PLACED reuses the same definition at (60, 45). The two scale
values were 1, angle was 0, and the ending integer was 0 in both files.
PARTFORM retains the same local definition but saves a different
insertion, scales of 0.500001 and 0.999996, and an angle of 0.523596
radians for the Numeric area's 30° edit. Grouping an instance flattens it (see the table above).

### Other exports

- **IFF Bitmap** wrote .hpic files with FORM type ILBM. The 640 × 200
  and 640 × 400 exports use four bitplanes and ByteRun1 compression. The image
  includes the drawing window, rulers and status line. The
  application's Open menu has no IFF command. Where the compressed
  BODY data is odd in length, this writer includes a zero padding
  byte in the reported BODY size.
- **Plot** with the HP 7475A driver wrote HP-GL. The tested fit output
  uses SP, LT, PU, PD and PA. Declining **Plot Drawing to Scale?**
  produces fit output. Accepting it on the mixed drawing with the
  default 15 × 10 plot area produced only the trailer, consistent with
  the plotted geometry falling outside that area.
- **Plot** with the other tested drivers uses different command syntax.
  The Epson HI80 fixture uses MA, DA and SP and is framed by DF. The
  Mannesmann PIXY 3 fixture uses M, D and J, starting with B60 and ending
  with H. The HI DMP 52 MP fixture uses AU, AD and P, starting with ;:HA
  and ending with UH. Each is the same EDITBASE drawing fitted to the
  selected driver's page.
- **Part List** wrote a text report with the drawing name and a count
  for each part. It serves as an inventory and contains no geometry.
- **Colors** wrote a 96-byte .hcol resource with FORM type ILBM,
  a BMHD chunk and a 16-entry CMAP, with no pixel BODY. Two saves
  with identical CMAP bytes wrote different values in the unused
  bitmap header. TINT.hcol preserves the original output. Use the
  CMAP contents when comparing the palette across saves.
- **Settings** wrote a separate text resource starting with 111786.
  The saved settings included plotter instructions and default
  drawers. SETBASE and SETGRID differ only in the first two numbers
  of the final line, the X and Y grid settings. Settings and
  palettes are outside the geometry reader.

## Related versions

DRAW Plus 2.01 loaded and rendered the bundled PlotTest, the smeagle
drawing from the separate Draw Plus 2.0 archive, and a test line made
by Amiga DRAW 2000 1.0. The simple DRAW 2000 line uses the same 81086
signature and point records but has a size field of 52, compared with
36 in this version. The sample from the 2.0 disk had a small drawing
format and required scrolling to bring its geometry into view.
