# LandScape 1.0 native data, header and area records

These offsets were checked against the original in-program saves in [testdata](../testdata/README.md). LandScape accepts the files through **Project → Open**. The filename extension is chosen by the user. Integers are big-endian.

| Offset | Type | Meaning |
| ---: | --- | --- |
| 0 | Four bytes | Signature `57 BA FD 01` in all the native saves tested. |
| 4 | Signed 16-bit | Plan origin X in logical drawing pixels from the left edge of the black plan. |
| 6 | Signed 16-bit | Plan origin Y in logical drawing pixels down from the top edge of the black plan. |
| 8 | Signed 16-bit | Third origin component. All saves in this stage have zero. |
| 10 | 32-bit Motorola FFP | Plan scale in centimetres per logical drawing pixel. Default is `80 00 00 41` (1.0). |
| 14 | Six consecutive counted lists | Each begins with its own big-endian unsigned 32-bit record count and is immediately followed by that list's records. The first four lists are boundary, lawn, footpath and earth, in that order. Empty lists still have a four-byte count. The fifth and sixth were empty in the area-only files. |

An area record is a big-endian unsigned 32-bit type (1 boundary, 2 lawn, 3 footpath, 4 earth), one byte for the point count, one byte with observed value zero, and that many points. Each point is three signed 16-bit values, X, Y, Z. All tested areas have Z = 0. The saved outline repeats its first vertex as its last vertex, so a rectangle has 5 entries and a triangle has 4. Physical plan coordinates relative to the saved origin are the stored X and Y times the scale, with Y increasing down. Add the origin in pixel units to reconstruct on-screen positions before multiplying by the scale. The title bar shows centimetres with no fractional display.

The origin follows the exact closing click of the boundary tool. In `boundary-lawn.dat` it is (100, 41, 0) and the boundary starts at (0, 0, 0). In `boundary-only.dat` a closing click three logical pixels right of the first corner sets the origin to (103, 41, 0), and the matching first and last vertices are (-3, 0, 0). Adding the origin gives the same absolute first vertex (100, 41, 0) and the same visible rectangle.

| File | Count offsets for lists 1 through 6 | Length |
| --- | --- | ---: |
| `boundary-only.dat` | 14, 54, 58, 62, 66, 70 | 74 |
| `boundary-lawn.dat` | 14, 54, 94, 98, 102, 106 | 110 |
| `boundary-path.dat` | 14, 54, 58, 98, 102, 106 | 110 |
| `boundary-earth.dat` | 14, 54, 58, 62, 102, 106 | 110 |
| `boundary-two-paths.dat` | 14, 54, 58, 128, 132, 136 | 140 |

The path and earth fixtures have identical vertex triples for their inner rectangle and store it in different lists with different type values. The file with two paths stores them in placement order. Its first path is unchanged from `boundary-path.dat`, and the extra 30-byte record is type 3 with points (87, 34, 0), (191, 27, 0), (227, 16, 0), (87, 34, 0). Every table offset was checked to the last byte for these saves. A reader should retain the origin, FFP bits and observed-zero bytes until evidence warrants dropping them.

The scale pair `boundary-only.dat` and `boundary-scale-2.dat` differ only at offset 13, where the FFP exponent changes from `41` to `42`. The 640 × 246 and 1280 × 492 cm screen dimensions give the same pixel plan and doubles of all physical distances. FFP 2.0 is `80 00 00 42`. At the second boundary point the live relative readout changes from 401 cm to 802 cm. The editor's `What is` tree coordinates are raw relative drawing pixels. At the same planting position they remained (256, 75) in the 2 cm/pixel plan while the centimetre title showed (512, 150). [Typed scale](screen/editor/scale-x-1280.png) · [Doubled distance](screen/editor/scale-second-point.png) · [Tree coordinates](screen/editor/what-tree-scale.png) · [Title centimetres](screen/editor/tree-scale-title.png)

`area-overlap.dat` is 212 bytes with list counts at 14, 54, 94, 164, 204 and 208. The lawn and earth were placed after the paths, yet the records still group by object type. The object type carries more than the outline's appearance. In the documented final composition, the same area footprint can behave as ground, lawn or path. Use its type and the program's ordering before flattening it to geometric outlines or static fills. See the Draw stage for rendering checks.
