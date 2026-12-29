# X-CAD 2000 flat drawings (`.xdr`): notes on the format

## Additions (first notes, from the small drawings in `new/testdata`)

The reader reads all the new drawings and the 17 older ones in `testdata/`. In the older ones it
agrees with their command files on viewports (names, units, places, scales) and on which layers
are switched off.

X-CAD 2000 release 3.1, Amiga, (C) 1995 DMI. All numbers are big-endian. "Settled by" names
the drawing, or the pair that differs in one thing. Reader: `tools/xdr.py`. Coordinates are
doubles in the drawing's own units, y up, origin at the sheet's bottom left. Angles are
radians, counterclockwise.

### What was open before these drawings

There were no format notes, and the earlier drawings each hold many objects. Open were: the
file's layout; where an object's kind, layer and pen are kept; layer colour and on/off; the
geometry of every kind of object; text settings; sheet size and units; viewports; symbols;
dimensions; what deleting leaves behind. Answers follow. What is still open is at the end.

### File header (16 bytes)

| Offset | Size | Holds |
|---|---|---|
| 0 | 4 | `ACDR` |
| 4 | u16 | 100 in every file (version) |
| 6 | u32 | number of records: layer table, sheet, each viewport, each object (`empty` 2, `line01` 3, `lines2` 4) |
| 10 | u32 | file length less 16 |
| 14 | u16 | 0 |

The database is a copy of memory: many u32 fields are Amiga addresses (`0028....`, `0029....`)
that differ between files of the same drawing. Ignore them.

### Layer table and palette (at fixed offsets)

- **52 to 307:** one byte for each layer 0 to 255. Bit 7 set means the layer is shown; the low
  bits are its colour. Plain `80`. Layer 0 red is `82`, blue `83` (`line01` / `colred` /
  `colblue`). A layer switched off with `echo layer excluding 5` is `00` at 52+5 (`loff`).
- **318 to 335:** nine u16 colours, `0RGB`: `000 fff a00 08e 99a e0e e88 080 f00`. Colour n is
  the n-th. The last is the red of the pointer.
- A named layer (`define layer name WALLS active 5`) adds a chunk `02 01`, length 18, before
  the sheet record, starting with the name (`lname`, at 340). Where the 5 is kept is open.

### Chunks

Settings and object data are chunks: u8 kind, u8 sub-kind, u32 length, data. In an object
the next chunk starts 4 bytes after the data ends (those 4 are 0 or an address). Chunks
after the last attribute are a picture cache for the screen (kind `01`), not needed to read
the drawing.

### Sheet and viewports

Each is a chunk `01 00`, length 98. Offsets within its data:

| Offset | Holds |
|---|---|
| 0 | name, 6 bytes read here: `SHEET`, `PLAN` |
| 22 | f64 width, f64 height, in its own units (A4 297, 210; A3 420, 297: `line01` / `sheeta3`) |
| 38 | u16 units: 0 mm, 1 cm, 2 metres, 3 km, 4 inches (`uinch` / `umetre`; 1 and 3 from the older `viewports.xdr` and `small.xdr`) |
| 82 | viewport only: f64 x, f64 y of its corner on the sheet, in sheet units (`vport`: 20, 20) |

A viewport's scale is a chunk `12 00`, length 8, after it: f64 (`vport`: 10). Its width and
height are the frame's size times the scale, in its units (100 x 70 mm at 10 = 1 x 0.7 m).

### Object header (30 bytes)

| Offset | Size | Holds |
|---|---|---|
| 0 | u8 | 4 in every object |
| 1 | u8 | number, from 1 in drawing order |
| 2 | u32 | address |
| 6 | u8 | **layer** (`line01` 00, `layer5` 05) |
| 7 | u8 | **kind**, below |
| 8 | u8 | `10` shown, `00` on a layer that's switched off (`loff`, the older `layers.xdr`) |
| 9 | u8 | `60` on the sheet, `61` in the first viewport (`vport`) |
| 10 | 20 | addresses and zeros |
| 30 | | the first chunk |

| Kind | Object | Drawings |
|---|---|---|
| 43 | string (joined lines), also the line of an arrow or label | `string`, `strclose`, `arrow`, `label` |
| 44 | circle and arc | `circle25`, `arc90` |
| 45 | ellipse and elliptical arc | `ellipse`, `ellpart` |
| 46 | construction point | `cpoint` |
| 47 | filled polygon, also a filled arrowhead | `polygon`, `polyhole`, `arrow` |
| 48 | line | `line01` |
| 4A | hatching | `hatch45` |
| 4B | text | `textab` |
| 4D | dimension | `dimhor` |
| 4E | placed symbol | `sym1` |

There is no rectangle, fillet, arrow or label object. `rect` is four lines; `fillet` and
`fillet2` are two trimmed lines and an arc; an arrow is a polygon and a string; a label is a
polygon, a string and a text.

### Chunks of an object

| Kind.sub | Length | Holds |
|---|---|---|
| `03.00` | 16 x n | n points, two f64 each. Line: 2. String: each corner; closed repeats the first. Circle, ellipse, text, symbol, point: 1 |
| `03.02`, `03.03` | 16 x n | a polygon's or hatch's ring, first point repeated at the end. `.02` first ring, `.03` a further one (hole) (`polyhole`) |
| `04.01` | 2 | pen: u8 weight, u8 style. Absent means weight 1, style 0 (`style3` 01 03, `weight3` 03 00) |
| `04.03` | 104 | long pen: bytes 0, 1 weight, style; byte 18: bit 0 has a width, bit 5 filled (`width4` / `width4f`); 34 f32 width; 38 u16 number of dash lengths, then f32 each from 40 (`dash52`: 2, 5.0, 2.0) |
| `05.00` | 24 | f64 radius, start, end. A circle is 0 to 2 pi. **End can pass 2 pi** (`fillet`: 3/2 pi to 3 pi) |
| `06.00` | 40 | ellipse: f64 half the major diameter, half the minor, turn, start, end |
| `08.00` | 16 | hatch: f64 spacing, angle (`hatch45` / `hatch135`) |
| `0B.00` | 36 | text style: 10 bytes font name (`STANDARD`); f32 height (10), width (14), angle (18), spacing (22, default 0.3), slant (26); i8 justify (30): -1 left, 0 centre, 1 right; f32 line spacing (32, 1.5) |
| `0C.00` | any | string, NUL-ended; the length is even, and a spare byte after the NUL can be anything. A new line is `0A` (`text2ln`) |
| `10.00` | 26 | symbol placing: f64 x scale, y scale, turn; u16 flags, `0040` plain, `0041` mirrored (`mirrorx`, `symmirx`) |
| `11.00` | 40 | dimension settings, not decoded |
| `13.00` | 92 | dimension: u8 kind, u8, then f64 values (below) |

Text height set alone also sets the width (6, 4 by default; height 10 gives width 6.667).

A symbol placing has `03` (where), `10`, then `0C` with the symbol's name as typed
(`symbols:mark`). **The symbol's shapes are not in the drawing**; they are in `mark.sym`.

### Dimensions

The number printed is not stored; it is worked out from the points. Chunk `13`, values from
byte 2. Horizontal (`dimhor`, kind 0): first point, second point, figure's place:
(20,50) (100,50) (60,70). Radial (`dimrad`, kind 6): figure's place (150,130), two zeros,
centre (100,100), two zeros, radius 25, 0, 25. Compare `dimhor` and `dimhor0` for the
precision: it is in chunk `11` or `13`, not decoded.

### Deleting

A deleted line is not written: `deleted` has the same length and record count as `line01`.

### Still open

- Chunk `11` and the tail of `13` (arrow type, precision, lead lines).
- The layer number of a named layer, and named lists of several layers.
- Offsets 62 to 81 of a view record, and the `.sym` file.
- Angular dimensions (kind 3 or 4, presumably): none could be made. Kinds seen are 0
  horizontal, 1 vertical (older `dimensions.xdr`), 2 linear (same), 5 diametric (same), 6 radial.
