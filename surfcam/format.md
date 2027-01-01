# SURFCAM files

From the files in `../testdata/fine` and `../../testdata`, January 2027. Reader: `tools/readdsn.py`; `tools/check.py` compares it with the typed numbers (28 of 28 match). All numbers are little-endian; coordinates are float64, x y z.

## Both kinds: the start

| Offset | `.dsn` | `.dem` |
|---|---|---|
| 0x00 | bytes `e5 e5` | bytes `55 5e` |
| 0x02 | u16 600 | u16 600 |
| 0x04 | "NONE" | "SURFCAM Demo/Educational System" |
| 0x24 | "IGS2DSN" (what wrote it) | "SN DEMO" |
| 0x2C | "Version" | "6.1" |
| 0x34 | `18 f6 b1 7b` in every file from the converter | "DM" and two bytes that vary |
| 0x38 | "NONE" | "untitled" |
| 0x5E | records | scrambled |

The unit (inch or mm) is not stored: a millimetre IGES file gives the same bytes.

## `.dsn` records

They run from 0x5E to the end of the file, with no count and no end mark. A file with nothing in it is 94 bytes.

A **layer** record comes before its entities (seen with the converter's files): u16 6, u16 layer number, 4 zero bytes, 34 bytes of zero-ended name. 42 bytes.

An **entity** record starts: u8 type, u8 flags, u8 layer, u8 colour, u32 0. Then, from +8:

| Type | What | Body | Record length |
|---|---|---|---|
| 1 | point | 3 doubles | 32 |
| 2 | line | start, end | 56 |
| 3 | polyline | u16 n, n points. Closed = last point repeats the first | 10 + 24n |
| 7 | arc, circle | centre, normal, start direction (unit), sweep in radians (counterclockwise about the normal), radius: 11 doubles | 96 |
| 8 | spline through nodes | u16 n, u16 0, 5 doubles (not understood), then n x (point, derivative / L, L). Seen from IGES type 112, and as the curves of trim loops (flag 0x04) | 12 + 8(5 + 7n) |
| 12 | NURBS curve | u16 order, u16 n, 4 doubles (first two are the parameter range), n+order knots, n points, n weights | 44 + 8(order + 5n) |
| 13 | NURBS surface | u16 ku, kv, nu, nv, 52 bytes (zero in the flat ones), nu+ku knots, nv+kv knots, nu*nv points (u fastest), nu*nv weights | 68 + 8(nu+ku+nv+kv+4nu*nv) |

A circle is an arc with sweep 2 pi. Ellipses arrive as type 12 (order 3, 9 points). Only square orders and counts were checked on surfaces with ku = kv; `halfcowl` (orders 3 and 4, 5 x 11 points) reads with ku before kv, nu before nv.

Flags: 0x80 = hidden (the uncut surface in the trimmed parts of the older set). 0x04 = a curve of a trim loop.

Colour: SURFCAM's 0 to 15. The converter turns IGES colours 0, 2, 4 into 15, 12, 9.

### Not read

Trimmed surfaces (`tin`, `tout`, `tboth`, `tincw`, `ttwo`, `loops`, `halfcowl` in the older set). After the uncut surface comes either a type 5 record (the kept surface) or type 8 loop curves followed by records with other types (0x12, 0xC2 seen) that hold 32-bit floats. The reader stops there.

## `.dem`

The 94-byte start is readable. The rest is scrambled and differs each time the same drawing is saved (`line.dem`, `line-again.dem`: 2299 of 2402 bytes differ). The demo does this on purpose; nothing was done to undo it.

The length still follows the contents. An empty drawing is 2346 bytes, and each thing adds what its `.dsn` record would: a line 56 (`many.dem`: 2346 + 273 x 56), a point 32, an arc or circle 96, a polyline 10 + 24n, a named layer other than 0 42. A text adds 286, plus the length of a second line and one. A deleted line adds nothing.
