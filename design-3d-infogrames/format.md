# Design 3D 1.0 file formats

## Native Object and Part

The file normally has no extension. It begins with three big-endian 16-bit integers. There is no magic string. The same layout accounts for all bytes in eight stock Objects, the stock rocket Part and the original drawings. Gold Disk's `DESIGN_ASC` dump independently confirmed the point, facet and palette interpretation. [Python reader](read_design3d.py)

| Table | Count and layout |
|---|---|
| Header | Three u16 values. Last zero-based object number, total points, total facets. An empty UI save has three zero values and still contains one all-zero object record. |
| Object records | `last_object + 1` records, 32 bytes each. Four u16 for first point, last point, first facet and last facet. Then six Motorola Fast Floating Point words, in order min X, max X, min Y, max Y, min Z, max Z. |
| Facet offsets | `facet_count + 1` u16. Offsets count words in the following index array. The first is zero, and the last gives that array's length. |
| Facet indices | Flat u16 array of one-based point references. Slice between consecutive offsets for each ordered face loop. Some loops repeat their first index. |
| Point records | `point_count` records of 38 bytes, detailed below. |
| Facet state | One u8 per facet in facet table order, followed immediately by the palette. The converter calls the value `etat`. Observed values are 0, 1, 2 and 3. Retain the raw byte. |
| Palette | 96 bytes of big-endian u16, **stored by channel**: 16 red values, then 16 green, then 16 blue (corrected 29 Dec 2026, see Additions). The components in ordinary files are 0–15. Multiply by 17 for normal 8-bit RGB. |

Record boundaries are consecutive even when the preceding array has odd length. Let **O** be the number of object records, **P** the number of points, **F** the number of facets and **I** the last facet offset. Then the byte count is `6 + 32*O + 2*(F+1) + 2*I + 38*P + F + 96`.

### Fast Floating Point

The top 24 bits hold the magnitude of a fraction scaled by 2²⁴. The low byte holds the sign in bit 7 and the exponent biased by 64 in bits 6–0. Decode as `sign × mantissa × 2^(exponent - 64 - 24)`. A zero word represents zero. For example `c0000045` decodes to +24 and `c00000c5` to −24. Do not treat the words as IEEE floats or align them separately.

### Point record

| Offset | Size | Field |
|---:|---:|---|
| 0 | 12 | X, Y and Z Fast Floating Point words |
| 12 | 1 | Color index |
| 13 | 1 | Unidentified byte, zero in stock drawings |
| 14 | 2 | Line-pattern mask, `ffff` for a solid line in the inspected files |
| 16 | 1 | Number of live connections, up to 10 in the stored representation |
| 17 | 1 | Unidentified byte, zero in stock drawings |
| 18 | 20 | Ten u16 connection slots, one-based point numbers in the live prefix |

Draw a simple wire edge for the two point numbers in a live connection, de-duplicating reciprocal links only where the visible result calls for it. Preserve direction, order, color and pattern on the points in the data model. Facet loops and wire connectivity are independent. A face can contain an edge absent from its wire graph. The original **Line** file has two connected vertices and zero faces.

Treat the object ranges as application metadata. Stock **Logo DESIGN** has a trailing object whose point range extends beyond the global number of points. Some objects have empty or gapped polygon ranges. The one-object test **Wedge** has point range 1–6 and facet range 2–5 as a saved Object and 0–6, 1–5 as a saved Part. Both have the same five physical facet records and the same six vertices. An importer should preserve the ranges and read all geometry from the global lengths. Do not derive table lengths from an object's last index.

The editor and the converter can normalize ranges differently. The 415-byte native Wedge and Wedge-green differ in exactly six bytes, all at point-record offset 12. The color and dash fields therefore belong to the point record. Neither native wedge contains text, a scale record, a view matrix or a separate lamp table. The editor-generated **Letter-L** contains point and facet geometry. Its text input is no longer an editable caption.

## Exchange files

| Output | Recognition and verified observations |
|---|---|
| VideoScape Object, VSO | ASCII `3DG1` on the first line, point count on the second, then that number of XYZ rows. Each remaining row begins with the number of vertices, then their zero-based indices and a trailing color. **Wedge.vso** holds 6 XYZ records and 10 polygon records. Each of the five native faces appears twice with opposite winding. Preserve both occurrences if round-tripping. Coordinates are formatted decimal approximations in general. |
| Wire drawing | ASCII beginning `32086`. The header gives a rectangle, scale fields and the title `DESIGN 3D`. A `-1` delimits either end of the body. Each tested path starts with `1 36`, four approximate bounds values and five integer attributes. Its `1 x y` points end at a lone `0`. **Wedge-wire** holds 20 outlines, five per view. It includes edge-on and repeated projected points. |
| Solid drawing | Same 32086 envelope, with ordered fill and outline path pairs. **Wedge-solid** holds 10 paths from the perspective projection. A last attribute of 1 marks the filled path in this export and 0 the corresponding outline. Wire and Solid paths have projection-space coordinates. The 32086 reader covers this exporter’s record subset. |
| Screen | IFF `FORM ILBM`, with `BMHD`, `CMAP` and `BODY`. The saved 640 × 256 image has four bitplanes and ByteRun1 compression in its bitmap header. The palette components use the high nibble, so viewers may need a 4-bit palette expansion for exact Amiga colors. |
| Animation script | Plain ASCII. One count followed by that many rows of six signed decimal integers. The counts in `simple`, `zoom`, `rot` and `tumble` are 36, 36, 29 and 37. The supplied `rot` also has a broken line and three surplus integers. `simple` and `zoom` each have one extra six-integer row. The reader groups the declared number of frames and preserves any trailing integers separately. **Tilt-script** varies only column two. This is external animation input and is never embedded in the native geometry. |
| Recorded animation | IFF `FORM ANIM` in the stock `DEMO`. An opening ILBM is followed by ILBM forms with `ANHD` and `DLTA`. Check the outer size and presence of delta frames to distinguish a completed recording from an interrupted file. |
| Converter dump | ASCII item counts, object frames, point coordinates, graph and palette with English labels. Each face ends with its raw state. `ASC_DESIGN` accepts this schema. It is useful as an independent cross-check on the binary reader. |
| Workbench companion | A separate `.info` icon may appear when saving. The icon can name a tool such as `3D:DESIGN 3D`. The geometry file opens from the editor without it. FS-UAE directory-mount `.uaem` sidecars are host metadata. |

## 3D font resource

The two disk sets' `3D_fonts/initial.f` files both occupy 9,472 bytes and differ in a handful of lowercase glyph coordinates. Their layout is 128 slots of 74 bytes indexed by ASCII code. Ignore the control-character slots when displaying the font. Several contain unrelated-looking object metadata. Printable slots have two metric bytes, then eight bytes whose nonzero entries give cumulative contour ends. Next come 32 one-byte X positions and 32 one-byte Y positions. Pair entries at the same index. The Font Editor draws Y downward. The two metrics appear related to the glyph bounds, but their exact advance and layout semantics remain unverified. Use the cumulative ends to discard unused coordinate slots.

The stock capital L has a single six-vertex contour. The lowercase i has two four-vertex contours. Their placement matches the font grid's interpretation, and the native L test has twelve vertices after the application gives the outline depth. The resource widens survey **point 12** to a separate font of polygon contours that become 3D geometry. A native scene saves the finished polygon geometry in this example.

## Implications for the shared drawing model

- **Point 66** covers the indexed points. Design 3D widens it from one referenced point table to an independent wire graph plus ordered facet loops, with a color and a dash bitmask per point. Keep the graph and the face loops even when they differ. A wire drawing assembled from face outlines alone loses standalone connections and can introduce edges the author omitted.
- **Points 5, 9 and 22** already cover indexed color, grouping and face-edge concerns. The compact native palette, stored object frames and ordered faces fit these. Preserve the original object ranges separately when repair or export changes the logical ownership.
- The separate six-column frame script extends **point 82** to a sequence of view operations that drives a rendered animation. Native geometry saves no camera track, and the ANIM stores the rendered frames. If the model wants to preserve how the pictures were made, represent the script as animation of a view with the original six values as data until all six meanings are tested.
- **Candidate for a new point if confirmed**. The native `etat` byte and two independent tables present possible face-joining or rendering state beyond the shared model’s edge visibility. The editor exposes **Joining** in the facet inspector, but no controlled pair proves which bits implement it. Retain the raw field and avoid a new survey number on this evidence alone. No changes were made to the shared survey.

## Reader use

```sh
python3 notes/read_design3d.py testdata/Wedge
python3 notes/read_design3d.py testdata/Wedge.vso
python3 notes/read_design3d.py testdata/Wedge-solid
python3 notes/read_design3d.py --script testdata/Tilt-script
python3 notes/read_design3d.py --font /path/to/3D_fonts/initial.f
```

The CLI emits JSON. Native face and connection indices stay one-based. VSO indices stay zero-based. Geometry for bitmaps and rendered animations can be decoded with ILBM/ANIM tools independently.

## Additions, 29 December 2026

From pairs written by `c/ASC_DESIGN` and dumped again by `c/DESIGN_ASC` (both Gold Disk, 1989) from a program disk with its
manual check intact. The editor was not run for these. Files: [testdata/fine](../testdata/fine/README.md). Offsets below are
file offsets in the 299-byte `sqbase` (one object, four points, one four-point facet).

- **The palette is planar, not 16 RGB triples.** With P the palette's start (file length − 96): red of entry *n* is at
  P + 2n, green at P + 32 + 2n, blue at P + 64 + 2n. In `sqbase` P = 203. Changing entry 1 from 15 15 15 to 15 0 0
  changes bytes 238 and 270 only. `read_design3d.py` read triples until now and is fixed. All 33 native files in
  testdata/fine with a dump beside them now give the dump's palette. The text dump prints triples, so the earlier
  comparison of the dump with the typed text could not show this.
- **Palette words are not clipped:** 255, 16, 4660 are stored as `00ff 0010 1234` (`xpal255`).
- **Colour is one byte** at point offset 12 (file 62). Typed 259 is stored as 3, and offset 13 stays 0.
- **Line pattern** is a big-endian u16 at point offset 14 (file 64); 0, 1, `aaaa`, `f0f0` and `ffff` are kept as typed.
- **Facet state** is one byte (file 202). 0–3 are kept; typed 258 is stored as 2. What the values mean is still open.
- **Connections:** ten slots. With eleven typed, the count byte holds 11, ten are stored and the dump prints 0 for the last
  (`hub11`). One-way links are kept as typed.
- **Frames and ranges are stored as typed.** The converter does not recompute the frame from the points (`sqframe`) or
  normalise object ranges (`sqrange0`).
- **Object vs converter:** `wedgecnv` differs from the editor-saved `Wedge` in one byte, offset 11 (first facet: 1 typed,
  2 as saved by the editor).
- **Numbers:** 0.1 is `cccccd3d`, 65536 `80000051`, 1000000 `f4240054`, −1000000 `f42400d4`, zero `00000000`.
- Point offsets 13 and 17 were 0 in every file; their use is still unknown.

### Running the converters without the editor

FS-UAE, Kickstart 3.1, our own boot drawer whose `s/startup-sequence` says `stack 40000`, `cd Results:`, then
`df0:c/ASC_DESIGN in/NAME.txt NAME` and `df0:c/DESIGN_ASC NAME NAME.asc`. Program disk in `df0:`, and
`--hard_drive_0_priority=10` so that the floppy does not boot. No `3D:` or `TOOLS:` assign was needed.

### About the disks

The workshop's `original/` ADFs are marked "[cr Mystix]" and carry "Cracked by MYSTIX" inside. The Bamiga Sector One part 18
program disk that earlier work here ran (SHA-256 `f7f27a86…`) says "Cracked by The Chameleon" inside. Neither was run for
these additions.


## Additions, 1 January 2027: checked in the editor

Editor from the Bamiga Sector One part 18 pair, FS-UAE A1200. Files: [testdata/fine](../testdata/fine/README.md).

- All 33 converter-made files load with Project > Load > Object. Saved again at once, each is byte for byte the same except
  the **first-facet number of every object, which goes up by 1** (u16 at file offset 10, and 42 for a second object).
  `sqrange0` (typed 0) also had its first point go from 0 to 1. Frames are **not** recomputed (`sqframe` keeps −5 25).
- **Range convention of editor-made objects:** a drawn Object has first point 1 and first facet **0** (`ed-rect`: points 1–4,
  facets 0–1; `ed-two-rects`: 1–8, 0–2, one object for two rectangles drawn without New; text: one object per letter,
  facets 0–16 and 17–24). The same model saved as Part has points 0–4, facets 1–1 (offsets 7 and 11). So do not slice the
  global tables by these fields without checking; take geometry from the global counts.
- **Facet state** (u8): 0 and 1 are filled by Solid Model; **2 and 3 are not filled** (the pane looks as it does with no
  facet). What else the two bits mean is open.
- **Fill colour:** with point 1 colour 2 and points 2–4 colour 1 (`sqcol1pt`) the facet `1 2 3 4` is filled in colour 2.
  One case only; it suggests the facet takes its first point's colour.
- **Wire and faces are independent on screen:** no links, no lines in the flat views, but the facet still fills
  (`sqnolink`). A one-way link is drawn. Unlinked or lone points draw nothing (`point`, `numbers`).
- **Palette:** words above 15 survive a load and save (`xpal255`). Project > New keeps the palette of the last file loaded.
- **Tenth link slot:** after load and save, `hub10` and `hub11` hold 1 in the tenth slot of point 1 where 11 was typed; the
  count byte is unchanged (10 and 11). Treat a tenth link from the editor with suspicion.
- **Line patterns** picked in the left strip are ordinary masks; the one used in `ed-rect-dashed` is `cccc`.
- **Empty drawing:** 136 bytes, three zero counts, one all-zero object record, one zero facet offset, the palette.
- **Degenerate shapes from the editor** are real input for a reader: a facet `1 2 1` (`ed-edge-from-polygon`) and 24
  coincident points in one facet (`ed-collapsed-from-ellipse`).
- The reader was compared with the typed values of 32 converter files: 31 agree in ranges, frames, facets, states, points,
  colours, patterns, links and palette; it rejects `hub11` (11 links) by design, though the editor loads it.
  `wedgecnv` is compared with `../Wedge` instead. It reads all the `ed-` and `resaved-` files.
