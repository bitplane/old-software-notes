# DeltaCad 2.4 drawing formats

These observations come from drawings created and saved in the August 1997 Windows build. The supplied OFFICE.DC and symbol libraries were useful comparisons. Offsets are zero-based. The Python 3 reader in [tools](tools/read_dc.py) reads the supported entity records in native drawings and embedded symbol drawings.

## Native DC

The file starts with `4d 43 42 02 04` (`MCB` and the version bytes). The blank default sheet is 349 bytes. Its bytes are also the prefix of the single-object default-layer drawings without text. The default header is followed by top-level object records, then any group definitions. A basic line, circle, axis-aligned ellipse, rectangle or point adds 26 bytes.

Integers are little-endian. Drawing coordinates in the fixtures are signed 32-bit integers in units of 1/10,000. The translated line has the same header and record attributes as the origin line. Only the four stored coordinates change.

| Header offset | Observed contents |
| --- | --- |
| 241 | 32-bit layer count |
| 245 | Layer entries. Each is one byte of ID and 16 bytes for a zero-terminated name |
| 345 plus 17 for each additional layer | 32-bit font count |
| Immediately after the font count | A 64-byte font record in each one-font example. The face name starts 32 bytes into it |
| After the font entries | Drawing records |

The default layer is ID 0. The two-layer fixture has ID 1 for the added layer. Layer visibility and the other header fields need further comparisons. The open, save and export tests used the default sheet or a copy of it.

| Offset within the common record | Observed contents |
| --- | --- |
| 0 | Kind |
| 1 | Line pattern for linework. 0 in the solid line, 1 in the hidden line and 9 in the solid-filled rectangle. This byte selects the dimension variant for kind 5 |
| 2 | Weight. 1 in the normal line and 0 in the thin line |
| 3 | Subtype. See the line and arc descriptions |
| 4 | Color. 0 in the black line and 1 in the red line and point |
| 5 | Layer ID |
| 6 | Stored horizontal span for the tested shapes and lines. A vertical line stores its height here. A point stores 1,000,000,000 |
| 10, 14, 18, 22 | Left, top, right and bottom as signed coordinates |

The line records store extents and an orientation code. Code 0 is horizontal, 1 vertical, `0x12` and `0x3a` rise to the right in the tested files, and `0x13` falls to the right. The tested line records do not establish how to recover the direction in which the user entered the points.

| Kind | Geometry after the common prefix |
| --- | --- |
| 0, point | Its location is repeated in the extents |
| 1, line | Extents and subtype determine the endpoints |
| 2, ellipse or circle | Extents give center and radii. Equal radii make a circle |
| 3, rectangle | Extents give opposite corners. This is one native object and four DXF lines |
| 4, text | 44-byte extension and a counted, zero-terminated string. Length at extension offset 0, font reference at 12, insertion pair at 16 |
| 5, dimension or leader | 52-byte extension and a counted label. See the variants below |
| 9, center-radius arc | Subtype 1 in the test. Nine signed integers and a double follow. The integers begin with center, start and end pairs and two radii. The double is the sweep in degrees |
| 10, rotated ellipse | Subtype 0 in the two tests. The 28-byte extension is three signed integers and two doubles. The first two integers are minor and major radii, the last integer is unresolved, and the doubles are sine then cosine of the major-axis angle. The center is the midpoint of the stored bounds |
| 11, elliptical arc | Subtype 2 in ELLARC. The 60-byte extension starts with center, start and end pairs and major and minor radii as eight signed integers. One more signed integer is unresolved. The next three doubles are axis cosine, minus the axis sine and counterclockwise sweep in degrees |
| 12, polygon | A 32-bit point count and that many signed coordinate pairs. The triangle, four-point polygon and regular pentagon use this representation |
| 14, spline | A 32-bit segment count, the first point and three pairs per segment. These fit cubic control points. Subtype 1 is closed in SPLCLOSE, with the first point repeated as the last endpoint |
| 16, group instance | 28-byte extension with group ID, insertion point, scale, and rotation fields |

### Dimensions

All eight tools tested wrote kind 5 with variant 0–7 in common-prefix byte 1 and zero in byte 3. The extension has a 32-bit byte count at +0, a font reference at +12, three coordinate pairs at +16, +24 and +32, and two angles at +44 and +48. The angles are signed integers in degrees × 10,000. The zero-terminated label starts at +52 and its terminator is included in the count.

| Variant | Tool | First and second coordinate pairs | Angle fields |
| --- | --- | --- | --- |
| 0 | Horizontal | Extension origins | Dimension direction 0°, extensions 90° |
| 1 | Vertical | Extension origins | 90°, 0° |
| 2 | Angled | Extension origins | Dimension direction, normal to the dimension |
| 3 | Angled Angled | Extension origins | Dimension direction, specified extension direction |
| 4 | Arrow | Arrowhead, elbow | Both zero in DIMLEAD |
| 5 | Diameter | Opposite radial endpoints | Both contain the measured direction in DIMPOLAR |
| 6 | Radius | Center, point on the circumference | Both contain the measured direction in DIMPOLAR |
| 7 | Angle | Arc center and end | Start ray and end ray, with a counterclockwise sweep |

The third pair is the label placement in each example. DIMANGLE stores directions of 180° and 53.1301° with a displayed label of 233°. The angle label uses byte `b0` for the degree sign.

### Group instances and definitions

An instance (kind 16) starts with the common 26-byte prefix. Its bounds are in the coordinate space of the containing drawing or group. The extension uses the structure `<Iiidii` with a 32-bit definition ID, two signed insertion coordinates in drawing units × 10,000, a little-endian double for scale, a signed angle in degrees × 10,000, and a final 32-bit transform field. The transform field is 0 for the ordinary instances and 1 for the mirrored instance in GRPXFORM. The corresponding DXF INSERT negates X scale only, before the 27.5° rotation.

After the last top-level object, each group definition starts with a one-byte marker 15, followed by a 32-bit ID and 32 bytes for a zero-terminated name. This marker has a different layout from regular objects. Its member records run until the next type-15 marker at a record boundary or the end of the drawing. Read records to locate the boundaries. The value 15 can also occur inside geometry or names. A group can contain instances that refer to other definitions.

In GROUP.DC the instance of definition 2 sits at (2, 0.625). Its four member records use coordinates relative to that point. Adding that insertion position to the local coordinates gives the original plate geometry in PLATE.DC. GRPCOPY adds a second instance of the same ID. GRPXFORM changes only that second instance and leaves its definition intact. GRPNEST adds a second definition which contains an instance of the plate at local (0.5, 0.375) and a short line. OFFICE.DC also uses repeated instance IDs followed by one definition per name. Its extract-group-data example in the bundled help confirms the insertion coordinates.

The reader exposes top-level objects as `objects` and, when present, definitions as `groups` keyed by ID. Each group instance has a `group_id` that resolves to a name and local-space `objects` in `groups`. The JSON represents IDs used as map keys as strings. Coordinates of members stay local, and repeated instances share their definition.

The first copy of a short layer name included variable bytes after its terminator. A 15-character name plus its terminator filled the field. Some first-run font data had unexplained bytes after the face name. Regenerating the one-font drawings in a fresh editor process gave zero padding. A longer group name also removed bytes left after the shorter name. The collected fixtures are those later saves.

## DXF

The files are ASCII group-code pairs with CRLF. Tested output uses POINT, LINE, CIRCLE, ARC, TEXT, POLYLINE, VERTEX, SEQEND, SOLID, BLOCK and INSERT records. The hidden line uses `HIDDEN` and the red line uses color index 1. The current named layer is included in the layer table and used by its object.

The outline rectangle and triangle become lines. The identical filled rectangle becomes one SOLID. The tested full ellipses become polylines with 16 vertices, and the elliptical arc becomes a polyline with five. The open spline becomes three straight chords and the closed spline becomes four. Horizontal, vertical and both angled linear dimensions become two SOLIDs, four lines and a text label. The angle has ARC entities as well as lines, SOLIDs and text. The leader becomes two lines and text, with its arrowhead omitted. The group exports use a named BLOCK for each definition and an INSERT for each placement, including an INSERT inside a BLOCK for the nested group.

## Symbol library

The signature is `Sym`, followed at byte 3 by a 32-bit entry count. Directory entries begin at byte 7. Each contains a 32-bit label length, a 32-bit absolute payload offset, and a label of that length in the form `section<TAB>name<NUL>`. In LINEBOX.SYM the label is 17 bytes and the payload starts at byte 32. The installed libraries use the same directory layout with up to 130 entries in the tested set.

Each payload starts with a 32-bit length that counts the following 24-byte prefix and embedded MCB drawing. In the tested symbols the prefix is six signed coordinates, in the order base X, base Y, left, top, right and bottom. The bounds exceed the geometry by 0.02 units on each side. The embedded drawing starts at payload offset +28.

After the embedded font table is a 32-bit record count. It counts ordinary objects, group-definition markers and member records. In FIXTURE.SYM, Assembly / Nested plate counts nine records, one root instance, two type-15 definitions, and six records in their member lists. Construction / Line and box has two ungrouped objects. The application reordered the directory and payloads by label when Assembly was added to the existing Construction section.

## Read a fixture

Run `python3 -I notes/tools/read_dc.py testdata/GROUP.DC` from the DeltaCad results folder. For a single-symbol library such as `testdata/LINEBOX.SYM`, it emits the drawing directly as before. For a multi-symbol library it emits a `symbols` array with section, name and drawing for each entry. The reader reports an error if a drawing includes an unsupported entity. It reads native DC and SYM.

The native reader was derived from these 2.4 files. Some bundled drawings use further header and entity variants. Other DeltaCad releases need separate checks.

## Fine drawings (testdata/fine): corrections and additions

These replace the older statements above where they differ. The reader has them all.

**Header.** Offset 5: double drawing scale. 13, 17: int32 initial view X, Y; 21: double view scale (0 = fit all). 29: seventeen doubles: line thickness thin, normal, thick (thin is negative when Actual Thickness is chosen), then dash and gap for phantom, centre, hidden, cutting and stitch, break gap, break width, variable length min and max. 165: int32 arrow length. 173: double arrow length to width ratio. 181: five int32: extension line gap, extra extension, text gap, horizontal leader, short arrow. 201: int32 scale with view scale. 205: current layer ID. 209: layer visibility, one bit per layer (seen with up to three layers). Lengths are x 10,000 where int32.

**Fonts.** 64-byte records: int32 weight at +16 (400 book, 700 bold), name at +32. A text or dimension picks one by a 0-based index at extension +4.

**Line subtype.** Bits 0-1: 0 horizontal, 1 vertical, 2 rising, 3 falling. Bits 2-4: minor/major slope in eighths (capped at 7); bit 5: steeper than 45 degrees. Bit 7 (0x80): arrowhead on the left (or bottom) end; bit 6 (0x40): on the right (or top) end. A line does not keep the pick order otherwise.

**Arcs** (kind 9 and elliptical, kind 11). Geometry is always counterclockwise from stored start to stored end. Subtype 1: entered that way. 2: entered clockwise, so the first pick is the stored end. 0: made by Create Radius.

**Text extension** (44 bytes): +0 length, +4 font index, +8 width (wrap width for Multi Line), +12 line count, +16 insertion, +24 extra character spacing, +28 extra line spacing, +32 angle in tenths of a degree, +36 size in points x 1000, +40 flags (0x10 left, 0x30 centre, 0x50 right, 0x70 full, 0x80 multiline; low bits change with the insertion anchor: top right gave 0x04, middle centre 0x0a). Typed line breaks are LF; the program's own wraps are NUL.

**Dimensions.** Subtype 1 is used by the 3'-2 3/8" format (label holds \\FR(3/8) codes). Weight byte 2 goes with Parallel to Dimension.

**Records.** Erased objects are not kept. Z-order changes move records. A point's pattern byte is not meaningful.

**DXF in 2.4.** Import overflows above about 21,474.8 units.
