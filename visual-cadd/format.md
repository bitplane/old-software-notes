# Visual CADD 1.2 and 2.0.4 drawing records

This description comes from byte comparisons of the [original fixtures](../testdata/README.md), opening them in 2.04, and an independent read of the version 1.2 HOUSE drawing. [The Python reader](read-visual-cadd.py) uses the standard library and exports JSON. It keeps property payloads and unexplained entity bytes available for further work.

```sh
python3 notes/read-visual-cadd.py testdata/line.vcd testdata/line-y6.vcd
python3 notes/read-visual-cadd.py --summary testdata/*.vcd testdata/bracket.vcs testdata/part.vca
```

## Drawing header

At offset 0 is an array of 20 little-endian unsigned 32-bit offsets. Indexes are zero-based below. Some section boundaries repeat when the preceding section is empty.

| Index / byte offset | Observation |
| --- | --- |
| 0 / 0x00 | 0x50, the version and identifier block. |
| 1 / 0x04 and 2 / 0x08 | 0x70 in the examined files. The settings region starts here. |
| 3 / 0x0c | Start of the definition/table region after drawing settings. 0x1c82 in the plain 2.0.4 fixtures, 0x1c78 in the shipped 2.0.1 default, and 0x169a in the 1.2 compatibility sample. |
| 4 / 0x10 and 5 / 0x14 | The range covering the embedded definition in `symbol.vcd`, 0x1c82 through 0x1d39. These offsets coincide in the 2.0.4 drawings with no embedded symbols. |
| 6 / 0x18 | Start of the top-level entity stream. |
| 7 / 0x1c | End of the top-level entity stream. Equal to file length in the checked fixtures and the 1.2 HOUSE sample. |
| 8 to 19 | Other boundaries for the pre-entity setting and resource tables. The empty 2.0.4 fixture has complete tables despite having no drawing entities. Entries 12 to 19 are zero in the checked 1.2 file. |

The 2.0.4 identifier block starts with ASCII `2.0.4\0Visual CADD Drawing V`. The 2.0.1 file has the analogous `2.0.1` string. The 1.2 sample begins `1.2\0al CADD Draw` at 0x50. The string suffix differs there, so searching for the full 2.x signature misses a valid older drawing.

The settings region contains a saved drawing bounding box. A header difference between two otherwise similar drawings can also be view state. The coordinate comparison for the line pair uses its actual entity records. Both files have the same 22,141-byte length and a line at 0x5634. In their line records, only the final Y double differs. The first point is (1,2) in both, the second is (7,5) and (7,6) respectively. The rest of the file contains differing settings bytes, so the two files should be compared structurally.

## Entity framing

Each entity starts with `u16 type, u16 size, u16 word, u16 count`. Its end is `start + size + 6`. The last two words vary with entity type. For ordinary geometry, `count` gives the number of XY pairs starting at offset 8. Each coordinate is an IEEE 754 little-endian double. The resulting points use drawing units. A point count alone does not identify the construction method or the control-point ordering.

The property count follows the points. Each common property begins with the five little-endian `u16` values `tag, size, index, 0xaaaa, payload_size`. Its end is `start + size + 6`. Payload starts at byte 10. Preserve any bytes between the stated payload and the computed end. Text and attributes can have dependent data in that region. The fixtures have a final zero word after the property records.

| Entity type | Verified contents |
| --- | --- |
| 1 | Two line endpoints. |
| 2 | Three points on the arc, in traversal order. |
| 3 | Center and a circumference point on the tested two-point circle. |
| 5 | Cubic Bézier. The UI took both endpoints first, then both controls. The file stores start, first control, second control, end. |
| 6 | One standalone point. |
| 7 | Symbol instance. One insertion point. Property 9 starts with a 32-byte NUL-terminated definition name and contains placement parameters. |
| 8 | Text. One insertion point. Property 2 carries lettering settings and the string data. `text.vcd` contains `HELVET` and `SPAN`. |
| 9 | Linear dimension in the tested 2.0.4 drawing. Four XY pairs for the measured endpoints and the placement point twice. There are seven tagged properties for styling and settings, including dimension text. |
| 13 | Fill. An area with its own boundary entity list. The 1.2 compatibility drawing also uses this record type for filled areas. |
| 14 | Hatch. The tested record has an embedded boundary and tag 10 with the `ZIGZAG` pattern name. |
| 15 | Attribute entity as written to the standalone `.VCA` present here. |
| 19 | Rectangle contour, four XY pairs without repeating the first. Property 0x20 carries a flag word with value 1 in the tested rectangle. |

Tag 0x21 occurs on every new object. Its payload length is 17 in the 2.0.4 fixtures and 8 in simple old line records. The first value varies with the drawn appearance, and the 2.0.4 samples have a sequence number at payload offset 8. The one-change pairs below give the layer, colour, width and line type mapping.

Hatch (14) and fill (13): after the 8-byte header, a `u16` loop count, then for each loop a `u16` member count and that many whole entity records, then the property count and properties. `HATCHISL` and `FILLISL` have two loops.

## Symbols, attributes and styles

- Definitions lie between header offsets 4 and 5, one after another. `SYMNEST` has two, BRACKET and OUTER, and OUTER holds a type-7 record. Only definitions that the drawing uses are written.
- `symbol.vcd` isolates one definition and one placement. The definition ranges from offsets 0x1c82 through 0x1d39. It has a 16-byte name field, 17 further bytes, a `u32` child count, then two ordinary type-1 records. The one-placement top-level stream is separate and references the name `BRACKET`. The reader reports that embedded layout when the whole observed definition range matches it.
- A standalone `bracket.vcs` begins with bytes `02 00 3a 00 00 00`. The three unaligned `u32` values at byte 6 are 278, 278 and 280. The directory name begins at 0x3a, a second name at 0x5e, entity count at 0x80, and entity data at 0x84. Two line records end at 278, followed by two zero bytes. The bundled 2.0-era VCS tutorial files show the same outer structure. Extra header words and multiple-definition files still need checking.
- `part.vca` is a single type-15 record, 178 bytes. It contains a name `PART` and one field with text `ID` and default `BRACKET`. The reader exposes its tags and raw field data.
- The 130-byte `text-style.sty` contains the text settings and the `HELVET` vector font name. The style file was loaded in Visual CADD. An all-category save also included Windows application paths, so the fixture uses the Text category by itself. This reader concentrates on geometry and record framing and leaves the style stream uninterpreted.

## Other output formats

`line.gcd` starts with an internal Generic CADD 6.0 identifier. Both AutoCAD files report `AC1009` (R11/R12). The DXF is ASCII with CRLF line ends. `line.wmf` is an Aldus-placeable Windows metafile. Its declared WMF records finish at byte 118 including the placeable header, followed by zero padding to 1,046 bytes. `line.plt` is a short HP-GL device stream. It selects pen 5, moves to (25,1362), then draws to (10174,6437) in plotter coordinates. The separate rendered previews verify that each output represents the source line.

## Records shown by one-change pairs (2.04, [testdata/fine](../testdata/fine/README.md))

The reader decodes these into `decoded`. All numbers are little-endian; offsets are into the property payload. Angles are radians in the file.

### Tag 0x21, every object (17 bytes)

`u16` colour at 0, layer at 2, line type at 4, line width at 6, `u32` object number at 8 (counts up, can skip).

The drawing's current colour, layer, line type and width are `u16` at file 0xaa, 0xac, 0xae, 0xb0. The last symbol name used is a string at 0x4c9. The corner doubles of the saved extents are about 0x80 to 0x8f (by position only).

### Entity types and their points

| Type | Object | Points |
| --- | --- | --- |
| 2 | arc | three points on it, in order. A2 (centre, start, end) is stored the same way |
| 3 | circle | centre, point on it, whichever command made it |
| 4 | ellipse | four: the two ends of the first axis, then the two ends of the second (checked with uneven axes, `ELLIPSE2` and, turned, `ELLROT`; the DXF export is a `POLYLINE`) |
| 9 | linear dimension | the two measured points, then the placement twice |
| 10 | angle dimension | vertex, first ray, second ray, placement |
| 11, 12 | radius, diameter dimension | centre, point on circle, placement twice |
| 17, 20 | curve (CV), continuous Bezier (BC) | a chain of cubics: 4 points, then 3 for each further segment |
| 18 | elliptical arc | the ellipse's four, then start, a middle point and end |
| 19 | contour (rectangle, polygon, continuous line) | the corners; tag 0x20 `u16` is 1 closed, 0 open |
| 21 | leader | the typed points, last one the side of the text |

A double line is two type-1 lines. Erased and undone objects leave no record in the drawing section (`ERASED`, `UNDONE`).

Coordinates are inches whatever the entry unit: `LINEMM`, typed in millimetres, has the same line as `BASE`.

### Text, tag 2

| Offset | Type | Meaning |
| --- | --- | --- |
| 3 | u8 | 1 vector font, 0 TrueType |
| 4, 12, 20, 28 | f64 | height, width factor, rotation, slant |
| 36 | u16 | weight: 400, bold 700 |
| 38 | u8 | italic |
| 40 | char | justification `L`, `C`, `R` |
| 41 | 32 bytes | font name |
| 73 | u8 | 24, 30, 26 in the left, centre, right files; meaning not known |
| 79, 87 | f64 | character spacing (0.2), line spacing (1.5) |
| 95 | u8 | 1 proportional, 0 monospace |
| 97 | u8 | underline |
| 99 | f32 | aspect |
| 103 | u8 | filled |

After the payload, inside the property: `u16` 1, `u16` byte length, then the string in Windows-1252 with CR LF between lines.

### Other properties

| Tag | On | Read |
| --- | --- | --- |
| 9 | symbol instance | 32-byte name, one byte, then f64 rotation (33), X scale (41), Y scale (49). A mirror is a negative scale |
| 10 | hatch | 32-byte pattern name, one byte, f64 angle (33), f64 scale (41) |
| 5 | dimension | f64 text height at 0; prefix and suffix strings follow the payload |
| 6, 25 | dimension arrows, leader arrow | u8 arrow type, f64 angle, f64 size |
| 3 | dimension and leader | lettering, with the font name `engineer`; not decoded |

Still not decoded: tags 4, 7, 8 and 22 of dimensions, and most of the settings and tables.

The reader walks all ten original VCDs to their declared entity end. It also walks the version 1.2 [DiscMaster house](https://discmaster.textfiles.com/view/6129/WINDOWS95_1.bin/utils/vis_cad/vcadd.1/HOUSE.VCD) through all 5,176 top-level records and to the exact end of its 384,993 bytes. The separate version 2.0.1 default file has an empty stream and reopens successfully. Failed structure checks produce a positioned error. Optional and unknown properties are preserved as hex, and the reader does not render curves or dimensions.
