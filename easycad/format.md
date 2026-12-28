# EasyCAD for Windows 4.02, 4.07, 4.11 and 4.50 ECW

These are the formats identified by the file headers in the EasyCAD 4.07 demo's fourteen installed drawings. Twelve headers say 4.02. SAMPLE and EXETER say 4.07. The 4.07 demo disables saving. The first pass used the supplied drawings, the live display, and comparison with the FastCAD 32 record layout. The guide follow-up verified a 4.11 sample in the 4.50 distribution and made [original 4.50 fixtures](drawings/README.md).

[ecw4.py](tools/ecw4.py) reads the record chain and reports JSON. Add `--records` for offsets and decoded geometry. It uses the standard library and makes no changes to a file.

```sh
python3 -I ecw4.py --records SQUARE.ECW
```

## Checked record structure

- The file begins with 128 bytes. The ASCII version string starts at byte 0. Bytes 0x41–0x43 are CR LF SUB, byte 0x44 is 0x0e, byte 0x45 is 0, and byte 0x7f is 0xff in all fourteen drawings.
- The first record starts at 0x80. Its first word is a little-endian length, including the word itself. Use `length & 0x1fff` to find the next record. A zero word ends the file. All fourteen chains end exactly at EOF.
- The upper bits of the length word carry additional information. In EXETER, the 0x2000 bit is set on 189 records, including ordinary lines, elliptic-arc candidates and symbol records. The reader reports the bits with each record. The records' meaning in the drawing hierarchy still needs checking.
- Byte 2 of a record is its type. For type 0, byte 3 is the table number. The word at byte 4 usually repeats the table's length. Table 18 in SAMPLE is 22 bytes long and has 254 in that word, so advance by the initial record length. A word at byte 6 is an item count in several tables. For instance, table 1 in SQUARE contains two 58-byte style records following the eight-byte header, and table 2 contains two 70-byte entries. The latter includes the layer name displayed for the drawing. The meaning of every entry field remains open.
- This structure differs from FastCAD 32 5.x, which uses 32-bit record lengths, type at byte 4 and a 24-byte common entity header. Use a separate decoder for the ECWin 4.x record bodies.

## Geometry read so far

Offsets below are from the beginning of a record. All coordinates and angles here are little-endian 32-bit floats. Angles are in radians. The reader reports individual records at their stored coordinates. Grouping, symbol transforms, line and fill styles, visibility, and text layout still need a rendering pass.

| Type | Record | Geometry |
| --- | --- | --- |
| 1 | Point, 18 bytes | x and y at byte 10 |
| 2 | Line, 26 bytes | Start x and y, end x and y, from byte 10 |
| 3 | Path | Curve kind at byte 11, step setting at 12, start and end parameters at 13 and 17, LE point count at 21, closure bit 0x80 at 23, and x/y pairs from 25 |
| 5 | Text | Insertion x/y, height, stretch, angle and spacing from byte 12, three flag bytes at 36, NUL-ended text from 39. The reader decodes the bytes as Windows-1252. The file's code page and special text modes still need checking. |
| 6 | Circle, 23 bytes | Centre x/y and radius from 11 |
| 7 | Arc, 31 bytes | Centre x/y, radius, start and sweep from 11 |
| 8 | Ellipse, 31 bytes | Centre x/y, major radius, eccentricity and inclination from 11 |

SQUARE gives a direct check against the display. The closed path is the square from (0,0) to (4,4). It has four stored points and a range from 0 to 4. The lines are the two diagonals. The circle has centre (2,2) and radius 2. The arc is centred at (0,0), with radius 0.75, start 0 and sweep π/2. Both the square and arc are green, the circle is red, and the two lines are blue. Their record byte 3 holds 1, 2 and 3 respectively. The local palette selection therefore matches these first three entity colour numbers.

SAMPLE shows type-3 records with a closed outline and several curve kinds. Curve 0 is straight in SQUARE. The other curve numbers and the effect of trimmed parameter ranges need visual checks in this version. A type-5 record in SAMPLE holds an external text filename, so the reader exposes flags and the stored string without resolving files.

The first ellipse in SAMPLE has a centre of (6.055,3.480), major radius 1.405, eccentricity 0.402 and inclination 117.031° in `LIST`. The five stored floats agree to the display precision. The circle and arc that follow confirm the layer word at offset 4 and the group word at offset 8. The circle was in group 3 and the arc was in group 4. The word at offset 6 matches the style index for the solid lines and curves checked.

The reader walks 17,340 non-table records and decodes seven geometry types. The original samples suggest elliptic arcs (9) and additional dimensions (26/27). The 4.50 fixtures below identify linear dimensions (12), wide paths (13), multipolys and components (17/255), and symbol records (28/29). The reader lists any such record by type, offset and length. Some of these records belong to larger objects, so this is a record count.

## Files and private material

The installer list includes fourteen ECW sample drawings and one supporting text file. The sample headers and binary records were examined in the local copy. Some drawings contain long text labels, and some fixed-width records have nonzero bytes beyond the first NUL. No sample files or extracted labels are included here. There are no native files from the practice drawings to audit or reopen.

## Original 4.50 fixtures

The 4.50 files have the same 128-byte header structure and word-length chain, with version 4.50 in the signature. The bundled 4.50 SAMPLE has a 4.11 signature and also passes the chain and core-entity checks. The reader accepts those explicitly identified versions. These fixtures give isolated examples for several earlier candidate record types.

| Evidence | Observation |
| --- | --- |
| BRKT450 and GRID450 | The horizontal dimension is one 62-byte type 12 record in each file. Eight LE floats at offsets 18–49 hold the two measured points followed by the two dimension-line ends. The float at 14 agrees with the displayed 8 and 5 respectively. |
| CURV450 | The type 3 path's curve byte at offset 11 is 3 for Bézier, 1 for Cubic B-Spline and 2 for Parabolic Spline. Bézier stores start, first control, second control, end. The input order in the program is both ends, then both controls. |
| DETL450 | Wide path and wide polygon are type 13 records, 42 and 50 bytes respectively. The ellipse's field labeled eccentricity in LIST holds approximately .46666655, close to the .7 / 1.5 ratio of the minor and major radii. The ordinary arc sweep is approximately π/2, and the text's angle field is approximately π/6. |
| HOLE450 and FILL450 | The separate outline and circles become a 13-byte type 17 record with three successive type 255 components. The LE word at offset 10 of the type 17 record is 3. Component subtype 0 at byte 3 is the polygon and subtype 2 identifies each circle. The two circle components store LE x, y and radius floats from offset 4. |
| SYMB450 | There is one type 28 definition header, then the definition's two entities, a type 29 terminator and three type 28 references. The named type 28 records have the NUL-terminated name starting at byte 59 and a flag byte at offset 58, 1 for the definition and 2 for the references. The four-float blocks at 10, 26 and 42 contain the rotation matrix rows and X/Y translation for these inserts. |
| PART450 and PRTI450 | Write Part shifts coordinates by the supplied origin. Each of the two inserted parts in PRTI450 gives its three component entities the same group word at offset 8. The two group IDs are 1 and 2. |

The text report still lists these compound records by type and offset. The first-pass decoder does not calculate rendered symbols, dimensions or filled regions.

The BRKT450 DXF export is ASCII with BLOCKS and ENTITIES sections and no version header in this output. Its two circles retain their decimal coordinates and radii. The dimension is lowered to component graphics. The corresponding Windows Metafile begins with the Aldus placeable header and bounds (0,1055) to (5010,3955), with 1000 metafile units per inch. The Apple LaserWriter print stream is one PostScript page with device EOT bytes, as generated by the Windows driver.
