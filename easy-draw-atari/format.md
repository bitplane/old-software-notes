# Supercharged Easy-Draw 2.26 file formats

The Atari ST editor saves drawings as little-endian GDOS GEM 1.01 metafiles. SuperCharger also saves big-endian monochrome IMG bitmaps and can write a companion GEM that refers to a bitmap. The editor's User Pattern panel writes standalone PAT tiles. Save and reopen were tested on an emulated Atari ST with the files in [testdata](testdata/README.md).

[read_easy_draw.py](read_easy_draw.py) reads GEM headers and records without discarding unfamiliar instructions. Run it with a filename to get JSON. The file offsets it prints are byte offsets from the start of the file. It also reads PAT tiles and decompresses one-plane version 1 IMG. For example:

```sh
python3 read_easy_draw.py testdata/LINE.GEM
python3 read_easy_draw.py testdata/DIAG.PAT
python3 read_easy_draw.py testdata/PIXEL.IMG --pbm pixel.pbm
```

This is a record-level reader. It reports geometry and style events in file order. It leaves GEM font lookup, VDI playback, actual figure construction, and conversion to an interchange format to the caller.

## GEM header and framing

| Zero-based word | Contents seen |
|---|---|
| 0 | `0xffff` magic |
| 1 | Header length in words, normally 24 |
| 2 | Metafile version 101 for 1.01 |
| 3 | Coordinate mode 2, raster convention |
| 4–7 | Drawing extents, signed Xmin, Ymin, Xmax, Ymax |
| 8–9 | Physical output area, X and Y in tenths of a millimetre |
| 10–13 | Coordinate rectangle, lower-left X/Y then upper-right X/Y |
| 14 | Flags. Bit 0 set on the converter's bitmap wrapper |
| 15 onward | Reserved or additional header words until the declared length |

Word pairs in the default Letter portrait drawing frame range from `(-3640, -4550)` at upper left to `(3640, 4550)` at lower right. The saved output area is 203.2 × 254.0 mm, which is the printable 8 × 10 inch work area. Coordinates increase right and down. For a paper-space conversion of these files, subtract the upper-left coordinate and scale each axis by the physical dimension divided by the coordinate span. Preserve the original coordinate bounds. A negative coordinate is ordinary, and an object can extend beyond the printable area. The explicit bounds and size in the header take precedence over a hard-coded conversion.

Each record begins with four 16-bit little-endian words: opcode, point-pair count, integer count, and VDI subfunction. The points are signed X,Y word pairs, followed by the integer words. A lone `0xffff` ends the stream. The reader preserves data after the end marker as hexadecimal. A record that overflows the file is reported as truncated.

## Drawing contents

Metafiles contain a stream of drawing and state-change instructions. A drawing can omit a style change if that state already applies from a preceding instruction. For example, both controlled line files start with VDI line type 1, then only `DASH.GEM` changes it to 2 immediately before its line. Both lines have identical two-point geometry and header extents. The value of the fourth record word is relevant for dispatch on GDP and escape opcodes. On ordinary VDI calls it can be a leftover value. For instance the exact same line opcode 6 can carry a fourth word of 99 or 1. Do not reject an ordinary polyline because this field is nonzero.

| Feature | Record interpretation |
|---|---|
| Stroke | Opcode 6 with its vertices. A line is a two-vertex polyline. Type, width and end styles are ordinary VDI state (15, 16 and 108). |
| Rectangle | In `RECT.GEM`, the figure contains GDP 11/1 with opposite corners and then a closed five-point opcode 6 outline. The fill and stroke together make one editable figure. |
| Rounded rectangle | GDP 11/9 and 11/8 carry the filled and outline representations with the same pair of corners. |
| Ellipse | In `HAPES.GEM`, GDP 11/5 is accompanied by a 11/6 outline with angles 0 and 3600. The first point is the centre and the next is the radius pair. Angles on that outline are tenths of a degree. |
| Circle and pie | In `CURVES.GEM`, the circle is an ellipse with equal radii (550, 550) and a full-range outline. The 90° circular sector is GDP 11/7 with equal radii (560, 560), with a separate 11/6 arc and a two-segment radial outline. |
| Text | VDI 8 and GDP 11/10 carry character words. Keep text positioning and styles. The latter has two spacing parameters before the characters. Resolve the face and available sizes through GDOS or substitute a metrically similar font. |
| Fill | VDI 23–25 select interior, pattern and colour. Standard VDI 112 sets user patterns if present. Easy-Draw also keeps its user tile in private settings. |
| Group and figure markers | Standard 5/99 codes 10 and 11 begin and end a VDI group. The tested Easy-Draw group instead ends with private 151 and VDI 10 records after its members. Codes 80 and 81 surround graphics instructions belonging to one complete figure. Do not emit a second object just because there are separate paint and stroke operations in the same figure. |
| Bitmap placement | Escape 5/23 carries two destination corners, five integer controls and the filename with one byte per word. The control words are preserve-aspect, X and Y whole-step scaling, horizontal alignment and vertical alignment. The placed sample sets preserve and leaves the other four at zero. |

VDI metadata for figure and group boundaries follows the Atari GEM specification. The published opcode meanings and observed payloads are distinct sources. [Atari Compendium, Appendix C](https://bus-error.nokturnal.pl/atari_compendium/html/appendc.htm) · [GEM VDI escapes](https://www.seasip.info/Gem/vdi5.html) · [GEM metafile record layout](https://www.seasip.info/Gem/ff_gem.html)

### Easy-Draw private records

The editor inserts Escape 5/99 integers above the Atari-reserved range ending at 100. Keep these when round-tripping a file. The following controls are constrained by file comparisons. The reader exposes the rest verbatim.

- 150 commonly has one parameter, 3. Ordinary drawings in the test set have 160 with one zero. The placed-bitmap drawing has 159 with one zero. Exact meanings are unresolved.
- 158 has 38 integer words including the extension number. Index 1 matches the application version, 226. Index 2 matches the figure count in the simple specimens. Index 12 changes from 0 to 228 when **Page → Grid → Snap** is enabled in `SNAP.GEM`. Index 13 is 228 in both line files. This is consistent with the horizontal snap step being copied from the grid when enabled. The exact axis/origin interpretation needs spacing and unit pairs. It is the only changed byte between `LINE.GEM` and `SNAP.GEM`, at zero-based offset 292.
- Index 16 contains 1 in `LINE.GEM` and 2 in `DASH.GEM`, consistent with the current line style. The actual dashed figure also gets an explicit VDI line-type instruction. Indexes 22–37 hold sixteen default checkerboard words (`aaaa, 5555` alternating).
- `GROUPED.GEM` is `CURVES.GEM` with Arrange → Create applied to its three figures. Its settings count changes from 3 to 4 and the stream appends `(151, 3)` and `(10, 2)` after the unchanged member instructions. The group selects as a single figure after reload. Earlier sample files also contain several 151 records before one 10, so preserve the order and do not assume the two payload values always agree.
- 152 introduces a text block in `CURVES.GEM`, with five further words `1, x, y, width, height`; the last four match the box drawn on the page. 153/0 closes the block and 154/−32768 appears between the two text calls where Return was pressed. The supplied contemporary drawings contain other private extensions in the 151–157 range. This reader keeps their point and integer arrays. A full meaning for all record types, their data, and text encoding is still open.

## IMG and the GEM companion

A version 1 IMG starts with eight big-endian unsigned words: version, header length in words, plane count, repeat-pattern length in bytes, X/Y pixel pitch in microns, width and height in pixels. `PIXEL.IMG` is 96 × 84, one plane, 318 μm square pixels, with a two-byte pattern length. Each row expands to `ceil(width / 8)` bytes, most-significant bit first. A set bit is black.

- A row can start with `00 00 ff n`, repeating the following decoded row `n` times.
- `80 n` takes the next `n` literal bytes.
- `00 n` repeats the pattern bytes that immediately follow `n` times.
- Any other byte encodes a solid run. Its upper bit is the fill value, and the lower seven bits give the byte count.

The 94-byte `PIXEL.GEM` companion has the bitmap-wrapper flag, extent `(0, 0, 95, 83)`, one 5/23 bitmap record and the terminator. It references the basename `PIXEL.IMG`. By contrast, the editor's Image tool generates a normal drawing such as `PLACED.GEM` whose bitmap record remembers the guest location used when placing the bitmap. Keep the guest path at hand or reinsert it after a move.

The converter writes physical source pitch in the IMG and intended page size in the GEM. Preserve these independently, as well as the bitmap's width and height in pixels. The GEM 5/23 operation can keep its aspect ratio within a destination box and can use whole scaling steps on either axis. The existing survey covers attached rasters and separate paper size. A common raster placement representation also needs the fit policy and alignment if it is to preserve this GDOS behaviour across different devices. The experiment established the aspect flag and separate destination box. The rest of the scaling and alignment controls are documented GDOS semantics and were not changed by the 2.26 editor here.

## PAT and the drawing model

A standalone PAT is 32 bytes. Read it as sixteen big-endian words, one row each, with the leftmost square at bit 15. `DIAG.PAT` was drawn in the tile editor from eight clicks after Clear, then saved and loaded back into a different cleared grid. The row words start `8000 4000 2000 1000 0800 0400 0200 0100`, followed by eight zero rows. Embedded checkerboard settings within the GEM instead follow the little-endian VDI word order.

Survey points 4, 8, 9, 12 and 15 cover the main paper-space, resource, grouping, pattern and linked-file requirements. Two details to keep available for interchange or lossless editing are the repeating 1-bit fill tile (as pattern data, rather than hatch geometry) and the working snap grid stored separately from the drawn objects and the grid display. The latter is demonstrated by the unchanged line and changed setting in the LINE/SNAP pair. No new survey number is assigned here.

## OUTPRINT settings

A `.LIS` is an OUTPRINT job list. The tested file is 480 bytes. It starts with ten bytes `!!!!Batch\0`, a big-endian unsigned member count and the slots for up to 36 filenames. Each slot holds 13 bytes, with the name as an ASCII string terminated by zero. OUTPRINT requires the list and its named drawings to share a directory. The file stores names without the directory prefix.

`.OPT` is the OUTPRINT options block. The tested file is 204 bytes, with `!!!!!OPTIONS` in the first 12 bytes. Selecting 10 seconds under Options → Screen before Save Options gave the big-endian word 3 at offset 14 and the big-endian long 10000 at offset 16. Starting from the distributed default both were zero (wait for key). The reader exposes those fields and keeps the rest raw. `DEFAULT.REM` is the device remarks and defaults used by OUTPRINT, as described in the March 1988 release notes. The list and options hold no geometry.

## Compatibility checks

The record reader walked the published original disks' six program-disk GEM files, 26 of 27 SuperCharger-disk GEM files and all 26 monochrome IMG files to the end. One bundled wrapper, `TIGER.GEM`, has a byte-swapped first record opcode, point count and subfunction relative to the other wrappers. The reader reports a truncated record there instead of guessing. The original examples were used for format checks only. The test files in this directory were made in 2.26 and its supplied converter.
