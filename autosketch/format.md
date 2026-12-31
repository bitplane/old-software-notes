# AutoSketch 5.01 drawing formats

## SKF and SKT

This layout was checked against AutoSketch 5.01's own drawings and templates and the original fixtures described in [the test data README](testdata/README.md). The new SKF files and the SKT template have the same binary framing. AutoSketch's Organize Templates command produced an SKT byte-identical to the source SKF when asked to retain the geometry.

Run the Python 3 reader from this directory.

```sh
python3 read_skf.py testdata/primitives.skf --preview preview.bmp
python3 read_skf.py testdata/line-long.skf
```

The reader inventories top-level sections, exposes the main entity record types and offsets, and reads the model extents, preview, and simple geometry. The preview option writes a BMP as a separate file. It rejects an unknown header, truncated sections and trailing bytes. It reads layers, the first saved view and the entities inside symbol definitions, but does not decode dimensions, fields definitions or drawing variables.

### Top-level framing

All sizes and numeric values below use little-endian byte order. Offsets are zero-based. A string is a one-byte length followed by that many bytes, with no terminating NUL. The reader interprets these bytes as Windows-1252. This was tested with ASCII text and names.

1. The ten-byte format header is `0a 00 00 00 00 0b 03 34 30 31`. The final three bytes spell `401`. This identifies the files tested here, including SKF and SKT. It is distinct from the version `300` in the Drafix CAD export.
2. Numbered sections follow. Each begins with a 32-bit tag and a 32-bit byte count followed by exactly that many data bytes. A single 32-bit zero tag terminates the numbered list.
3. Named sections follow. Each begins with a 32-bit payload byte count, then the length-prefixed name and the payload. The count **excludes** the length byte and name. A single 32-bit zero count ends the file.

| Section | Observations |
| --- | --- |
| Tag 1 | Always 56 bytes in the inspected files. Six IEEE doubles give the minimum and maximum X, Y and Z model coordinates, then two 32-bit fields. The two line fixtures isolate the change from maximum X=7 to X=8. The trailing fields are not interpreted. |
| Tag 2 | Optional preview. In the tested files this is a BMP with a 256×188, 4-bit indexed image. Standalone BMP readers expect the length field at byte 2 to include the 14-byte file header, whereas AutoSketch wrote a value 14 bytes short. The reader corrects that field in the extracted BMP only. The blank SKF and some blank templates omit this section. |
| `Drawing Variables` | Drawing options and metadata, with individually tagged values. Some are typed strings, some are numbers. The payload was left opaque. |
| `Layer`, `Field`, `Color Palette`, `Scene` | Named definitions and display information. Fields and scenes are optional. The palette contains RGB-like four-byte entries. |
| `Entity List` | A group stream. The first group in the observed files is `Main`. Other named groups may follow. |
| `Report` | The final named section in the checked files. With no report it contains four zero bytes. |

### Main entity records

The entity-list payload starts with an observed 16-bit layout value, then the length-prefixed group name `Main`, a 32-bit group field, and a 32-bit entity count. The group field is zero in the fixtures. The count is 0 in the blank file, 1 in the line files, and 5 in the primitives drawing. Each record begins with a length-prefixed type such as `SxDbLine`, then a 32-bit byte count and the body. This count allows unknown class records to be skipped. Geometry in the simple bodies is stored as IEEE double values in inches and radians, even if the drawing displays other units.

Every entity body starts with the same property header. Offsets run on from each other because the strings vary in length. All 80 drawings in `testdata/fine/` decode this way.

| Field | Type | Notes |
| --- | --- | --- |
| body 0 | 8 bytes | zero in all files |
| layer | string | body 8 |
| colour index | i32 | 0 black, 1 red. -1 is By Layer, and then no name or RGB follows |
| colour name, RGB | string, 3 bytes + 1 zero | omitted when the index is -1 |
| width | u32 | 0 thinnest; `thick.skf` has 2 |
| line style | string | `Solid`, `Short Dash` |
| style scale | f64 | 1.0 |
| style index | u32 | 0 solid, 1 short dash |

Count the rest from the byte after the style name (S). S+20 is a u32 pattern mode: 0 none, 1 solid, 2 hatch. Mode 1 adds a colour-name string and 4 bytes of RGB. Mode 2 adds the pattern name string and 44 bytes: f64 entity scale, f64 entity angle in radians, 24 zero bytes, u32 pattern number (Iron 1, Plastic 4). Hatch spacing is not there: it is drawing-wide, an f64 in `Drawing Variables` whose last bytes are at payload offset 691 (0.25 to 0.5 in `hatch-spacing05.skf`). Call the added length X. S+24+X is a u32 count of database fields, S+28+X a u32 class (1 line, 2 polygon and text, 6 insert). Geometry starts at S+41+X when there are no fields. A field starts at S+37+X: name string, 15 bytes (type, width, others), value string; 4 more bytes then precede the geometry. Only one string field was tested.

Strings are a length byte and Windows-1252 bytes. From 255 bytes up, the length is `ff` and a u16 (`text-long.skf`, 303 characters). Geometry is in f64 inches and radians whatever units are displayed.

| Type | Geometry, from its start |
| --- | --- |
| `SxDbLine` | start XYZ, end XYZ |
| `SxDbCircle` | centre XYZ, radius |
| `SxDbArc` | centre XYZ, radius, start angle, end angle. Counterclockwise, the end may exceed 2π: an arc from 270° to 90° is stored as 270° to 450° whichever way it was drawn |
| `SxDbPoly` | u32 vertex count at +44. The vertices, 3 f64 each, are the last bytes of the body. Rectangles, polygons, polylines, ellipses (36 vertices) and curves all use it |
| `SxDbText` | point XYZ, character width, height, angle, second angle (all f64), 8 bytes, font string, text string, u32 justification (0 left bottom, 2 right bottom, 4 centre centre). Lines of a multi-line text are separated by CR LF |
| `SxDbInsert` | point XYZ, scale XYZ, rotation, normal XYZ (all f64), symbol name string, 1 byte. A mirror is a negative X scale |
| `SxDbMarker` | position XYZ, then more doubles |
| `SxDbDimLin` | only the points are decoded: a font string at +40, then 71 bytes after its end, then XYZ of the first measured point, the second, and the dimension line's position. One type covers horizontal, vertical, rotated and aligned |
| `SxDbDimAng` | the same place: both ends of the first line, both ends of the second, then the position |
| `SxDbDimDia`, `SxDbDimOrd` | not decoded. Radius, diameter and centre marks all use `SxDbDimDia` |

A leader is not one object: it is saved as a marker, a polyline and a text. Draw → Hatch over two rectangles saves an insert of a generated symbol (`Hatch46801`) whose lines are in the definitions.

### Other sections

- `Symbol Definitions` (only when the drawing uses a symbol): a count or version u16, then name string, u32 size and the definition, whose entities have the normal records, relative to the base point. A definition that no insert uses is not saved.
- `Layer`: u16 `01 00`, then for each layer a name string and 17 bytes. The second of those bytes is the state: 0 current, 1 editable, 2 background, 3 masked.
- `Scene` (saved views): u16, name string, u32, then the window as 4 f64. `Field`: u16, name string, type byte, u16 width, more bytes.
- `Drawing Variables`: a u16 version (3; older files have 2), then one entry for each setting until a zero number: u32 number, u8 kind, 3 more bytes, value. The kinds are 1 and 2 (i32), 3 (f64), 4 (string), 5 (2 f64), 6 (6 f64) and 9 (2 i32). In version 3, settings 3 and 4 have a name string after the value, and 0x48, 0x60, 0xC5 and 0xC9 are only a string. Known numbers: 1 current colour, 2 current width, 0x1E length unit shown (0 inches, 3 metres), 0x20 and 0x9C digits of lengths and angles, 0x28 page, 0x49 scale, 0x5A spacing, 0x8F paper.

## Exchange files

In `testdata/fine/`, the PORt exports keep the geometry but their reopened solid fills show black: the two red and blue squares lose their colours.

- **Drafix CAD (.CAD)** is a separate binary export. The specimen starts `0a 74 00 00 00 0b 03 33 30 30` and contains `DOUBLE`, `SHORT`, `5.01`, and a release date as length-prefixed strings. It is not the SKF record layout. The application can read this export.
- **Drafix POR** is textual and CRLF-terminated. The fixture contains `header`, a filename on the second line, application metadata, then `line`, `poly`, `arc`, and `note` records, and `eof`. The circle appears as an arc covering 0 to 2π. The fixture's `note` has a separate text line. The released copy keeps only the basename in the second line.
- **DXF** exports are ASCII. The two selected writer filters correspond to Release 12 and Release 14. **DWG** starts with `AC1014`. LibreDWG read the line, closed polyline, circle, arc, and text directly from the binary DWG.
- **DWF** starts with the old WHIP stream marker `(DWF V00.30)`, followed by ASCII metadata, a binary colour map, and graphics opcodes. In this fixture, points in the binary line, polyline, circle, arc and text records are relative to the previous point. The font is Arial. Exporting from an unnamed drawing loaded from the SKT keeps the DWF source filename empty. [DWF opcode description](https://paulbourke.net/dataformats/whip/)
- **WMF** is an Aldus placeable metafile, with signature `d7 cd c6 9a`. It stores the drawn presentation. Conversion back to editable CAD can change the entity types, scale or text representation.
- **SLB** is an OLE Compound File with the signature `d0 cf 11 e0 a1 b1 1a e1`. The ring library contains a top-level `Version` and `Directory`, a `Ring/Drafix2D` stream and three `Ring/Bitmaps` streams named `Small`, `Medium` and `Large`. The symbol stream starts with the same ten-byte `401` signature as an SKF, followed by symbol data. The bitmap streams are standalone BMPs of 23, 29 and 35 pixels square. The independent preview was taken from the saved `Large` stream.
