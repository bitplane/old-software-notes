# ZPCAD .ZNG drawing format (from our drawings; reader `tools/zng.py`)

Big-endian. Magic `DA DA DA DA 01 02 63 00`. Bytes up to 0x100 are mostly zero (some constants). The drawing itself starts at 0x100 as a Detail record.

**File header** (before 0x100), numbers as below: 0x0C text height, 0x14 text width, 0x1C text slant (the settings in force when saved; loading restores them: 5, 30 or 60 in our files).

**Number** = 8 bytes: sign, 8-bit exponent (bias 128, mantissa 0.1m), 55-bit mantissa (DEC D-floating word order 1234...). Read as an IEEE float, the first 4 bytes give 4x the value.
Angles are radians.

**Record** = u16 type (ASCII letter in the low byte), then, except for points: u16 layer (0-23; 20 = hatch layer S1), u16 0, u16 attributes
(high byte = justification; low byte = line type << 4 | pen). ZPCAD itself shows layer, pen and type counted from 1.

| type | object | data after the header |
|---|---|---|
| `d` 0x64 | Detail / the drawing | 4 numbers area x1 y1 x2 y2; u16 probably the current layer (8 in TRIM.ZNG, saved with layer 8 current; 0 in our other files; 4 and 5 in samples); **u32 mask of the layers that hold objects** (bit 0 = first layer, bit 20 = hatch layer S1; points do not count); 4 numbers (0,0,10,10 in the drawing itself); u16 n; n points (frame); then, inside a detail, its own objects ending with a type 0 |
| `p` 0x70 | point (construction point) | x y (no layer/attributes) |
| `l` 0x6C | line | x1 y1 x2 y2 |
| `m` 0x6D | line, grouped with the next object | as `l` |
| `e` 0x65 | circle/ellipse/arc | x y a b w u v (w = rotation; u=v=0 means full) |
| `t` 0x74 | text | x y h b w sl; u16 character set (0-4 = A-E); u16 length incl. NUL; bytes, padded to even |
| `S` 0x53 | hatching | u16 count; count x (x1 y1 x2 y2) |

There is **no object count**: objects follow each other until a type 0. A nested `d` record is followed by its own objects and its own type 0, after which the parent's list goes on. The word once taken for an object count is the low half of the layer mask (LAYER1: 2 = layer 1; SHADE: 0x00100001 = layers 0 and 20; `wuerfel.zng`: 0x3C1F).
**No padding:** a text takes exactly its n bytes (NUL included), so later records may start at odd offsets and a file may have an odd length.
The radius lines made by the trim functions `LELLARCTRIM`/`LXELLARCTRIM` carry junk attribute words (0x9Dxx: just 157, pen/type varying), so a reader should not trust the three attributes to be in range.
Group flag seen only for lines. Not checked: justification -1, group codes of other types.
The reader reads all our .ZNG files and the sample drawings `wuerfel.zng` and `x2y2.zng` to the last byte. `prosit.zng` has two record types that our drawings do not:
`f` (0x66): header, then 7 numbers (x, y, two equal factors such as 1.0 or 1.5, three zeros); it looks like a placed, scaled copy of something. The reader reads it.
`c` (0x63): header, 4 numbers, u32 0, u16 1, 4 numbers, u16 4, 4 points ...; not decoded. The reader stops at the first one (0x21234 of 0x294dc).

**Plain-text export:** `KL_WRITE("name.txt")` from `KLARTEXT.ZBS` lists every object except points, with plane, pen, typ, just and coordinates. It is the check for the reader.

`DIM.ZNG`: dimensions are plain `l`/`m`, `e`, `t` records; there is no dimension type. `DETAIL.ZNG`: one nested detail.
