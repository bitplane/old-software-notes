# Text, dimension and section fixture observations

The saves use the same ProCadd `.DWG` header, entity and element framing as the [geometry fixtures](geometry-format.md). Offsets with `+` count from the start of the element.

| Element offset | Observed fields in the type `03` text elements |
| --- | --- |
| `+12` | Four small bytes. `00 00 00 00` in ordinary text [CTEXTA](../testdata/CTEXTA.DWG). `00 00 00 01` in the [CDIM](../testdata/CDIM.DWG) dimension label. The meaning of the individual bytes is open. |
| `+16` | Four little-endian floats: insertion X and Y, text height, and an apparent rotation field. With plain text the first two match the entity's minimum point, height is `0.5`, and the fourth is `0.0`. The dimension's label height is `0.1` and its fourth float is also zero. |
| `+32` | 16-bit little-endian byte count. |
| `+34` | Exactly the counted text bytes in these files, with no terminator. `MARK` gives length 4 and element size 38. `4"` gives length 2 and element size 36. |

`CDIM` contains one 338-byte entity. The type `03` label is followed by ten ordinary 28-byte type `01` line elements holding the dimension line, label leader, arrow-head strokes and extension lines. The two given points were (−2,0) and (2,1) inches. The stored extension endpoints differ from those exact points, consistent with the witness gaps in the editor. No separate type in this entity identifies a parametric measurement. Per-element coordinates and text suffice to reconstruct the picture. The grouping is worth preserving. The checked record supports survey points 7, 9, 10 and 13 (native text and finished dimension geometry).

[CSEC0](../testdata/CSEC0.DWG), [CSEC1](../testdata/CSEC1.DWG) and [CSEC2](../testdata/CSEC2.DWG) share identical 158-byte headers and identical 134-byte four-line rectangle entities. Each sectioned file appends one extra entity before the terminator. The partial 45° hatch in CSEC1 appends a 442-byte entity containing 15 lines. The full 30° hatch in CSEC2 appends a 1198-byte entity containing 42 lines. All are ordinary type `01` line elements. The checked hatch files have finished strokes with grouped membership, without a separate pattern record. The retained partial hatch is meaningful live geometry even though the creation tool reported an error.

In both section saves, each visually distinct stroke is stored three times consecutively, with identical attributes and coincident coordinates. There are five visually distinct strokes in CSEC1 and 14 in CSEC2. The reason for this duplication has not been established.

[CTEXTE](../testdata/CTEXTE.DWG) is CTEXTA edited in place from `MARK` to `MARS`. The files differ in one byte at address `0xd9`, changing `4b` to `53`. This isolates the last text byte from the sizing, position and attributes.
