# FelixCAD 5 LT FLX: additions from the pairs in `../testdata/fine/`

Adds to `../format.md`. Offsets are from the start of an entity record; little-endian.

## Base header
u16 type, u16 flags, [u16 layer index, flag 0x01], [u16 line type index, flag 0x02], u32 handle, u32 attributes, [double thickness, flag 0x08], [u16 colour, flag 0x10], body.
- line-layer-walls: flags 0x01, layer 1. linetype: flags 0x02, value 5 (DASHDOT, the fifth of the loaded INCH.LIN list).
- line-thick, point-thick: flags 0x08, 1.5. line-color-red: flags 0x10, colour 1.
- Same field order as worked out for FLX 3.0 (3.1b), where the handle is one u64.

## Compact 2D polyline (type 28)
+12 u32 count; +16 u16 variant; +18 double constant width; +26 8 bytes that differ between saves (pointer-like); +34 count x (x,y).
- Variant bits: 0x0004 plain, 0x0200 closed, 0x0010 bulges, 0x0020 varying widths.
- With 0x0010 or 0x0020, count x 3 doubles (start width, end width, bulge) follow the points.
- poly-wide: 0x0004, width 0.3, no array. poly-taper: 0x0020, (0.2,0.6,0) (0.6,0.6,0) (0.6,0.6,0).
- polyline-arc: 0x0010, bulges 0, 1.0, 0.414214. ring: 0x0214, width 0.5, two vertices, bulge 1 each.

## Part insertion (type 23)
+12 u32 variant; +16 XYZ; +40 u16 length and name; then doubles according to the variant.
| file | variant | doubles after the name |
|---|---|---|
| part-insert | 0x02 | none |
| part-insert-xy (2,3) | 0x0e | 2, 3 |
| part-insert-s2 (2,2,2) | 0x1e | 2, 2, 2, 2 (four, the fourth not explained) |
| part-insert-r45 | 0x22 | 45 (degrees) |
So 0x20 is rotation and 0x04/0x08 go with X/Y scale.

## Text (type 7)
- text-center: +12 holds the computed start point (x 3.335), the alignment point is (5,3), and the two u16 before it are 1, 0 (0, 0 in left-aligned text): horizontal justification.
- text-accent: the string is `e9 20 fc 20 b0 20 f8`, so strings are Windows-1252. This settles the open point.

## Others
- CHAIN is saved as type 13, the 3D polyline type (not type 28).
- DIMRAD and DIMDIA are type 18, like the linear ones, and the circle stays a separate record.
- POINT's 8 bytes after XYZ are zero with and without thickness.
- att-partdef: entity count 0, block count 1.

## `../read_flx.py` on the 44 files
Values it prints agree with what was typed. It stops (exit 1) on: line-color-red, line-thick, point-thick, linetype (flags 0x10, 0x08, 0x02); polyline-arc, poly-taper, ring, all-flx (polyline variants); part-insert-s2, -xy, -r45 (insert variants); chain (its type 13 record). It was not changed.
