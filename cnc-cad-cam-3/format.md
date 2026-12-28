# CNC-Trailblazer 3 source and generated files

The August 1995 Trailblazer saves native display and editing data by tool number. The first tool is `.SRC` and Tool 2 was observed as `.S02`. Both use the same layout. The generated `.@01` and `.@02` are individual code blocks and the `.CNC` is the combined machine program. The machine program loses the construction lines, unplotted circle portions, view and source geometry state.

## Native source layout

The records have CRLF endings and no header signature. Known data is ASCII, with NUL padding in some files. In order the sections are geometry, the literal `PLOT` and zero or more plot records, `SIZE` and four numbers, and `ADD CODE` followed by per-point code slots. All the new files and the package's 1994 sample `TEMP.SRC` use this order.

### Geometry

Observed geometry records are 78 bytes before CRLF. The type is six characters, space padded. Four space-separated signed decimals follow, with four digits before the decimal point and eleven after it in the observed range.

| Type | Fields, in order |
|---|---|
| `V-LINE` | X, 0, 0, 0 |
| `H-LINE` | 0, Y, 0, 0 |
| `CIRCLE` | X, Y, radius, 0 |
| `ANGLE ` | X, Y, 0, angle in degrees counterclockwise from +X |

Treat lines as infinite construction geometry. For display, clip them to the view. Connections, tangencies and user inputs for the related construction tools still need isolated samples.

### Plot records

Plot rows are 198 bytes before CRLF in the checked files. The fields run together without spaces. The first row gives the plot start, and each later row gives the endpoint of the next ordered move.

| Offset, zero-based | Width | Field |
|---|---:|---|
| 0 | 3 | Operation. Observed `G01` straight, `G02` clockwise arc, `G03` counterclockwise arc. |
| 3 | 32 | End X and Y, as two signed 16-character decimals. |
| 35 | 32 | I and J, in the same encoding. In the checked arcs these are centre offsets from the preceding point. |
| 67 | 64 | Four signed decimals of geometry state. |
| 131 | 3 | Signed two-digit flag field. Observed `+00`, `+01`, and `+10`. |
| 134 | 64 | Four more signed decimals of geometry state. |

Plot decimals have a sign, three integer digits, a point and eleven fractional digits in the checked coordinate range. The two four-value groups include positions, radii and angles in radians when circles are involved. They appear to carry geometry selection state across intersections. For example, the `ARC90` and `ARC270` last rows both carry radius 2 and angle 1.57079632679 in the first group. Their opcodes change from `G03` to `G02` and their flags from `+10` to `+00`. The meaning of all flag digits and the rules relating each group to a geometry record are still open.

Use the preceding point, endpoint, I/J and opcode together for arc display. The long and short arc samples have identical endpoints and offsets. A renderer that always takes the smaller sweep will display `ARC270` incorrectly.

### Window and code

`SIZE` holds one decimal per line in disk order max X, min X, max Y, min Y. The fresh source load used the saved limits. The stock `TEMP.SRC` has four zeros and still opens. A reader should retain the zeros and use a geometry-derived extent for display when the bounds are degenerate.

`ADD CODE` has one slot per plot row in the checked files. Each slot holds twelve bytes, padded with spaces or NULs. FEEDBOX.SRC has all blank slots. The same file saved under Tool 2 differs by four bytes, `F123` at slot 3. The application puts the word on the move to (2,2) in its second output block. Other rows stay in the same order. Preserve padding with the raw slots. Opening and saving a blank NUL-padded source can normalize the slots to spaces.

## Generated and auxiliary files

| File | Observed content |
|---|---|
| `NAME.@01`, `NAME.@02` | CRLF code rows for each tool, with the move's added-code slot appended. Empty slots can contain NUL bytes. |
| `NAME.CNC` | Combined CRLF ASCII code with tool blocks introduced by `N01`, `N02`, and so on, followed by `M00` and `%`. Trailblazer drops NUL padding in this output. An empty plot wrote just the two terminator lines. |
| `CODE.DAT` | Per-directory output settings. The fields tested were X, Y, I, J, the diameter flag, the start code and decimal precision, as successive lines. Trailing `FF` bytes varied after successive writes. |
| `PARAM.DAT` | Transedit per-directory serial port, baud, parity, data bits, stop bits and filename filter, followed by trailing `FF` bytes. |
| `TEMP.DAT` | A scratch list of the numbered `.@nn` filenames used in the most recent assembly. |
| `EXECFILE.BAT` | A working file seen during Transedit F9. The checked copy held the selected source's base name and CRLF. |

The first tool's first generated row starts with the configured program-start word. In the default settings it was `G20`. The first row of Tool 2 began with `G01`. The native source stores the start as an XY plot record in both cases. A drawing's actual units and the controller's meaning for all words depend on the output setup.

## Reader

[read_src.py](read_src.py) reads `.SRC` and `.S02` files with the Python standard library.

```sh
python3 read_src.py testdata/FEEDBOX.S02
```

The JSON prints exact decimal values as strings. The decoder returns geometry, ordered plot entries, window limits and the code slots with their padding. Unexpected geometry or plot rows are retained as text when they fail the known record match. The reader covers the native source sections. Use a G-code reader when interpreting a generated `.CNC` or `.@nn` file.
