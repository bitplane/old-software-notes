# LandScape 1.0 file formats

## Editable garden data

Steve Goddard's Amiga LandScape 1.0 writes its own binary format through **Project → Save → Data**. Its **Project → Open** reads these files. The program leaves the extension entirely to the user. The workshop fixtures use `.dat`. The findings below were checked against original in-program saves. All multibyte fields are big-endian.

| Offset | Representation | Meaning |
| ---: | --- | --- |
| 0 | 4 bytes | Signature `57 BA FD 01`. |
| 4 | 3 × signed 16-bit | Origin X, Y and Z in logical drawing pixels. X increases right and Y increases down. Z is zero in the checked files. |
| 10 | Motorola FFP word | Centimetres per logical drawing pixel. `80 00 00 41` means 1 and `80 00 00 42` means 2. |
| 14 | Six successive counted lists | Boundary, lawn, footpath, earth, an unobserved kind, then plants. Each list has a 32-bit unsigned count followed immediately by that list's records. Every list header is present, even when the count is zero. |

The FFP word has a 24-bit unsigned mantissa in the high bits, then a sign bit and a seven-bit exponent biased by 64. The mantissa is interpreted with its binary point before all 24 bits. Therefore the positive value is `mantissa × 2^(exponent − 64 − 24)`. The sign bit negates that value.

The first four lists use the same area record. It starts with a 32-bit type (boundary 1, lawn 2, footpath 3, earth 4), an 8-bit point count and one reserved byte observed as zero. Then come that many points, each a signed 16-bit X, Y, Z triple in logical pixels relative to the origin. The closing point repeats the first point, and is included in the count. The most seen is 252 (`fc`): the program closes an outline itself after the 251st clicked point. The boundary origin comes from the closing mouse click, which may be several pixels from the repeated vertex. [Area and scale evidence](format-areas.md)

The fifth list count is zero in all checked saves. The executable contains information strings for small and large stones and paving stones, but the released editor has no tool to place them. No specimen ties that list to those strings. A reader that encounters a nonzero count must retain the remainder and report that it cannot locate the following plant list.

### Plants

The sixth list has 18-byte records in placement order. For the boundary-only flower fixtures, its count is at byte 70 and its first record begins at byte 74.

| Record offset | Representation | Meaning |
| ---: | --- | --- |
| 0 | 3 × signed 16-bit | Plant anchor X, Y, Z in logical pixels relative to the saved origin. Z is zero in the checked files. |
| 6 | Unsigned 32-bit | Plant subtype code. |
| 10 | Unsigned 32-bit | Flower colour code. For trees and non-flowering plants it holds whatever colour the chooser last had (`plant-tree-after-blue.dat` has 3): ignore it there. |
| 14 | 4 bytes | A memory address left over from the running program. `00 20 23 94` in every record made on a machine with 8 MiB of fast RAM, `00 00 18 7c` in one made with no fast RAM (`testdata/fine/plant-tree-no-fast-ram.dat`). It is kept unchanged when such a file is opened and saved again on the other machine. Ignore it; preserve it when rewriting. |

| Codes | Choices in order |
| --- | --- |
| 3–5 | Dwarf Deciduous, Small Deciduous, Medium Deciduous |
| 6–8 | Dwarf Fir, Small Fir, Medium Fir |
| 9–11 | Small Plant, Medium Plant, Large Plant |
| 12–13 | Small Hedge, Medium Hedge |
| 14–16 | Small Flower, Medium Flower, Rose |
| Flower colour 0–4 | Red, Orange, Yellow, Blue, Multi |

Multiply relative X and Y by the scale for centimetres relative to the saved origin. Add the origin in pixels to recover the absolute drawing pixel position first when needed. **What is** displays the relative raw pixel values even when the scale is 2 cm/pixel. The planting coordinate readout in the title bar uses centimetres.

`plant-red.dat`, `plant-blue.dat` and `plant-multi.dat` independently place a Small Flower at (195, 68, 0) on the same boundary and scale. Their only differing byte is at file offset 87, the low byte of the colour field. The reopened plan symbols are pixel-identical. **What is** reads the current planting colour preference. It called separately saved red and blue Small Flowers red at startup, then called both blue after choosing Blue in **Plant** without placing a plant. A blue fixture's resave retained the blue code. `plant-coincident.dat` stores two independent records, an earlier multi-coloured Small Flower and a later Dwarf Deciduous, at the same exact anchor. The editor initially picks the flower. Its deletion makes the tree accessible at the same position. [Colour query evidence](explored.md#c-plant-types)

The record preserves a built-in generator choice and a flower-colour mode. It has no stored plant geometry. LandScape's manual and release notes describe the procedural construction and say **Multi** chooses a colour independently for each bloom. The garden file contains no explicit seed, bloom placements, heights or camera. Finished renders of the red and blue fixtures used their respective stored colours regardless of the **What is** result. Rendering the same red fixture on two fresh launches at the same viewpoint changed 40 image pixels, all in the flower. Keep the numeric subtype and colour even when a renderer can draw only a generic plan symbol. Preserve distinct plants with shared anchors. [Enlarged render comparison](screen/draw/flower-pixels.png)

### Reader

[read_landscape.py](tools/read_landscape.py) takes a native file and emits JSON with the interpreted scale, raw scale word, origin, separate areas and plants, and pixel and centimetre coordinates. The reader retains area type and reserved bytes, plant type and colour codes, and the unknown plant word. When it cannot locate subsequent records, it reports the stopping point and preserves the undecoded remainder.

```sh
python3 notes/tools/read_landscape.py testdata/plant-catalog.dat
```

The Python entry point is `read_plan(data: bytes)`. Short records and a different header raise `ValueError`. The CLI reports these errors with the filename. All 14 native fixtures can be reconstructed byte-for-byte from the parsed fields. Opening and resaving the plant catalog after a full emulator restart also produced the same bytes. [Fixture inventory and reopen pictures](../testdata/README.md)

### Empty plans, scales and order

A save made with no boundary is 44 bytes: origin 0, 0, 0 after a fresh start (the previous garden's origin after **New**), scale word `00 00 00 00`, boundary count 0, and a lawn count of **1** followed by one null record (type 0 at offset 22, point count 0, reserved 0, no points). The other lists are empty. The program cannot open such a file itself (**Error while reading from file.**).

Scale words seen: `80 00 00 41` = 1, `c8 00 00 41` = 1.5625, `82 14 d0 42` = 500/246, `a0 00 00 43` = 5, `c8 00 00 47` = 100 cm per pixel. Values below 1 cannot be typed. The stored origin is the closing click as (screen x + 1, screen y − 10) on the 640 × 256 screen. Records within a list are in the order drawn; deleting an object removes its record and leaves no trace. A reopened plan is redrawn list by list, so where outlines of different kinds cross, a few pixels can differ from how it looked while being drawn.

## Picture exports

The editor's **Project → Save → IFF** and the finished render's **Project → Save (IFF)** write the same kind of Amiga bitmap. Each writes the entire custom screen, including the grey LandScape title bar. The mouse sprite and menus are absent. The plan image shows the white boundary and other editor outlines. The perspective has filled ground surfaces and generated plants. It leaves the boundary outline out. The tested exports have no separate garden objects, scale or camera data. **Project → Open** rejects them. Under CLI launch it returns to the shell with `This is not a LandScape data file.`

The exported PAL screenshots form `FORM ILBM` files. The 32-bit big-endian FORM length is the file size minus eight. The following chunks were found and verified in both original area exports.

| Chunk header offset | Chunk | Payload |
| ---: | --- | --- |
| `0x0c` | `BMHD` | 20 bytes. Width 640, height 256, x and y 0, four bitplanes, no mask, ByteRun1 compression (`1`), transparent-colour field 0, aspect 1:1, page 640 × 256. |
| `0x28` | `CMAP` | 48 bytes. Sixteen RGB triples. The editor and the renderer use different entries for some colours. |
| `0x60` | `BODY` | ByteRun1-compressed, scanline-interleaved bitplanes. Decoding gives four 80-byte plane rows per image row, 81,920 bytes in total. Each row starts a new ByteRun1 stream. The low bit of the colour index comes from the first plane. |

The original area plan is 7,932 bytes with a 7,827-byte BODY and a pad byte. The area perspective is 9,012 bytes with an 8,908-byte BODY. The three single-flower perspectives and the paired first-garden exports have the same header and chunk layout. All seven streams decode through the final plane row. Text and grey title bar are raster pixels. To reproduce exactly how an original PAL monitor displayed them, take the Amiga screen mode and display aspect into account. The encoded aspect is 1:1. A save interrupted by soft reset left the placeholder size `80 00 00 01` in both the FORM and BODY headers and only part of the BODY. Wait for the completed file before restarting.

FFmpeg independently decoded the IFFs as `iff_ilbm`. The testdata PNGs show the decoded pixels at the file's native aspect, without resizing. For example, from the `new` directory:

```sh
ffmpeg -i testdata/area-plan.iff -frames:v 1 area-plan.png
```

[Plan bitmap reopened](../testdata/screen/area-plan-reopened.png) · [Perspective bitmap reopened](../testdata/screen/area-render-reopened.png) · [LandScape rejects the plan IFF](screen/draw/iff-rejection.png)
