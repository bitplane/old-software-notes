# Geometry fixture observations

The native Power Cadd .DWG files can be distinguished from AutoCAD DWG.
The two controlled lines are 212 bytes and both begin with 02. Integer and
float field offsets below are zero-based hexadecimal. The header of these current
build saves occupies 0x9E bytes. For the line tests the file number begins at
0x01, description at 0x10, and revision at 0x4C. Those fields are space padded.
The line/entity framing starts at 0x9E and there are four FF bytes at EOF.

GLINEA and GLINEB contain exactly one element. They differ only at 0xB2–0xB3
and 0xCE–0xCF. The bytes change from 00 00 to 80 3F, the high half of
a little-endian IEEE binary32 value changing from 0 to 1. A display coordinate
computed from the window would fail this equality. Both test lines were
entered as `-2x0y` Enter for the start and `2x0y` or `2x1y` Enter for
the end, in US units at drawing scale 1:1. Thus these line floats are in
inches and are Y-up.

- The entity's first little-endian word is 50, its total byte length. At +6
  are four floats, (min X, min Y, max X, max Y) in these tests.
- The element begins at entity +22. Its prefix in both line fixtures is
  `01 01 0f 00 01 00 ff ff ff ff 1c 00`. The word at element +10 is
  28, its complete element size. Four more little-endian floats at +12
  give (X1, Y1, X2, Y2).
- In START.DWG the 50-byte line entity is followed by one 134-byte rectangle
  entity. The rectangle's 22-byte header precedes four 28-byte line elements.
  Rectangle boundaries are available directly as lines in that one entity.

GBLANK.DWG is the 158-byte header followed directly by four FF bytes.
GCIRCLE.DWG has one 62-byte entity followed by the same terminator. Its
box is (-1,-1,1,1). The 40-byte element has type byte 02 and seven
binary32 values at +12: (1,0,1,0,0,0,1). These fit coincident start
and end (1,0), centre (0,0), and radius 1, respectively.

GELL.DWG has a 74-byte entity with a 52-byte type-05 element. The ten
binary32 fields from element +12 are (2,0,2,0,0,0,2,1,0,1).
The first three pairs fit start, end and centre in the same order as
the circle above. The next pair is the radii, and the last 0 and 1
are consistent with sine and cosine of zero rotation. The saved
entity bounding box is (-2,-2,2,2), conservative for the 2:1 ellipse.

GSPL.DWG has a 76-byte entity with a 54-byte type-06 element. Its
payload begins with a little-endian u16 point count (4), two IEEE
binary32 angles (both approximately π/4 radians), then four XY
binary32 pairs: (-2,0), (-1,1), (1,-1), (2,0). The angles agree with
the default slopes of first and last point pairs, whose headings are
both 45°. The stored bounding box is approximately
(-2,-1.0526,2,1.0296), which extends beyond the point extrema.

GARC90.DWG and GARCRAD.DWG each store the same 90° anticlockwise arc;
the element is again 40-byte type 02. Its start and end pairs are
(1,0) and (0,1); its centre is effectively zero with float rounding
residuals, and its radius is 1. The box is (0,0,1,1).
The four changed bytes at absolute offsets 0xB5–0xB8 are
`01 0f 00 01` in GARC90 and `02 00 01 02` in GARCRAD.
The tool changed width 1→2, colour 16→1, structure 1→2 and layer 1→2.
Colour and structure fit a zero-based index. GLAY2 differs from GLINEA only at absolute 0xB5, element +1,
which confirms the layer byte. The remaining changes fit colour at
+2, structure at +3 and width at +4.
