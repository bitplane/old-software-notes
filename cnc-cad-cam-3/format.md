# CNC-Trailblazer 3 source and generated files

The August 1995 Trailblazer saves native display and editing data by tool number. The first tool is `.SRC`, Tool 2 is `.S02` and Tool 12 is `.S12` (generated code `.@12`, block `N12`). Both use the same layout. The generated `.@01` and `.@02` are individual code blocks and the `.CNC` is the combined machine program. The machine program loses the construction lines, unplotted circle portions, view and source geometry state.

## Native source layout

The records have CRLF endings and no header signature. Known data is ASCII, with NUL padding in some files. In order the sections are geometry, the literal `PLOT` and zero or more plot records, `SIZE` and four numbers, and `ADD CODE` followed by per-point code slots. All the new files and the package's 1994 sample `TEMP.SRC` use this order.

### Geometry

Geometry records are 78 bytes before CRLF: the type in six characters, space padded, then four times a space and a 17-character number (sign, four integer digits, point, eleven decimals; `+1500.00000000000`, `-0000.00001200000`). Values of 10000 or more were not tried. Records are in the order entered. A deleted shape is not written. There is no trailing 0x1A.

| Type | Fields, in order |
|---|---|
| `V-LINE` | X, 0, 0, 0 |
| `H-LINE` | 0, Y, 0, 0 |
| `CIRCLE` | X, Y, radius, zero angle in degrees: 0, and 90 after an XY swap (`SWAPXY.SRC`) |
| `ANGLE ` | X, Y, 0, angle in degrees counterclockwise from +X |

Treat lines as infinite construction geometry. For display, clip them to the view. These four types are all there is: the other construction tools store their result, not the request. A parallel line, also one parallel to a V or H line, is an `ANGLE ` record (`PARH1`: `ANGLE` 0, 2, 0, 0); so are the tangent tools (`TCC1`, `TCA1`). The circle-at-angle and radius tools write a `CIRCLE` (`CAC1`, `RLL1`, `RCC1`). The X, Y of an `ANGLE ` record is a point on the line (the contact point for a tangent).

### Plot records

Plot rows are 198 bytes before CRLF while all values are under 1000. The fields run together without spaces, and a number of 1000 or more takes a fourth integer digit (`+1500.00000000000`), so the row grows (`BIGP.SRC`). Parse by sign and decimal places, not by fixed offsets; the offsets below are for the short case. The first row gives the plot start, and each later row gives the endpoint of the next ordered move.

| Offset, zero-based | Width | Field |
|---|---:|---|
| 0 | 3 | Operation. Observed `G01` straight, `G02` clockwise arc, `G03` counterclockwise arc. |
| 3 | 32 | End X and Y, as two signed 16-character decimals. |
| 35 | 32 | I and J, in the same encoding. In the checked arcs these are centre offsets from the preceding point. |
| 67 | 64 | First circle at this point: centre X, centre Y, radius, angle of the point on it (radians). |
| 131 | 3 | Flags: `+`, direction digit, pick digit. Observed `+00`, `+01`, `+10`, `+11`. |
| 134 | 64 | Second circle at this point, same four values, when two circles meet there. |

**Circle groups.** All zero for a point on lines only. `ARC2.SRC` row 3, where circles (-1,0,r2) and (1,0,r2) cross at (0, 1.732), holds `-1 0 2 1.0472` in the first group and `1 0 2 2.0944` in the second. The angle slot can be nonzero with a zero radius after a mirror or swap (below), so test the radius.

**Flags.** The first digit is the arc direction selected when the point was picked: 0 clockwise, 1 counterclockwise, also on straight rows. The second is what was picked: 1 a line, 0 a circle. A move is written as `G02`/`G03` when the previous point was picked on a circle that the new point is also on; a line pick followed by a circle pick gives a straight `G01` chord (`MBASE.SRC`). A `G01` row can carry nonzero I, J (`ARC2.SRC` row 4: -1, -1.732); ignore them.

**Mirror and swap** (XY panel) rewrite geometry and plot rows; nothing records that they happened. Angles in the circle groups are transformed (mirror X: π − a; mirror Y: 2π − a; swap: π/2 − a), also in groups with zero radius, where 0 becomes π or π/2. On arc rows the direction digit flips and the pick digit comes out 0 (`+01` → `+10`). Mirroring twice restores the opcodes and numbers, but the arc row keeps pick digit 0 (`MARCBACK.SRC` differs from `MARC.SRC` in that one byte).

Use the preceding point, endpoint, I/J and opcode together for arc display. The long and short arc samples have identical endpoints and offsets. A renderer that always takes the smaller sweep will display `ARC270` incorrectly.

### Window and code

`SIZE` holds one number per line in disk order max X, min X, max Y, min Y, written like BASIC `STR$` with spaces around (` 5 `, `-5 `, ` 12 `). The fresh source load used the saved limits. The stock `TEMP.SRC` has four zeros and still opens. A reader should retain the zeros and use a geometry-derived extent for display when the bounds are degenerate.

`ADD CODE` has one slot per plot row in the checked files. Each slot holds twelve bytes, padded with spaces or NULs; longer words are cut (`ABCDEFGHIJKLMNOP` typed, `ABCDEFGHIJKL` stored). Which padding appears depends on the session's history (`SEG1.SRC` NUL, `SEGDIA.SRC`, saved after loading it, spaces). FEEDBOX.SRC has all blank slots. The same file saved under Tool 2 differs by four bytes, `F123` at slot 3. The application puts the word on the move to (2,2) in its second output block. Other rows stay in the same order. Preserve padding with the raw slots. Opening and saving a blank NUL-padded source can normalize the slots to spaces.

## Generated and auxiliary files

| File | Observed content |
|---|---|
| `NAME.@01`, `NAME.@02` | CRLF code rows for each tool, with the move's added-code slot appended. Empty slots can contain NUL bytes. |
| `NAME.CNC` | Combined CRLF ASCII code with tool blocks introduced by `N01`, `N02`, and so on, followed by `M00` and `%`. Trailblazer drops NUL padding in this output. An empty plot wrote just the two terminator lines. |
| `CODE.DAT` | Per-directory output settings. The fields tested were X, Y, I, J, the diameter flag, the start code and decimal precision, as successive lines. Trailing `FF` bytes varied after successive writes. |
| `PARAM.DAT` | Transedit per-directory serial port, baud, parity, data bits, stop bits and filename filter, followed by trailing `FF` bytes. |
| `TEMP.DAT` | A scratch list of the numbered `.@nn` filenames used in the most recent assembly. |
| `EXECFILE.BAT` | A working file seen during Transedit F9. The checked copy held the selected source's base name and CRLF. |

Output settings are not in the source: `DIAG.SRC`, `DIAG3.SRC` and `DIAGDIA.SRC` are byte-identical while their `.CNC` differ. Numbers are rounded to the set places with trailing zeros cut to at least one (`Y1.1547` at 5 places, `Y1.155` at 3). `CODE.DAT` lines are: X name, Y name, I name, J name, diameter flag, start word, places. With the diameter flag 1, output X is 2 × drawing Y and output Y is drawing X. Start word `G21` changes no numbers. A drawing with geometry and no plot gives a `.CNC` of `M00`, `%`; a drawing with no geometry cannot be saved.

The first tool's first generated row starts with the configured program-start word. In the default settings it was `G20`. The first row of Tool 2 began with `G01`. The native source stores the start as an XY plot record in both cases. A drawing's actual units and the controller's meaning for all words depend on the output setup.

## Reader

[read_src.py](read_src.py) reads `.SRC` and `.S02` files with the Python standard library.

```sh
python3 read_src.py testdata/fine/ARC2.SRC
```

The JSON prints exact decimal values as strings. The decoder returns geometry, ordered plot entries, window limits and the code slots with their padding. Unexpected geometry or plot rows are retained as text when they fail the known record match. The reader covers the native source sections. Use a G-code reader when interpreting a generated `.CNC` or `.@nn` file.
