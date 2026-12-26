# CYCAS 1.78 Amiga file format

These notes describe files written by the English Amiga CYCAS 1.78 FFP executable in the full 2005 release. The [fixtures](testdata/README.md) were created in the program. The installer drawings and symbols served as additional read-only checks. All offsets below are zero-based. Numeric fields are big-endian. Geometry uses IEEE binary64 metres and, where checked, angles in radians. Paper lettering size is in millimetres.

The Amiga format is distinct from the Linux 2.08 `CYCV` chunk stream. The Amiga signatures begin with `FORM` but do not use an IFF size or general IFF chunk table. The LightWave export does use IFF.

## Project, symbol, part and preferences

| Location | Type | Meaning |
|---|---|---|
| 0 | 12 bytes | `FORMCYB3001\n` for a project, `FORMCYB3002\n` for a symbol and `FORMCYB3003\n` for a part. |
| 12 | u32 | Number of layer entries. Zero in symbols, parts and the blank project. |
| 16 | 54 bytes × layer count | Layer table. The byte at +0 is the actual layer number. Name begins at +2 and ends at the first NUL. Remaining bytes are opaque. IDs may be sparse. |
| After layers | u32 | Total number of geometry records across the project. |
| After count | Variable | Geometry records, in file order, each with the layer number in its own header. |
| End | 8,408 bytes for project, four for symbol or part | Project preferences, or the short symbol/part trailer. |

A standalone `.prefs` is the same 8,408-byte preferences structure without a signature. The default fixture is byte-identical to `DAT/dia/default.prefs` and to the tail of the empty drawing. At +0 is u32 revision **2**, at +4 is the display-scale denominator (f64, **100** for 1:100) and at +12 is the active layer (u32). See the change to layer 1 in `05-layered.cyc`. The rest contains view and tool settings, including preset names and printer/plotter options. It is retained raw by the reader when requested.

An empty project takes 8,428 bytes. Layers without geometry can be absent from the table. All 10 bundled drawing files and the 11 original drawings use the same structural layout. The 93 bundled symbol files plus our symbol have the four-byte tail. The saved part has a zero-valued four-byte tail and retains the source layer index in the records. The saved symbol has a circle centre at the chosen insertion origin (0, 0). Reopening a symbol involves placing a fresh origin and rotation.

## Record header

| Offset | Type | Observed meaning |
|---|---|---|
| +0 | u8 | Geometry type |
| +1 | u8 | Flags. Seen as 0 in ordinary drawing records and 1 on the symbol/part records we saved. |
| +2 | u16 | Variant data. Kept raw. Immediately after window creation the wall has `01 00` here. A load and resave changes it back to `00 00` without changing the opening. |
| +4 | u16 | Layer number |
| +6 | u16 | Whole record length, including this header |
| +8 | four bytes | Style and other attributes. A plain black line has `00 00 01 00`. Our red solid wall has `00 00 06 00`. The exhaustive mapping of the four bytes remains open. |

Records are adjacent without alignment padding between them. The text record in `06-text.cyc` is 87 bytes, so the next record begins at an odd offset in `07-dimension.cyc`. Unlabelled flags and bytes can be nonzero. Do not assume every unused-looking byte is deterministic. Fixed strings have bytes after NUL in some bundled files.

After reopening `04-window.cyc` in a fresh emulator and saving a second copy, the two files differed by one byte at file offset 76. This is the first byte of the record's word at +2. The geometry and settings remained byte-identical.

## Geometry

Offsets here are relative to the start of each record, including its header.

- **1 · Line, 48 bytes.** XY at +12 and +30. A two-byte point field follows each XY. Checked by the 2D DXF export, where the coordinates are metres × 100. The line record also appears for every edge of the 2D hidden-line projection.
- **2 · Curve, 70 bytes.** Centre XY at +12 and two radii at +30 and +38. Three further f64 values start at +46, +54 and +62. Our complete circle has `2π, 0, 0` there, and equal 8 m radii. The DXF exporter writes it as an ARC with angles 0° and 360°. The individual start/sweep/rotation assignments for non-circular cases remain provisional.
- **3 · Text.** Anchor XY at +12, angle at +32, letter height in paper mm at +40, then three f64 values at +48, +56, +64. `WINDOW` in the text fixture starts at +80 and is NUL-terminated. Its height is 5 mm. Font and alignment details remain partly open.
- **4 · Dimension chain.** Angle at +16, letter height in paper mm at +24, u32 point count at +66. Each point record is 84 bytes. XY on the dimension line at point offset +0 and witness XY at +18. The previous segment's figure, if present, is at +36 (f64). The first value is zero in the fixture. The three later values agree with the three projected distances, within rounding. Override flags, secondary dimensions, numbering and text-style bytes have not been isolated.
- **5 · Wall.** Eight 26-byte XYZu16 corners at +12, four lower followed by four upper. At +220 is the u32 count of plan edges, +224 is opening count and +228 begins a NUL-terminated material name. Plan edges begin at +302, with two 18-byte XYu16 points per line. In the wall/window pair the corners are identical. The window adds four plan edges, one opening and a further 244 bytes following the edges. The first 208 bytes of that opening are eight 26-byte XYZ points, showing a 1.01 m rectangular opening from Z 1.00 m to 2.26 m. Multiple openings and all opening symbol fields remain open.
- **6 · Pattern.** u32 point-stream count at +82, then 18-byte XYu16 tuples. The shadow rectangle has four corners and a fifth `(0, 0, 00ff)` end marker. Angle, spacing and pattern style live before the point stream. Holes and compound topology were not isolated.
- **9 · 3D mesh.** Material begins at +12, NUL-terminated. u32 vertex and face counts at +32 and +36. At +42 are the u32 face sizes. The vertex array follows, each XYZ plus two bytes, then the faces' zero-based u32 vertex indices. The cuboid has eight vertices and six four-index faces. All 1,480 type-9 records in the bundled drawings and symbols obey the same framing.
- **11 · Room.** Text anchor XY at +12. The fixture has room number `01` at +200, area factor f64 at +220, and room height f64 at +236. u32 point-stream count at +248 followed by 18-byte XYu16 tuples. The final tuple in the rectangle is `(0, 0, ffff)`. The boundary gives about 48.17 m², volume about 120.42 m³ with height 2.5 m, matching the room label at the available precision.

## Exchanges

- **2D DXF** is ASCII group-code text with an ENTITIES section. Line and circle became LINE and full-turn ARC on DXF layer `301`. Coordinates are in centimetres. The fixture starts with TABLES and has no `$ACADVER` header.
- **3D DXF** writes 3DFACE records, including degenerate quads for triangles, on the layer named for the wall material. Both variants contain 34 faces. The standard export has Y from 0 to 116.666667 cm. **Flip-Y (Reflections)** reverses Y about the program's reflection reference and in this export has Y from 3983.333333 to 4100 cm. X and Z bounds match. The 3D export-selection requester is labelled **LWOB output mode** even for DXF. The final file requester correctly says DXF.
- **EPS** declares `PS-Adobe-2.0 EPSF-2.0` and creator `Cycas 1.75`, though generated in 1.78. This fixture contains a single stroked line and a full-turn arc. Ghostscript rendered it with the declared bounding box rounded up to whole pixels at 72 dpi.
- **HP-GL** uses `PU`, `PD` and `CI` for the test line and circle. The default plotter resolution is 0.0025 cm per unit. The 8 m radius appears as 3199 units after scaling to 1:100 and truncating. File output comes from the Plotter setup's Device/Filename field.
- **LWOB** is IFF `FORM` type `LWOB` with `PNTS`, `SRFS`, `POLS` and two `SURF` chunks. The wall has 18 float32 points and 10 polygons, material Wall. The wall faces with the window use repeated vertex indices to trace the hole.
- **RPL** is a text macro naming CYCAS 1.78. Ten `C_POLYGON` calls represent the same wall and opening, with a Wall material assignment. The RPL and LWOB geometry previews were drawn from their saved vertex/polygon data.

## Use the reader

```sh
python3 read_cycas178.py testdata/04-window.cyc
python3 read_cycas178.py --raw testdata/05-isometry.part
```

[read_cycas178.py](read_cycas178.py) validates sizes and counts, lists layers and entities, decodes the tested geometry and optionally includes each raw layer, record and settings block. It accepts the three native signatures and revision-2 preference files. It does not write native files or execute RPL. The reader was checked on all original native fixtures and on the bundled English drawings and symbols, without copying the maker's drawings into the fixture set.
