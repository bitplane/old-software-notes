# DynamicCAD Rev 2.10 file format

## Drawing and settings

**File > Out** wrote a lowercase `.drw` and a same-stem `.dbm`. There is no binary header in the tested DRW files. The smallest saved drawing is 34 bytes. The data is line-oriented ASCII with LF endings in the Amiga files. A line of text can have leading or trailing spaces after its drawing opcode. Sample files sometimes use uppercase extensions. FS-UAE's `.uaem` files are emulator metadata.

The DBM companion is also ASCII. The first line is an identifier, line 2 is blank, and line 3 is paper size. Lines 4–43 are decimal settings. `FILEDBM.DOC` on the program disk identifies the two paper dimensions and the basic grid size in ten-thousandths of the selected unit. The default output had a grid size of 625. The notes in the disk documentation about signed masks and the final line need checking against saved files. The tested default grid mask is written as `65534`, and the program wrote `END` on line 44. Two bundled sample sidecars have only 43 lines. The reader accepts both lengths and retains the tail. The on-disk `DC.DBM` used at startup is a different settings list that continues with device and path defaults.

## DRW records

The lines below are records. Start coordinates inherit the last row token and current level. The decoder reports columns to the right and rows downward, in units of one major division. The display's mapping also depends on the viewport and grid settings.

| Record shape | Interpretation |
| --- | --- |
| `N10` | Set the integral part of the start row to 10. Zero padding occurs in the samples. |
| `V2` | Set the entry level to 2 for subsequent elements. Samples contain values like `V2005` that are retained as-is. |
| `C9` | Lettering size or case, the same codes as DBM line 22 (table below). **Where it stands differs:** typed data has it after the label it was set for; on loading, the program applies it to the labels after it (see below). The reader lists these records and does not assign them to text. |
| `10L17.:13` | Solid line from column 10, row 10 to column 17.5, row 13, given `N10`. |
| `10/D21:10/` | Four-unit dashed line at row 10.5, with columns 10 and 21. The two-unit dash in `roundings` uses `E`. |
| `29/R26.:14R27:11` | Arc record with start/radius point (29, 11.5), second direction point (26.5, 14) and center (27, 11), given `N11`. Coincident first and second points make a full circle. The arc runs **clockwise on screen from the first point to the second** (`fine/arc-quarter` and `arc-quarter-swapped`). |
| `21/A TAB` | Left-justified horizontal text at column 21 and the current row plus 0.5. The leading space in the payload is in the output. |
| `P` followed by a name, then `Q` on its own line | Named definition, seen in samples. References look like a coordinate followed by `P` or `S` and a code. The prototype preserves the reference and definition records but does not resolve geometry. |
| `END` | Ends a section. An empty save has five repetitions of `N1` and `V1` followed by `END`. Samples may have several further sections, also terminated by `END`. Their purpose is unverified. |

Start columns can use two distinct suffixes. The first is a fractional column. The second is a fractional row, added to the last `N` value. Endpoints write column and row separately with a colon. **Row advances down the screen.** This is visible in the two one-line drawings and in the stepped outline.

| Fraction | Column | Row |
| --- | --- | --- |
| 0 | none | none |
| 1/4 | `,` | `^` |
| 1/2 | `.` | `/` |
| 3/4 | `;` | `]` |

The every-grid drawing confirms all three suffixes on both axes. Each of its four line starts advances one grid step in column, and its fractional rows also advance through all four grid positions. Record forms with mixed punctuation preserve the column suffix first. Some sample lines carry `M`, `N` or `O` before the line opcode. Choosing `M` after both-direction hatching produced 88 `ML` records in `hatch.drw`. Each is an ordinary line with a weight prefix. The DBM stores the weights separately. Physical plotting widths were outside the tests.

The program flattens computed linear dimensions into lines, text and symbols. `dims.drw` contains a centered `F` label and the two built-in arrow codes `SDB` and `SZB`, plus extension lines and the two halves of the dimension line. The original measured line remains a separate record. Doglegs and rounded constructions also become straight line and arc records.

The native place commands for both imported and newly authored pseudos wrote embedded definitions. `pseudos.drw` contains two library definitions and their placements. `custom.drw` contains a definition bracketed by `PTRITAG` and `Q`. Its relative rows and columns include values such as `65528.` and `65530`, consistent with wrapped 16-bit coordinates. The reader preserves these values as stored. The two references use normal drawing coordinates. In `circuit.drw`, the resistor definition name carries `?10?6` metadata and a placed reference carries separate question-mark-delimited values for pin numbers, designator and value.

`isoplane.drw` pairs ordinary unprojected line records with packed `V2005`, `V1007` and `V3008` levels. In the reopened view they project onto the three colored planes. The corresponding DBM uses entry level 1, zeros in the eight display and eight search slots, and isometric flag 1. The working display procedure is in the guide.

## More records (from `testdata/fine/`, 2027)

- **Line opcodes:** `L` solid, `D` 4-unit dashes, `E` 2-unit dashes, each with an optional weight letter `M`, `N` or `O` in front. Weight P is the default and has no letter.
- **Short line ends:** in definitions and samples the end may be a column only (`1./L3`, horizontal) or `:row` only (`2^L:1`, vertical). The other coordinate is the start's.
- **Wrapped numbers:** columns and rows are 16-bit. `65533` is -3 (`turn-minus90`). Large positive values stay as they are (`708L720:508` in `far-position`).
- **Deleting or moving** leaves the element's `N` record behind (`line-all-deleted` ends `N8`, `END`). An edited element is written again at the end.
- **Library definitions** are written once per drawing, in the first group (`P`name ... `Q`), and stay after the last reference is deleted (`pseudo-deleted`).
- **Order:** data typed in this session follows five leading `N1 V1` groups in entry order. A file loaded and saved again has the same records spread over those groups (`fine/resaved/`). Compare drawings as sets of (row, level, record), not as bytes.

| Lettering code (`C`, DBM line 22) | 0 | 1 | 2 | 3 | 4 | 5 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Alpha Size choice | 100 | 120 | 175 | 200 | 140 lower case | 150 reverse | NON-PRINT | 80 | 140 |

**A trap in `C`:** `fine/text-all-sizes` was typed at 80, 100, 120, 140, 175, 200 and saved as `80-label C8, 100-label C0, ... 200-label C3`. Reopened, the labels draw at 140, 80, 100, 120, 140, 175 (each takes the record before it; none means 140), and saving again writes the `C` before each label in that order (`fine/resaved/text-all-sizes`). So the typed sizes are lost by one place. Seen with six labels and two single ones; plot output not checked.

Lower case is still stored as capitals; only the code says so. 

## DBM lines

3 paper, 4 width, 5 height, 6 unit size, 7 alpha/numeric ratio, **8 inches flag, 9 metric flag** (`FILEDBM.DOC` says "fraction" and "metric/inch"), 10 third line, 11-14 weights P M N O, 15 view percent, 16 plot percent, 17 view row, 18 view column, 19 grid snap as 65536 minus the step in grids (65535 every grid, 65534 every 2nd, 65520 every 16th), 20 horizontal/vertical snap only, 21 1 = slash letter O, 0 = slash zero, 22 lettering code, 23 entry level, 24-31 display levels, 32-39 search levels, **40-42: 1 = alphas, symbols, lines hidden**, 43 isometric presentation, 44 `END`.

## Other output

**Plot > Save Screen** writes `.pic` files as IFF ILBM, 640 × 400 pixels in the tested mode. The program appends `.pic` even when the entered name already ends in `.iff`. The raster includes the drafting area and title bar. The tested files contain a `BMHD` for three uncompressed planes, a `CMAP` palette, a `BODY` of 96,000 bytes, and a `CAMG` display-mode chunk. The declared FORM stops before `CAMG`. All seven saves have a 12-byte trailing `CAMG` chunk outside that declared size. FFmpeg decoded the bitmap successfully. File In listed native drawings. The IFF output was checked with an independent image decoder. Plot and print dialogs expose device setup and output settings. The bundled `.net` files include both text signal-and-pin data and binary data. The exported `circuit.net` and `series.net` each contain one NUL byte. They were written by **Net List for Auto** after extracting from the paired test schematics. The geometry difference is one changed wire endpoint. These are empty extraction examples. The bundled `auto.net` entered the program's schematic router through **File → Auto**. The menus provide native drawing, net-list and bitmap output.

## Reader

Run `python3 -I notes/tools/read_dynamiccad.py testdata/styles.drw` from the handoff folder. The reader will attach a same-name DBM when present and prints records as JSON. It retains original text, line numbers, section numbers and unsupported records. The output is a record inspection tool. Symbol resolution, isometric transformations and rendering are outside its scope. The sample disk stays private and was used only for read checks.
