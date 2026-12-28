# CADintosh 6.1.1 Classic file format

The evidence is the English PowerPC release dated 2009-08-05 and [the original drawings made in it](../testdata/README.md). Classic Finder type/creator are `FZEI/Fcad` for native drawings, `Fsym/<<<<` in the supplied symbol libraries, and `FVAR/<<<<` in the variable-list fixture. The data forks store the drawing. The separately preserved AppleDouble files carry Finder info and resource forks, including previews. Stationery retains the drawing type and sets Finder flag 0x0800. Opening it creates an untitled drawing.

## Native data fork

These offsets are zero-based and the numbers are big-endian. In this writer, geometry is IEEE binary64 in drawing millimeters, Y up, with angles in degrees. Other versions can differ, as noted for early CADintosh in the shared survey. The checks here distinguish 6.1.1 writer output from older file variants.

| Offset or location | Observed content |
| --- | --- |
| `0x0000` | First eight bytes `00 00 00 10 03 50 09 04`. Treat these as a format discriminator rather than the About-box version. The unsigned word at `0x08` is 20 in the default files and 187 in the drawing with the named print area and view. |
| `0x000c` | A uint32 internal size quantity. It is 0 for empty, 84 for one line, 90 for one arc, and 174 for the line plus circle. Use the record layouts to advance through the on-disk geometry. |
| `0x0014` | UInt32 value 1488 in the examined native files, consistent with the size of the following drawing data block. |
| `0x0018`, `0x0248` | Pascal strings for drawing number and scale label, respectively. The examples store `plate-a` and `1:1`. |
| `0x08a6`, `0x08c6` | HPGL and PICT extents respectively, each four doubles in the order xmin, ymin, xmax, ymax. All zero here with no extent. |
| `0x27d4` | Pascal layer names, all 1024 default names `Layer_0000` through `Layer_1023` in the fixtures. Settings or metadata preceding the table can change its file position. |
| Following the layer names | A uint16 matching the number of inline variables, then a uint16 matching the number of named area/view records for these files. The sole named record starts with Pascal `sheet-crop`, 133 bytes after the name before its extent of four doubles, and ends after the extent. The test adds both a print area and view via one dialog. The subset does not identify which fields distinguish those roles. |
| `0x5456` in most fixtures, `0x5506` in `areas.cad` | Eight observed uint32 geometry counts. The investigated slots in order are lines, arcs/circles, text, dimensions, symbol placements, an untested slot, symbol definitions, and another untested slot. |
| After the entities | Four zero bytes in this fixture set. |

One settings stretch contains nonzero bytes even in an empty drawing. Some resemble old machine code words. It is present verbatim in the supplied fixtures. No meaning has been assigned to that stretch and it is irrelevant to the supported geometry.

### Entity records

The lists are grouped by type. Offsets in this table are relative to the start of each record. Placement and definition counts were checked with one symbol in one drawing. Text and dimension strings are MacRoman Pascal strings.

| Entity | Verified layout |
| --- | --- |
| Line, 64 bytes | Layer/pen/style as uint16 at +4/+6/+8. Doubles X0, Y0, X1, Y1 and scale at +10. Width word 25 observed at +58 for the 0.25 mm default. The 80-to-100 pair changes only one byte in this entity and two elsewhere in the saved display settings. |
| Arc or circle, 70 bytes | Layer/pen/style at +2/+4/+6. Doubles center X/Y, radius, start angle, end angle and scale at +8. Full circle has start 0 and end 360. Width word 25 observed at +64. |
| Horizontal text | Layer at +2. X/Y insertion point at +12/+20, height at +68, and the string at +180, followed by eight bytes in the fixture. `scale ^07` is literal. The separate `^07` and `^52` strings stay stored as codes even when they display as scale and filename. |
| Horizontal dimension | Reference points at +6 and +22 as two pairs of doubles. Four corners of its text bounds begin at +62, and its displayed string is at +190. The test label is `60.0`. The stored coordinates of the box include the entered Y position −10. |
| Symbol instance, 120 bytes in the sole verified case | Layer word at +2. At +38, four pairs of bounding-box coordinates. The first word of the two definition geometry records is `ffff`, while their standalone counterparts have zero there. The placed symbol and the definition are distinct from that geometry. |
| Symbol definition | Four bounds doubles at +0 and Pascal name at +32, then 18 bytes. A scale of 1 appears as a double 10 bytes after the Pascal name ends. Other record fields are unclassified. |

The supplied examples with marker `02 52` or `02 50` open in the application, but have settings from other writer variants. The reader here checks the verified `03 50` family, default layer table and supported record cases. It rejects unknown trailers and count slots. It does not implement all CADintosh entity types or all possible save settings.

## Other formats from the Classic build

- **Symbol library.** `pin-profile.bib` starts `01 02 03 ff`. Directory entry at byte 4 begins with the Pascal name, and the uint32 at byte 24 gives the definition offset, `0x6804` in the one-entry fixture. The definition has the same bounds and name layout as above. After it, the reader verifies the fixture's list marker `ffff`, one counted line and one counted arc, using the same geometry record sizes. The archive’s larger libraries have directory entries at 26-byte intervals, and their index offsets point to the payloads. The reader supports the controlled one-entry case.
- **Variable list.** UInt16 count followed by that many Pascal MacRoman strings, here `WIDTH=100` and `HEIGHT=50`. The separate file stores the definitions as typed, so a reader should preserve the expression spelling and case.
- **DXF.** The default R12 export reports `AC1009`. The entity section contains a LINE and a CIRCLE with original coordinates. The source native file uses layer 1, while the importer can remap layer numbering.
- **IGES.** Units are MM. The global data identifies the exporter and the output filename. The small export has type 410 (view), 110 (line) and 100 (arc), with the arc endpoints equal for the full circle.
- **HPGL.** Coordinates use 40 plotter units/mm in this export. The window shifts the origin. A line from (130,93) to (4130,93) remains 100 mm long, and the radius from (1930,1293) to center (1530,1293) is 400 plotter units. The full circle uses `AA` with 360° sweep.
- **PICT.** Standard 512-byte prefix, 76-byte QuickDraw PICT v2 payload. Bounds are 302×133 at 72 dpi and matching line and oval opcodes can be seen after the header.
- **Reports.** Save Info as and the symbol list are plain MacRoman with CR line breaks. The used symbol list writes name, tab, decimal instance count, CR. A closed Information window gave a zero-byte Save Info as output, while two measurements with that window open gave a populated report.

## Shared drawing model observations

- **Output regions can persist as several independent rectangles for the same geometry.** The pair `areas.cad.BAK` and `areas.cad` proves separate stored HPGL and PICT rectangles and a separately named print area/view. Those areas select output and do not clip objects in the native drawing. The current survey's point 42 concerns viewports on paper, which can have their own transforms and layers. The CADintosh output rectangles describe which extent to send to different destinations. This is a candidate device-specific export-setting property, pending comparison with other formats.
- **Field codes extend existing point 65.** The saved text `^07` displays with the document's scale and `^52` with the actual opened filename, even when an automatic backup is opened instead. The otherwise identical code after a literal prefix stays literal in 6.1.1. Preserve the original string, the data used for substitution, and the distinction between a whole-field code and an embedded substring.
- **Variable lists can travel separately.** The on-disk list stores expressions as Pascal strings. The fixtures do not establish that changing a variable re-evaluates existing geometry. This is evidence for preserving definitions, alongside the survey's existing formula and named-value example.

## Run the reader

```sh
python3 read_cadintosh.py ../testdata/annotation.cad
python3 read_cadintosh.py ../testdata/areas.cad
python3 read_cadintosh.py --library ../testdata/pin-profile.bib
python3 read_cadintosh.py --variables ../testdata/plate-vars
```

The output is JSON. The reader preserves caret strings and reports the geometry it can locate, with symbol-owned linework nested under the definition. It is a fixture reader, so full format support requires further comparisons across builds, non-default settings and object families.
