# ZPCAD .ZNG drawing format (from our drawings; reader `tools/zng.py`)

Big-endian. Magic `DA DA DA DA 01 02 63 00`. Bytes up to 0x100 are mostly zero (some constants). The drawing itself starts at 0x100 as a Detail record.

**File header** (before 0x100; the settings in force when saved, loading restores them):

| offset | what | shown by (testdata/fine) |
|---|---|---|
| 0x0A | u8 justification setting (LA_JUST) | JUST2, TXTJR |
| 0x0B | u8 line type << 4, pen setting | SETPEN, PEN7, TYP7 |
| 0x0C | number: text height | SETTXT |
| 0x14 | number: text width | SETTXT |
| 0x1C | number: text slant (radians, pi/2 = upright) | |
| 0x6A | u16 text character set (TX_SET) | TXTSETB, C, E |
| 0x9E, 0xA6, 0xAE | numbers x, y, h: the drawing area as given to SETAREA (-784.153, -500, 1000 normally) | AREA2, NUMBIG, NUMSMALL |

The hatch spacing SH_DIST is not stored (SETSHD is identical to BASE), nor is layer visibility.

**Number** = 8 bytes: sign, 8-bit exponent (bias 128, mantissa 0.1m), 55-bit mantissa (DEC D-floating word order 1234...). Read as an IEEE float, the first 4 bytes give 4x the value.
Angles are radians.

**Record** = u16 type (ASCII letter in the low byte), then, except for points: u16 layer (0-23; 20-23 = hatch layers S1-S4), u16 0, u16 attributes
(high byte = justification; low byte = line type << 4 | pen). ZPCAD itself shows layer, pen and type counted from 1.

**Groups:** there is no group record. Every member of a group except the last one in the file has another type letter; the last has the normal letter and ends the group.

| object | normal | grouped with the next object |
|---|---|---|
| line | `l` 0x6C | `m` 0x6D |
| circle/ellipse/arc | `e` 0x65 | `f` 0x66 |
| text | `t` 0x74 | `s` 0x73 (one less, not one more) |
| hatching | `S` 0x53 | `T` 0x54 |
| detail | `d` 0x64 | `c` 0x63 (one less) |

| type | object | data after the header |
|---|---|---|
| `d`/`c` | detail; the first `d` at 0x100 is the drawing itself | 4 numbers area x1 y1 x2 y2; u16 current layer (0x128); u32 mask of the layers that hold objects (bit 0 = first layer, bit 20 = S1; points do not count); 4 numbers (0,0,10,10 in the drawing itself); u16 n; n points (the frame, as given); then, for a detail, its own records ending with a type 0 (they include the frame's definition points) |
| `p` | point (construction point) | x y (no layer/attributes) |
| `l`/`m` | line | x1 y1 x2 y2 |
| `e`/`f` | circle/ellipse/arc | x y a b w u v (w = rotation; u=v=0 means full; counter-clockwise from u to v) |
| `t`/`s` | text | x y h b w sl; u16 character set (0-4 = A-E); u16 length incl. NUL; that many bytes (Atari character codes, 0x9E = sharp s) |
| `S`/`T` | hatching | u16 count; count x (x1 y1 x2 y2) |

There is **no object count**: objects follow each other until a type 0. A nested detail record is followed by its own objects and its own type 0, after which the parent's list goes on.
**Order:** objects are stored newest first (ORDERLC/ORDERCL, UGTEXT). Hiding a layer and redrawing before saving changed the order (PL2 against PL2HIDE: same objects, the hidden one last).
**Loading and saving again** reverses the order (SHPEN against SHBASE), as each object read goes to the front.
**Deleted objects** still in the bin are not in the file (DELETED is as long as BASE).
**Text position** x y is the left end of the base line. **Mirrored text** (COPY_REFLECT) is stored with a negative height, angle pi and slant 4.712 (MIRTXT).
**Mirrored arcs** are stored with rotation pi and u v such that the arc drawn is the complement of the mirrored one (MIRARC: a quarter became three quarters, and the program shows it so).
**Junk attributes:** the radius lines made by `LELLARCTRIM`/`LXELLARCTRIM` carry attribute words like 0x9Dxx, so a reader should not trust the three attributes to be in range.
`prosit.zng` (comes with the program) reads to its last byte with this table: its `f` and `c` records are grouped arcs and grouped details.

**No padding:** a text takes exactly its n bytes (NUL included), so later records may start at odd offsets and a file may have an odd length.

**Plain-text export:** `KL_WRITE("name.txt")` from `KLARTEXT.ZBS` lists every object except points, with plane, pen, typ, just and coordinates. It is the check for the reader.

`DIM.ZNG`: dimensions are plain `l`/`m`, `e`, `t` records; there is no dimension type. `DETAIL.ZNG`: one nested detail.

## Found while writing files

- ZPCAD refuses a hatching of 1024 lines. 1023 is the most.
- A text with font number 7 crashed it.
