# BeckerCAD ST native files

Both Abacus releases tested, 1.2 and US-1.29, write the same `"BCAD V1.2"` CAD signature. The number in the program's About box and the number in the drawing header describe different things.

`read_beckercad.py` reads CAD drawings, SYM symbol files and BeckerCAD vector FNTs. It reports every declared slot, with the original integer columns, all header lines and the spare slot. `--svg` draws straight lines, freehand and hatch strokes, and conics in an approximate uniform-weight preview of the valid layers. Dimensions and character slots are described in JSON. The reader requires only Python 3.

```sh
python3 notes/read_beckercad.py testdata/LINE129.CAD --svg line.svg
python3 notes/read_beckercad.py testdata/advanced/BOXHATCH.CAD
python3 notes/read_beckercad.py testdata/advanced/LAYERON.CAD --svg layer2.svg --layer 2
```

## CAD header and arrays

The header is 16 CRLF-terminated lines. The line numbers below are one-based. The binary section starts immediately after the 16th CRLF. Search for exactly that many line breaks and then stop treating the file as text.

| Line | Meaning and evidence |
| --- | --- |
| 1 | Literal `"BCAD V1.2"`. |
| 2, 3 | Quoted font paths for fonts 1 and 2. Empty is `""`. Forward-looking readers should preserve their bytes and resolve relative resources under a caller-supplied CAD directory. |
| 4 | Page-format code. Default A4 was 4. The vendor's `LATHE` and `APARTMEN` use 12. |
| 5 | Observed 0. |
| 6 | Number of logical object slots. An empty document has 0. Slots with type 0 still count. |
| 7–9 | Layer or drawing settings. Fresh data has `1,1,10`. Adding layer 2 changes line 8 to 2. Individual object layers are in binary column 10. |
| 10–12 | Metres represented by one coordinate step, quoted unit label with leading space, then display units per metre. Default mm is `1.0E-06`, `" mm"`, `1000`. The APARTMEN sample uses `0.0001`, `" feet"`, `3.2786`. |
| 13, 14 | Observed `0,1`. |
| 15 | Opaque. A private re-save of the bundled COLUMBA changed 65518 to 171 while the other header lines and the entire binary section stayed byte-identical. |
| 16 | Binary length in bytes, exactly `48 × (count + 1)` in the tested files. |

The binary data is **columnar**. There are twelve consecutive arrays of big-endian signed 32-bit integers. Each array has `count + 1` entries. If the first binary byte is at `B`, column `c` of object `i` begins at `B + 4 × (c × (count + 1) + i)`. Access columns 0–11 and logical slots 0–`count-1`. The extra slot is padding or stale memory, including complete old geometry in some files. A single-object file can look like it has 64-bit coordinate fields because each real 32-bit value is immediately followed by the extra slot's value. The blank drawing still carries 48 binary bytes, all zero in BLANK.CAD.

Rows from known fixtures and all three unique bundled CAD examples establish these assignments.

| Zero-based column | Meaning |
| --- | --- |
| 0 | Type code. See below. |
| 1, 2 | The start, center or text insertion position for the types below. Coordinates increase right and down from the paper's upper-left origin. |
| 3, 4 | Line end XY, ellipse radii X/Y, or character size and code. |
| 5, 6 | Arc start and end in whole degrees. The line and character records in bundled files also contain values here. SOLID was drawn just after clearing an ellipse drawing and has the ellipse's end angle in its line row. Use these columns according to the row type. |
| 7 | Pen/style code on ordinary drawables. The low two decimal digits form the width index, and hundreds give the pattern index. SOLID and DASH differ only here, 2→102 with the same 0.35 mm pen. Index 0 is hairline. Indices 1–4 map to 0.25, 0.35, 0.5 and 0.7 mm according to the US-1.29 README. Dimensions can use this column for a geometric value. |
| 8 | Type-specific value. The linear-dimension rows in APARTMEN have stored length here. |
| 9 | Group code. 0 is common on ungrouped drawables and nonzero IDs can collect multiple members. |
| 10 | Numbered layer. The two lines in LAYERON.CAD carry 2 and 1. Type-0 entries with a zero layer also occur. |
| 11 | Flag of unknown general meaning. Adding hatch to BOXPLAIN.CAD flips this column to 1 for the four unchanged boundary lines. Its value is 0 on the 24 new hatch strokes in this comparison. |

Drawing coordinates are integer micrometres on paper. For instance, LINE129.CAD has raw endpoints `(57592,40736)` and `(176990,121505)` and CIRCLE.CAD accepted an exact typed center of (80, 60) mm and contains `(80000,60000)`. Changing measurement scale from 1:1 to 1:2 in MEASBASE/MEAS2X doubles header field 10 and leaves the binary coordinates unchanged. For model-space metres, multiply raw integers by field 10. For the program's display unit multiply again by field 12, which can be a rounded conversion constant. Preserve the integers before conversion.

- **0** occurs for empty or inert slots, sometimes with nonzero other columns and coincident endpoints. The renderer skips them and the reader keeps their raw data.
- **1000** is a straight line with start and end. BOXPLAIN.CAD has four lines with closed matching endpoints.
- **2000** is the common circle/ellipse/arc primitive. Columns 1–4 are center X/Y and radii X/Y. CIRCLE.CAD has matching radii 30 mm, ELLIPSE.CAD has 35 and 20 mm, and both have a 0→360 span. Partial arcs have the same primitive even when the end angle exceeds 360; see below for a start larger than the end. Angles are measured from the right toward increasing paper Y. ARC and EARC contain 218→381 for the same visible upper sweep. The drawing tool's position readout uses counterclockwise angles. An independent comparison against the live COLUMBA rendering also agreed with the positive-Y orientation. A private copy of the original ARC fixture with only the two angles patched to 0→0 reopened as one dot at its rightmost point.
- **17** is a freehand stroke segment. The eight segments in TOOLS.CAD use the same endpoint columns as lines. Each segment after the first starts at the previous segment's end, and all eight share group code 2.
- **18** is a finished hatch stroke in the tested rectangle. Its coordinate fields work like a straight line. BOXHATCH.CAD stores 24 vertical strokes taken at nearly 5 mm spacing. They share group code 2 and the four boundary edges still have group code 0.
- **50** is a single character, with position in columns 1–2, height in 3 and character code in 4. TXTADD writes `TEST` and `LABE` as eight rows, with 10,000 in column 3 for the selected 10 mm height and 10,000-step insert positions within each line. Group code separates the two lines. Keep glyph codes as well as characters, since the font editor can assign different strokes to the same key.
- **3000** is a dimension. DIMS has six such slots on layer 1. Column 5 identifies the cases tested, 0 and 1 automatic linear on opposite sides, 2 diameter, 3 manual linear, 5 radius, and 10 angle. The reference points are in columns 1–4. In the diameter example they are opposite ends and column 8 stores the radius, so a 53.4 mm annotation has 26,689 here. In the angle example columns 6–7 carry the common corner. A manual horizontal dimension stores callout endpoints 107.458 mm apart but column 8 reads 112,374, so column 8 alone cannot determine the text. End marks, dimension style and exact rendering rules are open.

The independent native checks include the line files from both versions, exact typed circle and ellipse files, verified hatching and layered pairs, and every installed bundled drawing. APARTMEN has 874 logical slots, COLUMBA 747, and LATHE 1,384. The APARTMEN copies on the two disk sets are byte-identical. When opening COLUMBA in 1.29, the initial page was empty on current Layer 0, then Layers → All on revealed its valid layers. LAYERON.CAD and LAYEROFF.CAD are byte-identical after All off hid the second layer for the latter save. In a private copy of ARC with the object itself patched to layer 0, the arc stayed invisible even after choosing All on. The reader preserves such rows and warns. Explicit `--layer 0` permits inspecting them in the SVG.

## Settled with the fine test drawings (`../testdata/fine/`, 1 January 2027)

Offsets as above: column `c` of object `i` is at `B + 4 × (c × (count + 1) + i)`.

- **Rounding.** A typed millimetre value is stored as `trunc(mm × 1000 + 0.5)`, towards zero: -10 mm is -9999 and -20 mm is -19999 (`line-negative`).
- **Line ends** made by the macro language are in the order end, start: columns 1–2 hold the `lineto` point.
- **Pattern index** is `setdash n` minus 1 (0 for both 0 and 1). `setpen` is the width index.
- **Arc angles** (columns 5, 6) are whole degrees, clockwise on the screen. The program draws from the smaller stored value to the larger, so 315, 45 is the 270° arc from 45 to 315, not the 90° through zero. `arc a1 a2` stores 360−a2, 360−a1; `arcn` stores them as typed. A negative result loses its sign: `315 405 arc` is stored as 45, 45 and drawn as a dot.
- **Characters** (type 50): column 3 height, 4 code, **5 attribute bits** (1 bold, 2 italic, 4 underline, 8 mirrored), **6 = 180 + angle** in degrees, **7 width** (2 Normal, 5 for 2 1/2; not the pen: `setpen` has no effect). Each character has its own position, which already includes the angle, width and mirroring. An empty string adds no record. A macro line longer than the editor's 77 characters is broken on loading, and in one test the space at the break got no record.
- **Dimensions** (type 3000): column 5 is 1 auto (left click), 2 diameter, 3 manual, 5 radius, 10 angle. Columns 1–4 are the reference points: the line ends; the two ends of the diameter; centre and point on the circle; for an angle one point on each leg, with the corner in columns 6–7. Column 8 is **not dependable**: it holds 30000 (the circle's radius) in linear dimensions that span 110 mm.
- **Header line 9** is the precision (10 = 1.0, 1000 = 1.000), **line 13** the dimension end mark (0 arrow, 2 point), **line 14** is 1 with the unit suffix off and 0 with it on.
- **Header lines 7 and 8** are both 2 after Layers > Add. Line 2 names font 1, for example `CADFONTS\ANTIQUA.FNT`.
- **Column 11** is 1 on objects that were in a marked range when the file was saved (group, mirror originals, symbol save, hatch boundary). It is also 1 on the remaining line of `line-deleted`, so its full meaning is not settled.
- **Deleting** a line with the arrow and Backspace removes its slot; no type-0 record is left (`line-deleted`).
- **Columns 5 and 6 of lines** are left over from earlier work (0/0 or 0/360) and should be ignored.

## SYM library files

These files have seven CRLF header lines without the CAD signature. The first line is the shape slot count, the next four are the two bounding corners in native CAD coordinate steps, line 6 is a scale-related factor and line 7 is the binary byte length. The four bounds are often fractional. The binary section has nine columns, with the same big-endian signed i32 storage and a final extra slot as CAD. Its length is `36 × (count + 1)`. All 319 installed files in each release follow that structure. Numeric values in the first nine columns use 1,000 times the analogous CAD encoding. For example, a line's type code is 1000000 and a conic's is 2000000, and a full-circle angular span is 360000. The reader's preview divides symbol coordinate values by 1,000,000 to show the original sheet coordinates. Placement uses the upper-left corner of the bounding box in the tested triangle. The precise role of line 6 is open. It is 0.04 on WTRI and the bundled DIN/ISO symbols, and 4 or 100 in the architectural library.

Work → Group changes only column 9 from 0 to 1 on the original WBASE/WGROUP triangle. Saving each version to SYM gives byte-identical files WTRI and WGTRI. In WPLACE.CAD the two triangles are ordinary lines with group IDs 1 and 2. The second group contains the translated coordinates. The `.PRT` parts list remembers its source name and quantity as one CRLF row `WTRI.SYM 1`. `WTRI.MAC` is separate CRLF macro source. It produces ordinary CAD records when executed.

## FNT vector fonts

The header has a quoted font name or empty string, then the number `19` in the supplied fonts, both followed by CRLF. Body length is 43,008 bytes. Four arrays of 2,688 signed big-endian i32 values hold x1, y1, x2, y2 in the same field order as a line. For a marker code `c` in 32–159, slot `s` is at array index `128 × s + (c − 32)`. There are 21 slots present per character. The last stroke slot is all ones in the supplied files. Data can contain degenerate pairs such as four zeros, ones or 49s. These dominate unused slots. The original WGLYPH font stores three strokes for ASCII A at glyph index 33, verified against the editor's coordinate origin and the fixture screenshot. Index 127 also has those strokes, possibly the edit buffer. The rest of this originally blank font is all ones. The reader keeps raw slots and also offers nondegenerate strokes. The five installed fonts all fit the layout.

## Parameters file

`BCAD.PAR` holds program defaults separately from the CAD header. The generated 207-byte fixture is CRLF decimal and quoted text, with empty lines at the end. The directory fields carry device-relative roots, including the font directory. The output utility's `B_OUTPUT.PAR` is a separate one-line setting. Its fixture contains `10` followed by CRLF, the selected form length in inches. See the [editor settings checks](settings.md) and [output tests](files-output.md) for save and restart behavior.

## Exchange and bitmap files

File → Save picture produced a 32,000-byte monochrome picture in ST High. The bitmap fixture is `OUTLINE.PIC`. Its 640×400 bitplane has 80 bytes per row, leftmost pixel in the high bit and 1 for black. Pixel data starts at byte 0. Plot drivers produce their device streams with a `.PLF` default name. The tested HP-GL stream uses 40 plotter units per millimetre and the Epson plotter uses 10. Both flip the paper Y sign. The Epson driver uses `MA` and `DA` commands for the move and draw. Both streams' line coordinates agree with the native OUTLINE.CAD coordinates. The separately printed `FX-PRINT.PRN` contains an Epson raster printer stream.

BC_OUT's `GEMFILE.GEM` is a 322-byte VDI metafile with a 24-word little-endian header. The version word is 100, and the single VDI polyline (opcode 6) has points `(283, 188)` and `(1052, 734)`. The fixture was written with GDOS device 31 after correcting the output filename in the working copy of `META.SYS`. See the [output fixtures](../testdata/outputs/README.md) for previews read back from the saved bytes and the [output notes](files-output.md) for the tested procedure.

## Reader checks

The reader checks the header field count, declared binary length, array dimensions and finite numerical metadata. It reports unknown type codes and trailing bytes with the preserved data. Checks used original files from each exploration group and all installed drawing, symbol and font entries. Scratch inputs covered the truncated binary body, an unknown record with trailing data, a zero-angle span, an invalid layer and SVG filtering.

## Implications for a shared drawing model

Every verified file feature fits an existing point in the survey. The original conics fit point 1. Units, downward Y and the distinction between paper and measured coordinates fit points 3 and 4. Fonts and per-character placements fit point 7, symbols and groups fit 8 and 9, dimensions fit 13, numbered layers fit 16, and pen widths fit 19. Preserve the integer precision under point 29 and treat the final spare slot under the stale-data rules in point 30. A hatch's explicit strokes and typed records fit the tool-generated geometry in point 43. The separate `.PRT` inventory fits point 86. [Old CAD formats survey](../../../../shared/notes/survey.md)

Sources are the original drawing fixtures and their cold-reopen captures under [testdata](../testdata/), the installed drawing/font/library files, and the [Abacus printed manual](https://www.atarimania.com/st/files/beckercad_us_1_29_abacus_software_manual.pdf), especially system-reference pp. 4-53–4-72 for file, layer and range behavior and appendix B for the font editor. The binary offsets were derived from files.
