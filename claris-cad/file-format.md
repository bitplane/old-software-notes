# Claris CAD 2.x file structure

[read_claris_cad.py](read_claris_cad.py) is a Python 3 inspection reader.
It accepts an extracted data fork or the MacBinary files in
[testdata](../testdata/README.md). It reports the underlying physical
records with offsets, bounds, type flags and decoded fields where identified.

```sh
python3 notes/read_claris_cad.py testdata/line-a.cad.bin testdata/line-b.cad.bin
python3 notes/read_claris_cad.py testdata/library.cad.bin
```

## Forks and document sections

- A normal drawing has Finder type `CAD2`, creator `CCAD` and the
  signature `CAD2D2` at offset 0 in its data fork. Stationery has Finder
  type `CST2` and signature `CST2D2`. Both use big-endian fields.
- Keep the resource fork for opening files on a Macintosh. Even a blank
  drawing from this installation contains 5,029 resource bytes. Ordinary
  geometry in the fixtures is in the data fork. The reader skips the
  resource fork. MacBinary keeps both forks, the type and the creator.
- The leading document settings and style tables vary in size. In the
  simple one-layer drawings the layer descriptor begins at `0x3c8`.
  In the text and dimension drawings it begins at `0x3da`. The layer
  descriptors are contiguous 128-byte records followed by the layer
  names as counted MacRoman strings. Their order can differ from the order
  of the names. Offset 0 within a descriptor has the layer ID in the low
  31 bits. Offset 8 is the stored record count and offset 120 is its
  byte count. Offset 124 is a name index of the form `8 + 4 × index`.
- Six serialized heaps follow the names. Each starts with its own
  inclusive 32-bit byte count. In the files checked here, the first is
  264 bytes and its used size is `8 + 4 × layer count`. The entry words
  at offset 8 start at 4 and increase by 8. The reader verifies this
  index, the Pascal strings and the descriptor sizes together to locate
  the table. The preceding style tables remain undecoded.
- With no library entries, the second heap has size
  `4 + 8 × layer count`. An extra eight bytes in that size correspond
  to each library entry. After that heap are eight additional bytes
  per library item, then the counted names. The native `Library` and
  tutorial `FLOORPLAN LIBRARY` files each confirmed one entry. The
  two words before the names were both zero, so their coordinate order
  and interpretation remain unverified.
- Heaps 3 and 4 are an index and variable data for geometry. Heaps 5 and 6
  are an index and variable data for text. A reference into an index
  lands on a big-endian 32-bit offset relative to the start of its
  payload heap. The chunk at that offset begins with a word seen as
  1 on live chunks, followed by a size including those first eight
  bytes. In `Arc`, the reference is 8, the offset read from the index
  is 4, and the geometry chunk occupies 52 bytes. A text object's
  reference first selects a geometry chunk. That chunk's payload has
  the reference into the text index at offset 0 and a two-byte text
  length at offset 8. The caption and dimension label confirmed that
  two-step lookup.
- The six heaps are followed by optional auxiliary bytes and one
  contiguous object run per layer in descriptor order. The fixtures
  have no bytes between the final heap or library structures and the
  object runs. Two tutorial drawings had an intervening block. The
  reader can locate those runs when a length from the layer descriptors
  or the known end of the file yields consistent bounds and balanced
  group markers. The intervening fields remain undecoded. Excess bytes
  can follow the object runs, including nonzero data in some supplied
  tutorial files. The reader reports their length.

## 32-byte physical object record

| Byte offset | Meaning |
|---|---|
| 0, 4, 8, 12 | Top, left, bottom, right. Signed 16.16 page points at 72 points per inch. Raw Y increases downwards. In the fixtures this is relative to the sheet origin, which need not be the current ruler zero. |
| 16 | Flags. Changing selection or deleting a shape can leave these bytes different. The reader reports flags as stored. |
| 17 | The low five bits give the kind. High bits can distinguish variants of a kind. |
| 18–19 | Pen and pattern bytes as stored, without resolving custom definitions. |
| 20–23 | Style-related word. The tested plain lines had `0x00060000`. |
| 24–27 | Kind-specific. For a straight line it can contain an angle in radians as signed 16.16 in the low 24 bits. For arcs, walls and text examples it is an index reference. Groups also use this field for structure. |
| 28–31 | Kind-specific. In the plain-line pair the word changes from 0 to 7 when the Object ID is assigned. Other records use it for different purposes. |

The simple horizontal line bounds are as much as 0.14174 points outside
the endpoints, which is half the width of the selected 0.1 mm pen.
The reader reports the stroke-inclusive **bounds**. The raw line
with displayed endpoints `(1, -2)` and `(5, -2)` contains, to three
decimal places, bounds `[71.858, 143.858, 360.142, 144.142]` in
left/top/right/bottom order. The angled line in `Layers` stores
`0x9687` (about 0.5880 radians) at offset 24. The caption text is a
MacRoman payload. The tested circular arc has stored start and sweep
315° and 135°, with a 108-point radius. These angles fit a QuickDraw-style
top-zero, clockwise convention.

The checked kinds are 1 text, 2 line, 3 rectangle, 5 circle,
6 circular arc, 13 wall and 26/27 group delimiters. Dimensions and hatches
include drawing primitives between the group records. The linear
dimension stores text `3.000` and line/arrow graphics. The L-shaped wall
has two records of kind 13, each referencing a geometry chunk. The
layered example keeps the old record for a circle that was deleted
from one layer and redrawn on another. Readers building a visible drawing
need more flag and style decoding than this structural reader performs.

## Other output

- The PICT export has Finder type `PICT`, creator `CCAD` and no resource
  fork in this example. Its 512-byte lead-in starts with `CAD2D2`.
  The QuickDraw picture begins at byte 512 with the two-byte size and
  the picture bounds. Use the Finder type or the picture structure to
  distinguish this export from a raw native drawing that has the same
  leading signature.
- The MacDraw II export made by the XTND filter has Finder type `DRWG`,
  creator `MDPL`, and two forks. It is a distinct format.
- Object Data is text with tab separators and classic Mac line endings.
  The single line export is the bytes `7\t1\t4.00000\t0.00000\r` for
  the assigned ID, count, measured length and area.

The inspection reader was checked on the original workshop fixtures and
the supplied CAMERA, CAMERA (Complete), DRILL ADAPTER, FAN SHROUD,
FLOORPLAN, FLOORPLAN (Complete) and FLOORPLAN LIBRARY data forks. Those
tutorial files are absent from the fixture set. Full rendering,
stationery resource decoding, and exact geometry and semantics for
every object kind remain outside this reader's coverage.
