# PC-CAD 3.31 native drawing format

This is the NEC PC-98 format from `pccad331.lzh`, 271,009 bytes. The local archive SHA-256 is `7c7d12f39335bad6be26e66f77019f39b48a5824b6413747dcc592341ffc8848`. The editor identifies as 3.31 and its stream writer as 4.22. Only this DOS release was checked. [DiscMaster disc 2](https://discmaster.textfiles.com/browse/28642)

Offsets below are hexadecimal, sizes are decimal unless prefixed with `0x`. Native integers are little-endian. “Checked” means a comparison between the named examples, or a direct match with typed data and the reopened editor view. “Seen” means consistent in the corpus with some field semantics still unknown.

## Signature and compression

**Checked on every fixture.** A native `.CAD` starts with these 18 bytes.

```text
23 50 43 2d 43 41 44 20 c3 de b0 c0 cc a7 b2 d9 1a 0a
```

The first 49 bytes are literal. The rest uses packets of one flag byte and up to eight tokens. Read its bits from most significant to least significant. A set bit reads and emits the next literal. A clear bit reads a count byte, emits that many copies of the preceding emitted byte, then reads and emits a new literal if one remains. The initial preceding byte is the last byte of the literal header. The compressed stream ends at EOF, possibly after a repeat count without a new literal. The expanded stream has a data-end pointer and then 128 zeros in all our files. These provide an independent truncation and overrun check.

With the 49 literal bytes prepended, `ZERO` and `BLANK` expand to 32,512 bytes. The underlying layout is heavily padded. For example, repeated `fb 00` tokens reproduce runs of zeros inside the empty directory. Expanding `LNBASE`, `LNX`, and `LNY` puts the changed values at fixed offsets and recovers exactly the typed endpoint.

## Header and directory

| Expanded offset | Size | Meaning and evidence |
| --- | ---: | --- |
| `0000` | 18 | Signature above. |
| `0012` | 30 | Header settings. The four bytes at `0014` are the integer 1000 in every fixture. Coordinate tests give the same divisor. Its role as a configurable field is unverified. Grid flag at `0018` changes between `ZERO` and the drawings made with `GOFF`. Other settings here are unexplained. |
| `0030` | 1 | Current element code, seen across single-element files and reference files. |
| `0031` | 15 | Unmapped settings except `003a`, which switches from 0 to 1 with `LTYPE 1` in `LNEXT`. |
| `0040` | 192 | Three 64-byte layer tables. First two tables are constant in these files. In the third, at `00c0`, bit 0 enables the hatch and bit 1 selects the left direction. `HATCHES` checks 3, 1 and 0 for left, right and off. |
| `0100` | 64 | Layer style bytes. Divide by 14. The remainder is the palette index and the integer quotient is the line style (0 solid, 1 dash, 2 dot, 3 one-dot chain, 4 two-dot chain). `LAYERS` gives bytes `10 1f 2e 3d` after assigning styles 1–4 to palette slots 2–5. In `STYLE`, `RED 2` and `DASH 2` together give `12` for red (slot 4) and dash. The default palette cycles through white, cyan, magenta, yellow, red, green, blue and the darker versions in the same order. |
| `0140` | 1 | `ff` marker after layer styles. Seen throughout corpus. |
| `0141` | 4 | Expanded data-end offset, before the 128-byte zero tail. Checked with empty, named and nested files. |
| `0145` | 1 | `ff` when the layer-name table exists. Otherwise zero. Checked with `STYLE` and `NAMED`. |
| `0146` | 4 | Offset of that table or zero. The table has 64 consecutive 20-byte fields indexed by layer. It follows the cell blocks. Short names can be followed by unrelated bytes after their NUL. The final `NAMED` uses exactly 20 characters and its other names are all zero. |
| `014a` | 54 | Zero padding in our files. |
| `0180` | 32,000 | Cell directory. The span to the data area is 400 slots of 80 bytes. Used slots are contiguous at the front of this corpus and unused slots are all zero. Empty slots can occur between populated cells in this directory, represented by a named entry with no data block. |
| `7e80` | variable | Blocks of 2,004 bytes for the nonempty cells of these files. The cell records fill the start of each block in order. The remainder is zero. Replaced area and path records can remain here. Multi-block cells, whole-cell deletion, and any block linking are untested. |

An 80-byte cell entry has this layout. `ZERO` has no live cell, `BLANK` has an empty `TOP`, and `PANEL` has five objects in `TOP`. `NEST` has three populated entries and correctly resolves its targets by name.

| Relative offset | Type | Meaning |
| --- | --- | --- |
| `00` | 32 bytes | Name, NUL padded in these files. ASCII and CP932 names checked with the original cell 文字 in `JPNTXT`. |
| `20` | 4 × i32 | Bounds in min X, min Y, max X, max Y order. Checked on lines, rectangles and reference transforms. Empty-cell bounds can describe the working view. Font bounds are calculated by the program. |
| `30` | u32 | Bytes used in the cell's records. Zero for an empty cell. |
| `34` | u32 | Absolute expanded offset of records. Zero for an empty cell. |
| `38` | 6 × u16 | Creation fields in year, month, day, hour, minute, second order. The year has two digits. |
| `44` | 6 × u16 | Modified fields in the same order. The final fixture date is synthetic. |

## Entity records

The first word at offset 0 is the type. Record boundaries come from the type and its counts. There is no record sentinel at the end of a cell's used span. `PANEL` checks the transition between variable-size records and the original input order.

**Checked units.** Positions, widths and pitches divide signed i32 values by 1000. `LNBASE` stores `1125, -2250, 11500, 7750` for its two points. Positive X is right and positive Y up. Use a plain unit until an application supplies its convention. The original guide calls the coordinates unitless. Angles are in degrees multiplied by 1,000,000, and scale multipliers use the same divisor. `TEXT` and `TXTANG` isolate the angle, and `REF` and `NEST` show 1.5 and 90 degrees in a different record type.

| Type | Relative offsets after the type word |
| --- | --- |
| 0, array of cells | `02` u16 reflection flag, `04` i32 scale, `08` i32 angle, `0c` u32 column count, `10` u32 row count, `14` i32 X pitch, `18` i32 Y pitch, `1c` 32-byte target name, `3c` point. 68 bytes total. Checked with a 3 × 2 array and unequal pitches. |
| 1, single cell | `02` u16 reflection flag, `04` i32 scale, `08` i32 angle, `0c` 32-byte target name, `2c` point. 52 bytes total. Flag 1 reflects the local Y coordinate before rotation. `REF` checks an asymmetric 90° reflected placement, and `NEST` checks it inside another placement. |
| 2, text | `02` u16 layer, `04` eight bytes zero in these files, `0c` i32 scale, `10` i32 angle, `14` u16 string byte length, `16` string bytes and immediately an XY point. No string terminator. Size is 30 plus string length. Checked with `TAG`, `TAB` and `IN`. |
| 3, rectangle | `02` u16 layer, `04` u16 vertex count, `06` XY pairs. Two corners entered, five vertices stored including closure. |
| 4, area | Same layout as rectangle. The user closed the triangle explicitly. The shared first and last points both appear in the file. |
| 5, path | `02` u16 layer, `04` u16 endpoint extension flag, `06` i32 width, `0a` u16 count, `0c` XY pairs. `LNWIDE` and `LNEXT` isolate extension, and `LNBASE` and `LNWIDE` isolate width. `ARC` and `ELLIPSE` both save ordinary paths. The construction parameters are absent from those objects. |

A point is two i32 fields. Closed geometry keeps the closing vertex. Layer colours, styles and hatch display are shared settings. Text is a string with a placement and scale plus a program font for display. The actual font geometry is absent from the text record.

**Checked inactive records.** In `EDIT`, `PATHTEST` and `TESTINS`, the replaced path survives at the beginning of the cell with type 105 instead of 5. The same structure holds the original vertices and parameters. In `JAND`, `JCUT`, `JUNION` and `JXOR`, the replaced area has type 104 instead of 4. Later records have the usual type codes and match the reopened display and GDSII output. The reader reports the inactive records under `deleted_entities` and excludes them from live geometry. The test corpus establishes this only for types 4 and 5.

`GLYPHS` demonstrates a second way of representing lettering. PC-CAD turns each positive or negative `MOJI` glyph into two ordinary type-4 areas for the supplied letters. `PATHAREA` contains a type-4 outline produced by converting a path. `ARRFLAT` contains six references after the editor expanded a temporary array. None of these transformations needs an additional on-disk entity kind.

## GDSII stream written by PC-CAD

**Checked.** The `.STR` files have standard big-endian GDSII records headed by a two-byte length (including the four-byte header), one record code and one data type. The initial record is `00 06 00 02 00 03`. The file ends with `ENDLIB` followed by exactly 2,048 zeros, even when the file contains no cells. The library name is the output basename with `.DB`. The units decode to 0.001 user units per database unit and 1 nanometre per database unit. The physical unit is an export convention. It does not establish the native drawing's intended unit.

Native area and rectangle both become BOUNDARY with DATATYPE 0. Thin and thick lines, arcs and ellipses become PATH, with WIDTH and PATHTYPE copied as numeric values. Native text remains TEXT. Named targets and placement flags become SREF or AREF. In `ARRAY` the AREF coordinate pairs are (1,2), (28,2) and (1,24), in user units. The two remote points are the base plus count × pitch, one pitch beyond the last origin. PC-CAD keeps the same entity order and coordinates in the checked files. The stream loses the native rectangle distinction, layer names, layer line display and native hatch display. See [verify.py](tools/verify.py) for the compared quantities.

An early export could write only the library header or omit a cell while reporting success. `GLYPHS` required exporting after reopening the library with no current cell. `TOCOPY` retained both populated cells on export after adding an empty trailing cell and reopening `TOP`. The final exports were checked against every named native cell and live object. The exporter creates a separate report, retained in the private working directory.

## Reader scope and survey points

[pc-cad.py](tools/pc-cad.py) unpacks the complete file, preserves the expanded header as hex, checks directory and padding, decodes all six native types, and checks the stream until its last zero byte. It reports unknown entity or stream record types. Its SVG preview uses an approximate font, palette, hatch spacing and thick-path joins. Comparison with the editor stills confirmed orientation, paths, text anchors and the rotated/reflected cell layout. Shape colour can depend on the editor's layer setup. Empty, named, transformed and nested cases are included.

The fixtures support survey points 2 and 3 (two-dimensional coordinates and unit convention), 5 and 16 (palette numbers and layer attributes), 7 (stored text), 9 (hierarchical cells), 18 (wide paths and endpoint handling), 29 (integer steps), 30 (bytes with uncertain meaning and export omissions), and 74 (array rule). Polygonal curves are an example of already flattened geometry for point 1. Font choice, screen hatch and dash spacing, palette customisation, arbitrary rotations of array pitches, cyclic cells, deleted cell slots, geometry larger than one block, and other program versions remain unverified.
