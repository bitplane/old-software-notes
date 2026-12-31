# JustCad 4.00 binary file formats

These layouts come from files written by Jon Hoke's Windows JustCad 4.00.
The [fixture catalogue](testdata/README.md) links each file to its reopened
display. The [Python reader](read_justcad.py) reads JCD, JCA, JCH and JCM
files from this set with no dependencies. The older
[default-line reader](read-lines.py) still provides its original JSON output.

```sh
python3 read_justcad.py testdata/radius.jcd
python3 read_justcad.py testdata/mixedshape.jca
python3 read_justcad.py testdata/stripe.jch
python3 read_justcad.py testdata/parallel.jcm
```

All tested binary scalar fields are little-endian. A string consists of a
`uint16` byte count and that many bytes, with no terminator or alignment
padding. Empty strings occupy two zero bytes. The fixtures are mostly ASCII. The angular dimension contains a degree
sign at byte value `b0`, consistent with Windows-1252, which the reader uses.

## Units and orientation

Drawings have 12 native units per inch, with Y increasing downwards. In
JSON and DXF, (x, y) is ((x/12, -y/12)) in inches. For example, the
detached line in `line.jcd` has native endpoints (1635, 975) and (3075,
975), which equal (136.25, −81.25) and (256.25, −81.25) in DXF.
The same transform matches the other four lines in `line-box.dxf` to
the precision of its coordinates. Lengths are divided by 12 without a sign
change. JCA and JCH coordinates are local to an insertion point or tile.
JCM uses a signed transverse offset relative to the placement direction.

## JCD drawing header

The first entity follows two strings after a fixed 86-byte prefix. The
default empty numeric-display string and the 13-byte font name
`MS Sans Serif` put the first entity at offset 103. A two-byte display
code moves it to 105 with the same font. There is
no magic or entity count in the observed header. Parse records through EOF.

| Offset | Size | Observed meaning |
|---:|---:|---|
| 0 | 4 | Float32 default text height. Changed from 48 to 144 when **Text → Size** was set to 12 inches. |
| 4 | 4 | Float32 dimension arrow size. Default 48, or 4 inches. Changed to 84 when set to 7 inches. |
| 8 | 4 | Float32 arrow style. Closed 1, Open 2, Slash 3. |
| 12 | 4 | Float32 text justification. Left 0, Right 1, Centre 2. |
| 16 | 4 | Float32 fractional-inch dimension tolerance. Default 0.125. A 1/32-inch setting wrote 0.03125. |
| 20 | 4 | Zero in these captures. |
| 24 | 4 | Float32 underlined text flag. 0 off, 1 on. |
| 28 | 48 | Zero in these captures. |
| 76 | 4 | Win32 COLORREF for the current pen, bytes red, green, blue, zero. Aqua is `00 ff ff 00`. |
| 80 | 2 | Working layer number. `layername.jcd` to `layerwork.jcd` changes 1 to 0. |
| 82 | 2 | Current line style. `stroke-solid.jcd` to `dashline.jcd` changes 0 to 1 here and in the line's record. |
| 84 | 2 | Value 24 in these captures, including after adding a layer. |
| 86 | variable | Numeric-display string. Empty with Feet and Inches, `2f` with 2 Place Feet. |
| After the first string | variable | Default font string. |

The header describes current settings as of a save. Individual entities
carry their own layer, color and style. `layerwork.jcd` and `layerhide.jcd`
are byte-identical, although layer `profile` was hidden in the second
save. Both reopen with the layer visible. Ortho, text, Associate and hatch angles,
hatch scale and Snap % were changed in memory. The saved header did not
contain those changed values.

## JCD drawing records

Records comprise an 86-byte prefix and two consecutive strings. With two
empty strings the length is 90 bytes. Text, dimensions and layer labels
increase the length by exactly the byte count of their strings. The recorded
offsets below are relative to each entity.

| Offset | Field |
|---:|---|
| 0–75 | Type-specific numeric slots, predominantly float32 with several float64 angles. |
| 76–79 | COLORREF. The paired layer-0 strokes change aqua (`00 ff ff 00`) to red (`ff 00 00 00`). JustCad's DXF lists aqua as color 3 and red as color 4. |
| 80–81 | Layer number. The coincident lines in `circle.jcd` are on layers 0 and 1. |
| 82–83 | Line style code. Solid 0, dash 1, dot 2, dash-dot 3, dash-dot-dot 4, all verified. DXF writes them as CONTINUOUS, DASHED, DOT, DASHDOT and PHANTOM. |
| 84–85 | Entity type code. |
| 86 onward | Two length-prefixed strings. For text and dimensions these are label and font. For a layer-name record they are name and an empty string. |

| Code | Record | Numeric slots by byte offset |
|---:|---|---|
| 1 | Line | 0, 4 start X/Y, 8, 12 end X/Y. 16, 20 can hold the midpoint, initially zero in a freshly saved line and populated after reopening. |
| 2 | Circle | 0, 4 centre X/Y, 48 radius. 8, 12 can contain the leftmost point after reopening. |
| 3 | Arc | 0, 4 centre, 8, 12 start, 16, 20 end, 24, 28 midpoint on the sweep, 48 radius. The fixture's start is east and its end south, and its northwest midpoint identifies the 270° counterclockwise sweep. Float64 52 and 60 are start and end angles in radians, counterclockwise from east with wraparound. |
| 4 | Ellipse | 0, 4 an endpoint of the major axis, 8, 12 centre, 16 minor-to-major axis ratio. The fixture has semiaxes 68.75 and 37.5 inches. |
| 5 | Point | 0, 4 position X/Y. |
| 6 | Text | 0, 4 insertion X/Y, 8 height. 24, 28 repeated the insertion in the tested left-justified text. 48 is consistent with measured text width. |
| 7 | Orthogonal dimension | 0–15 measured points, 16–31 dimension-line endpoints in reverse correspondence. 32, 36 are near the label anchor, 44 is the arrow length. |
| 8 | Radial dimension | 0, 4 circle centre, 8, 12 shoulder, 16, 20 shoulder end, 24, 28 arrow tip. 44 is arrow length. |
| 9 | Leader | 0, 4 arrow tip, 8, 12 elbow point, 16, 20 horizontal shoulder end. |
| 10 | Angular dimension | 0, 4 vertex, 8–23 one point on each measured ray, 48 radius of dimension arc. Float64 52 and 60 give the start and end angles in radians. |
| 25 | Layer name | Float32 at 0 stores the named layer plus 2 in the fixtures. Values 2, 3 and 4 name layers 0, 1 and 2, respectively. The layer-number slot at 80 is zero for either entry. |

### Pens

The COLORREF at 76 names the pen. DXF group 62 is the pen number.

| Pen | 1 blue | 2 green | 3 aqua | 4 red | 5 purple | 6 brown | 7 yellow | 8 white |
|---|---|---|---|---|---|---|---|---|
| value | `0x00ff0000` | `0x0000ff00` | `0x00ffff00` | `0x000000ff` | `0x00ff00ff` | `0x000080ff` | `0x0000ffff` | `0x00ffffff` |

### Text

* Float64 at 52 is the text angle in **degrees**, counterclockwise (30 in
  `testdata/fine/text-30deg.jcd`). Arcs use radians in the same place.
* The point at 0, 4 is the top left of left-justified text. Text turns about it.
  DXF puts the baseline one stored height below: insertion (200, −200),
  height 20 gives DXF (200, −220).
* For centre and right text, 0, 4 is the computed left start, not the clicked
  point (180.31 and 156.69 for a click at 200). DXF group 10 repeats this start,
  group 72 is 1 (centre) or 2 (right), and group 11 is 200.71 and 201.63.
* DXF text height (group 40) is two thirds of the stored height.
* Return ends one record. Several lines are separate records, here 22 inches
  apart at height 20. An empty entry writes no record.
* A typed string of about 225 characters was stored as its first 99.
* Accented characters are Windows-1252 bytes.

Slots that a type does not use may hold leftovers from earlier drawing (see
`testdata/fine/text-left.jcd`, offsets 32–47). Do not read them.

Deleted objects are not kept: `ell-deleted.jcd` is one 90-byte record shorter
than `ell.jcd`. An empty drawing is the 103-byte header alone. Circle by centre
and by three points write identical files. Hiding a layer changes no byte.

Editing text or its font can move its record to the end of the stream. Compare
the geometry and text strings when matching records across a pair.
The `point.jcd` to `palatino.jcd` pair keeps both AB labels and changes
one font from `MS Sans Serif` to `Palatino Linotype`. The variable second
string grows four bytes. `layername.jcd` to `text-edit.jcd` changes one
label from AB to ABAB3 while keeping its insertion and font.
`layernames.jcd` adds the name `frame` for layer 0 to that drawing.
The reader includes the raw numeric prefix and
type code for unassigned fields and leaves unrecognized entity types as
records with raw data.

## JCA Associate

A JCA has no drawing header. The two captured Associates use the JCD
record framing and type codes shifted by +10. Coordinates are relative to
the creation reference. `box.jca` has four type-11 90-byte lines. Its
reference is the top-left vertex, subject to float rounding at that
point. It spans about 407.455 by 376.396 native units. `mixedshape.jca`
contains types 11 through 16, including two variable-length text records
with different fonts. The filenames supply the names shown in the
Associate list in these captures.

## JCH hatch

The observed JCH line and circle records have 70 bytes plus the length of
the pattern name, with no file header. A line begins with two endpoint
pairs as in JCD. A circle starts with centre X/Y and its radius is at
float32 offset 40. Float32 offsets 32 and 36 give the tile width and height.
The hatch's stroke is local to the upper-left corner of the tile. Offsets
60 and 64 hold COLORREF and style, 66 holds type 1 for line or 2 for circle,
and 68 starts the pattern-name string. In `stripe.jch` that string is
`tripestripe`. Its tile is approximately 123.955 × 8.815 inches and
contains a 120-inch horizontal stroke. `ringtile.jch` has a circle and a
horizontal segment. Both records repeat the same 78.111 × 71.663-inch
tile dimensions.

An arc (type 3, `testdata/fine/arctile.jch`) has the centre at 0, start point at
8, end point at 16, midpoint of the sweep at 24, radius (float32) at 40, and
float64 start and end angles in radians at 44 and 52, counterclockwise. These
are the JCD arc fields with the radius and angles 8 bytes earlier. The name
string is the pattern name given at Create.

## JCM multiple lines

The observed JCM has no file header. Each entry uses 28 bytes plus its
name length. Float32 offset 0 is the signed lateral offset, followed by
16 zero bytes in these fixtures. Offset 20 holds COLORREF, 24 the line style, and 26 begins the name. `parallel.jcm` has two 36-byte
entries named `parallel`. Their offsets are −295.5637 and 0 native units,
corresponding to a 24.6303-inch separation when drawn. Their order follows
the saved definition. `twopens.jcm` confirms these fields with an aqua
dashed line at −18.0664 inches and a red dotted line at zero. Its 7-byte
name makes each record 35 bytes.

## DXF comparison

`mixed.dxf` begins with a HEADER and `$ACADVER` = `AC1009`. Its ENTITIES
section contains 49 LINE, one CIRCLE, one ARC and three TEXT records, all
with layer group 8 set to `clay`. Circle (487.5, −113.75), radius 40,
and arc (212.5, −192.5), radius 42, start 0°, end 270°, agree with the
native file. Ellipse perimeter and dimension strokes account for the
exploded lines. The radius label `3'-4"` is TEXT, as are both AB labels.
The standalone PT is absent from the DXF entity list.

After reopening the same DXF in JustCad and saving a temporary JCD,
the reader reported 48 lines, three text records and one circle. The
only circle was centred at (461.4555, −250.2618), the first ellipse segment's
start in the DXF, and inherited the original arc's 42-inch radius. The
original circle and arc were absent. This confirmed the discrepancy seen
on screen.

For the import probes, start with a copy of `line-box.dxf`. Change only
the `AC1009` value to `AC1015`, or prepend the two-line group-999 comment,
to reproduce the version and HEADER-position tests. Both variations
opened with the five lines intact. For the layer probe, change the first
entity's group-8 value to `LEFT` and the other four to `RIGHT`. An immediate
JCD resave had all five entities on JustCad layer 0.
