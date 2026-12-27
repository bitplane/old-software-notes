# UltraDesign 1.0 UVW and ULB

`tools/read_ultradesign.py` reads a native file and reports its attributes, line segments, ellipses, text and chunk offsets as JSON. It is a standalone Python reader. Unknown object chunks are listed by tag and size. It checks each chunk size against its parent and checks the counted record lengths.

## Container

Drawings and the two supplied libraries start with `FORM`, a big-endian 32-bit chunk size and the form type `2DOF`. Each chunk has a four-byte tag and a 32-bit payload size followed by the payload. An odd-sized payload has one extra byte before the next header. A form has a four-byte type before its child chunks.

| Location | Contents |
| --- | --- |
| `2DOF` | `LIMS` view and drawing settings, `PALE` palette, `DIME` dimension settings |
| `FORM ATTR` | One `GRPI` per group, `LYER` per layer, `PENS` per pen and `TXST` per text style |
| `FORM OBJE` | `VECT` line batches, `CIRC` ellipse batches and `TEXT` records in the tested files |

The saved blank drawing has an `OBJE` form with no children. Attribute IDs start at 1. In each tested table record the ID is at payload offset 2 as a big-endian u16, and the name starts at offset 4. Use the first zero byte as the name terminator. The checked objects use the corresponding IDs in the tables. The supplied hatch-pattern drawing has sibling groups under its root. Its group parent and sibling fields remain to be checked with a second original pattern.

## Numbers and objects

Coordinates and ellipse parameters use six bytes, a big-endian signed 16-bit exponent `e` followed by a signed 32-bit mantissa `m`. The value is `m × 2^(e−31)`. In the line pair, both starts are (35, 28), both end X values are 105, and the end Y value changes from 28 to 42. Only its six-byte number changes in the line record. These coordinates increase right and up. The tests used millimetres.

| Record | Fields |
| --- | --- |
| `VECT` | Big-endian u32 count, then 32 bytes per line. Four u16 values hold a raw flag word, group ID, layer ID and pen ID. Four six-byte numbers give X1, Y1, X2 and Y2. |
| `CIRC` | Big-endian u32 count, then 50 bytes per ellipse. The same four u16 values come first. Seven six-byte numbers give centre X and Y, two radii and three angle parameters. |
| `TEXT` | X, Y and angle at offsets 4, 10 and 16. Five u16 values at 22 give style, group, layer, pen and string length. The string starts at 32. Two bytes follow the counted string in the tested files. |

The mixed drawing saved a rendered ellipse centred at (263, 154), with radii 37 and 10. The angle fields were 0, approximately 2π, and 0. This agrees with a full sweep in radians. An original word at (165, 120) comes through as the string `Panel`. The bracket adds `TAB` on layer 2 and pen 2. The meaning of the other flag bits, the order of nonzero ellipse angles, and the remaining dimension and hatch settings still need checks. The `DIME` chunk is present even in the empty drawing.

The reader traversed the new native drawings, the four supplied UVW drawings and both supplied ULB libraries. The supplied files stayed with the workshop material. The native saves contain bytes after attribute name terminators and other remnants in attribute records. One pen record contained part of the tag and contents of the preceding layer record. Attribute tails and padding changed on resave. Starting with a fresh drawing and fewer attributes still produced the remnants. The original native captures are in the fixture set. Its README gives offsets for representative name remnants.

## Interchange

CADVerter V1.0(44) reads UVW and writes DXF and ILBM PIC. The bracket DXF had fourteen `LINE` entities and one `TEXT` entity. It kept the text string and the two layer names. Look at the entity values as well as the preview when checking a round trip. For example, the bracket DXF wrote colour 0 for its entities and layers.

The native bracket pen table puts the `Mark` palette index 6 at offset 36 in its `PENS` record. In the tile, `GRPI` offset 42 is the parent ID and offset 48 is the first-child ID. Offsets 44 and 46 agree with the next and previous sibling IDs in the supplied pattern drawing. The text style record holds the stroke font name at offset 36.

The witness example adds two ordinary lines in `VECT` and a `TEXT` record storing `15.13`. The solid example adds one 30-byte `HATC` chunk before the same line and text records. The solid mode byte at offset 2 is 1. Group, layer and pen at offsets 6, 8 and 10 are 2, 2 and 1. The other bytes and the association with the following outline need more checks.

The mixed DXF stores the ellipse as an `INSERT` of a unit-radius `ARC` block at (263, 154), with X and Y scale factors 37 and 10. Both exported ARC angles are close to zero. CADVerter drew the closed ellipse on import. It rendered the imported lettering differently from the native drawing. The solid and witness DXFs are byte-identical. The patterned and unfilled bracket DXFs are also byte-identical.

## UHAT hatch-pattern library

The original tile exported to `hatch-tile.uhat` with one pattern named `Tile` and the library name `hatch-tile`. The converter used a child group for the pattern, the four `Boundary` lines for its tile and the two `Hatch` strokes for the pattern.

The four-byte signature is `69 2f 00 0a`. Each pattern begins with a 166-byte header. The first field is the big-endian u32 pattern ID. After a four-byte field that was zero, two 40-byte fields hold the pattern and library names. The six-byte numbers from offset 88 give the tile height, four X values, four Y values and two origin coordinates. A big-endian u32 at offset 154 gives the size of the packed point stream after the header. A final 166-byte header has ID zero and no point stream. The terminator repeats fields from the former pattern, including its size, so stop on the zero ID before using its size.

The tile reads back with height 12, the four input boundary vertices in clockwise order, origin (33, 43), and four point words. Bit 31 is set on the two stroke starts in this file. The lower coordinates agree with the point offsets divided by the height and scaled into fixed-width fields. The reader reports the raw words while the other flag bits and rounding rule remain open. The supplied hatch library has 42 pattern headers and reaches the same zero-ID terminator at the end of the file.

The patterned bracket adds an 88-byte `PATT` attribute. It holds an ID at offset 2, the library name at offset 4 and the pattern name at offset 44. The 30-byte `HATC` record has mode byte 2 and pattern ID 1 at offset 12. The corresponding field is zero in the solid fill. Patterned geometry reopened with `hatch-tile.uhat` in the hatch drawer.

The same six tile segments and attribute IDs are in the UVW and ULB. Some low bytes of the `VECT` flag words changed between those two saves despite unchanged geometry and attributes. The reader exposes the raw words so callers can avoid depending on the unstable bytes.

## Arc and clip comparison

`edit-base.uvw` and `edit-arc.uvw` have the same four lines and `GAGE` lettering.
The latter adds a `CIRC` record for a center of (130, 48), radii of (24, 9)
and angle values of approximately (1.171281, 2.734740, 0). The ellipse UI had
nonzero start and end angles and zero rotation, so these establish the order
as start angle, end angle, rotation. **Clip Buffer → Save** wrote just that
record and the attribute tables in `edit-clip.uvw`. The arc values and
attribute IDs match those in the full drawing.

## PasteUp composition and plot streams

V1.0(44) writes a text `.upu` with a `*BEGIN SETUP` block followed by a
`*BEGIN PASTEUP` block. The first holds the driver reference, default
device, plotter preset, limits, step sizes and sheet dimensions. The
second repeats `VIEWFILE`, `ORIGIN`, `ROTATION`, `SCALE` and `FLAGS` for
each pasted view. The second origin in `layout.upu` is about (88.9, 76.2)
mm for the (3.5, 3) inch entry in PasteUp. Its second `SCALE` value is
1.0 for both views. The `.upd` output can be partial. The tested
preset contains only `COMMENT` and `SHEET` inside the setup block and
loads with the appropriate driver already active.

All five plot captures contain the same 43 pen-down segments. The two
PostScript drivers use `ml` for moves and `rl` for relative line segments
in tenths of a point. The printer stream has form and device control
bytes around its PostScript. The HPGL capture uses absolute `PU` and
`PD` pairs. The Roland driver writes absolute `M` moves and relative
`I` draws, and the DMPL driver uses `AU` and `RD` respectively. The
last three contain driver initialization and completion commands.
