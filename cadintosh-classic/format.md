# CADintosh 6.1.1 Classic file format

The evidence is the English PowerPC release dated 2009-08-05 and [the original drawings made in it](../testdata/README.md). Classic Finder type/creator are `FZEI/Fcad` for native drawings, `Fsym/<<<<` in the supplied symbol libraries, and `FVAR/<<<<` in the variable-list fixture. The data forks store the drawing. The separately preserved AppleDouble files carry Finder info and resource forks, including previews. Stationery retains the drawing type and sets Finder flag 0x0800. Opening it creates an untitled drawing.

## Native data fork

These offsets are zero-based and the numbers are big-endian. Geometry is IEEE binary64 in millimetres **on paper**, Y up, angles in degrees: at drawing scale 1:10, a line typed as 800 long is stored as 80 with scale 0.1 in its record (`testdata/fine/scale-1-10.cad`). Real size = stored / scale. Established from the files in `testdata/fine/`.

| Offset or location | Observed content |
| --- | --- |
| `0x0000` | `00 00 00 10 03 50 09`, then `00` (files of 31 December 2026) or `04` (the 29 December set, made in another Mac). |
| `0x0008` | uint16, 20, 45 or 187 in different sets. |
| `0x000c` | uint32, grows with the entities (0 empty, 84 one line); probably their size in memory. |
| `0x0018`, `0x0248` | Pascal strings: drawing number, scale label. |
| `0x08a6`, `0x08c6` | HPGL and PICT areas, each xmin, ymin, xmax, ymax doubles. |
| `0x27d4` | 1024 Pascal layer names, `Layer_0000` to `Layer_1023` by default. |
| after the names | uint16 inline variable count, uint16 named area count (a named record: Pascal name, 133 bytes, 4 doubles). |
| 126 bytes further (`0x5456` by default) | 8 uint32 counts: lines, arcs/circles, texts, dimensions, symbol instances, X-lines, symbol definitions, hatches. |
| then | records in this order: lines, arcs, texts, dimensions, instances, X-lines, hatches, **definitions**; then 4 zero bytes. |

A deleted object leaves no record. A rectangle is four lines. Copies are stored newest first. The lines and arcs of a symbol definition are in the line and arc lists with group word `ffff`.

### Records (offsets from the start of each)

| Record | Layout |
| --- | --- |
| Line, 64 | group, end symbols (`0x10` arrow to end, `0x30` circle), layer, pen, style as uint16 at +0..+8; x0, y0, x1, y1, scale doubles at +10; RGB as 3 uint16 at +52; width in 1/100 mm at +58. |
| Arc/circle, 70 | group, layer, pen, style at +0..+6; cx, cy, r, start, end, scale at +8; RGB at +58; width at +64. Arcs run counter-clockwise from start to end; a circle is 0 to 360. |
| Text | group +0, layer +2, pen +4, catch point +8 (6 bottom left, 4 centre), frame byte +10 (`40` rectangle, `80` item number circle); x, y at +12; angle +44; inclination +52; height +68; double +76 (1.0, or 1.00076 after the Text dialog was confirmed); QuickDraw font id +84 (0, 22 Courier, 2002 Charcoal); MacRoman Pascal string +180, then uint32 0, uint32 n, n bytes. Size 180+1+len+8+n. Notes and item numbers are this record. |
| Text box | As text, but at +180 a uint32 length and the text (CR between lines), then uint32 0, uint32 22, a TextEdit style scrap (count and one 20-byte style). |
| Dimension | group, layer, pen at +0..+4; two points at +6 and +22; text box corners from +62; Pascal label at +190 (`Ø` diameter, `R` radius, `°` angle). Size 190+1+len. One record per span of a chain or multiple dimension. The kind byte is not identified. |
| Instance, 120 | group +0, layer +2, `ffff` +4; x, y at +6; angle +22; x scale +30 (negative = mirrored); four bounds corners from +38; drawing scale +102; y scale +112. |
| X-line, 78+16n | group, layer, pen, style at +0..+6; type at +10 (0 polyline, also closed and N-agon; 1 Bezier; 2 spline; 3 markers; 11 ellipse; 12 rounded rectangle); three parameter doubles at +18 (ellipse: start and end angle; rounded rectangle: corner radius); point count +42; scale +56; RGB +66; width +72; points from +78. A closed polyline repeats its first point. Ellipse and rounded rectangle points are the four corners of the rectangle. |
| Hatch, 80+34m | group, layer, pen at +0..+4; angle +6; distance +14 (grey: 11 for 50 %, 5 for 20 %; material and pattern: 1); type +22 (`fffe` lines, 0 material, 1 grey, 2 pattern); bounds +24; island index +56 (`ffff` none, so m = 1; else m = index+2); scale +58; RGB +68; width +74; contour m×34 from +78: uint16 `ffff` (circle), centre x, y, radius x, y. Only circle contours were made. The material and pattern names were not located. |
| Symbol definition, 62 | bounds at +0; Pascal name in a 20-byte field at +32 (rest of the field is junk); `ffff` at +52; scale at +54. |

## Other formats from the Classic build

- **Symbol library.** `pin-profile.bib` starts `01 02 03 ff`. Directory entry at byte 4 begins with the Pascal name, and the uint32 at byte 24 gives the definition offset, `0x6804` in the one-entry fixture. The definition has the same bounds and name layout as above. After it, the reader verifies the fixture's list marker `ffff`, one counted line and one counted arc, using the same geometry record sizes. The archive’s larger libraries have directory entries at 26-byte intervals, and their index offsets point to the payloads. The reader supports the controlled one-entry case.
- **Variable list.** UInt16 count followed by that many Pascal MacRoman strings, here `WIDTH=100` and `HEIGHT=50`. The separate file stores the definitions as typed, so a reader should preserve the expression spelling and case.
- **DXF.** Hatch lines are not exported and a spline becomes a polyline of its own points (an ellipse is sampled, 341 vertices). The default R12 export reports `AC1009`. The entity section contains a LINE and a CIRCLE with original coordinates. The source native file uses layer 1, while the importer can remap layer numbering.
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

The output is JSON. It reads all native files in `testdata/` and `testdata/fine/`; inline variables, renamed-area layouts beyond one, and contours other than circles are not covered. The reader preserves caret strings and reports the geometry it can locate, with symbol-owned linework nested under the definition. It is a fixture reader, so full format support requires further comparisons across builds, non-default settings and object families.
