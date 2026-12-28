# AutoSketch 5.01 drawing formats

## SKF and SKT

This layout was checked against AutoSketch 5.01's own drawings and templates and the original fixtures described in [the test data README](testdata/README.md). The new SKF files and the SKT template have the same binary framing. AutoSketch's Organize Templates command produced an SKT byte-identical to the source SKF when asked to retain the geometry.

Run the Python 3 reader from this directory.

```sh
python3 read_skf.py testdata/primitives.skf --preview preview.bmp
python3 read_skf.py testdata/line-long.skf
```

The reader inventories top-level sections, exposes the main entity record types and offsets, and reads the model extents, preview, and simple geometry. The preview option writes a BMP as a separate file. It rejects an unknown header, truncated sections and trailing bytes. It does not traverse the additional entity groups, resolve symbol instances, or decode complex entity subtypes.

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

The simple record bodies have a layer string at byte 8, then four bytes, a colour name, eight bytes and a pen style name. Geometry starts 41 bytes after the end of the pen style name in the tested simple records. The default black, solid layer-1 bodies in this corpus start geometry at body byte 75.

| Type | Verified parts of the body |
| --- | --- |
| `SxDbLine` | Two XYZ triples. The two line specimens differ only in the second endpoint's X value as an entity geometry change. |
| `SxDbCircle` | Centre XYZ followed by radius. |
| `SxDbArc` | Centre XYZ, radius, start angle, end angle. The semicircle fixture is centred at (11, 3) with radius 1 and angles 0 to π. |
| `SxDbText` | XYZ insertion point, then numeric text information. In the simple text fixture the font starts 64 bytes after the insertion-point field begins, followed by the text as a second length-prefixed string. Richer text has other layouts. |
| `SxDbPoly` | Record framing is confirmed. The rectangle holds four XY vertices and per-segment information. The reader reports its type and payload size. |

## Exchange files

- **Drafix CAD (.CAD)** is a separate binary export. The specimen starts `0a 74 00 00 00 0b 03 33 30 30` and contains `DOUBLE`, `SHORT`, `5.01`, and a release date as length-prefixed strings. It is not the SKF record layout. The application can read this export.
- **Drafix POR** is textual and CRLF-terminated. The fixture contains `header`, a filename on the second line, application metadata, then `line`, `poly`, `arc`, and `note` records, and `eof`. The circle appears as an arc covering 0 to 2π. The fixture's `note` has a separate text line. The released copy keeps only the basename in the second line.
- **DXF** exports are ASCII. The two selected writer filters correspond to Release 12 and Release 14. **DWG** starts with `AC1014`. LibreDWG read the line, closed polyline, circle, arc, and text directly from the binary DWG.
- **DWF** starts with the old WHIP stream marker `(DWF V00.30)`, followed by ASCII metadata, a binary colour map, and graphics opcodes. In this fixture, points in the binary line, polyline, circle, arc and text records are relative to the previous point. The font is Arial. Exporting from an unnamed drawing loaded from the SKT keeps the DWF source filename empty. [DWF opcode description](https://paulbourke.net/dataformats/whip/)
- **WMF** is an Aldus placeable metafile, with signature `d7 cd c6 9a`. It stores the drawn presentation. Conversion back to editable CAD can change the entity types, scale or text representation.
- **SLB** is an OLE Compound File with the signature `d0 cf 11 e0 a1 b1 1a e1`. The ring library contains a top-level `Version` and `Directory`, a `Ring/Drafix2D` stream and three `Ring/Bitmaps` streams named `Small`, `Medium` and `Large`. The symbol stream starts with the same ten-byte `401` signature as an SKF, followed by symbol data. The bitmap streams are standalone BMPs of 23, 29 and 35 pixels square. The independent preview was taken from the saved `Large` stream.
