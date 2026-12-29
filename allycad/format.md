# AllyCAD 3.60 DRG (first look, from our test drawings)

Little-endian binary, not compressed. Reader: `tools/drgdump.py`. Checked against the program's Export Macro listings (`../testdata/*.MAC`), which are the ground truth.

**Header stream** (from offset 0): records `u32 size, u32 type, body`, size counts the whole record. The first is type 1, size 428 (`ac 01 00 00 01 00 00 00`), and holds the drawing name and description ("zDSTARTUP", "Standard Default Drawing", date "20261229"). Further types hold line types ("CONTINUOUS"), fonts, units (" m"), layers etc.; the walk ends about 190+ bytes before the end of a one-line drawing.

**Entity data** follows. Entities of one "object" sit inside a group record (type 0x41 'A', 20-byte name field such as "P157" or "BOX"). The reader finds lines and arcs inside by signature; the group header itself is not decoded.

| Record | size | type | layout from record start |
|---|---|---|---|
| line (also points: both ends equal; rectangles: 4 lines) | 60 | 3 | 4 zero bytes; @12 x1 y1 x2 y2 (f64); 4 zero; @48 u32 pen; @52 u16 line type; @54 f32 width (tenths of mm) |
| arc, circle, ellipse | 84 | 4 | @12 start, centre, end (3 x 2 f64); @64 u32 pen; @68 u16 line type; @70 f32 width; @74 f32 aspect; @78 f32 angle |
| text | - | - | string NUL-terminated ("ABC 123"), preceded by the font name in a fixed field; not decoded further |

**Coordinates:** stored f64 = **-100000 x** the value typed/listed (drawing in metres, scale 1:1000, surveyor southern-hemisphere system). So 10 is stored as -1000000.0. Not tested with other scales, units or the Cartesian system: that is the first thing to check (make pairs differing only in Drawing Settings).

A circle has start == end (the point opposite the rim point typed). ELL's "major" is the full axis length.

**Not decoded:** polyline (PLINE/PVERTEX), dimension, text, symbol, hatch/solid records, layer assignment, geometry (`.GEO` beside the DRG holds construction geometry, starts "CECGEOW").

**Other files:** `.BAK` = previous DRG; `.LOK` appears while a drawing is open (left behind if the program is killed). CEX is plain text with numbered records (`035` line x1 y1 x2 y2, `039` circle cx cy r, `037` arc, `036` polyline, `030` pen/type, `075` text).
