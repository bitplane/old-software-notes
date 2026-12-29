# Richpeace V8 files: what is known (from our test files; little is decoded)

Reader: `tools/dgsread.py FILE` (magic, strings, float values).

## .dgs (pattern file)
- Magic `45 47 50 52 70` ("EGPRp"), little-endian, binary. No names, paths or dates of ours found in the test files.
- Strings are a length byte then the text, in GBK. Size names are stored this way: `01 "M"`, or `04 bb f9 c2 eb` (基码, "base size",
  the default name; this is why the English UI shows `»ùÂë`). Font name `SimSun` is stored in every file.
- `a5 5a 58 a8` follows the font name; a u32 after it varies with content (3 for one line, 8 for a piece).
- **Coordinates are int32, little-endian, in units of 0.001 cm (0.01 mm), x to the right, y downward.** Found with the pair
  17/18 (one line end moved 1 cm: a u32 at 0x97 goes 36600 -> 37600, nothing else changes). The default view puts x=0,y=0 at the
  canvas's top left corner (10 px = 1 cm). Checked: 01-rect corners 16.6/36.6 x 6.7/36.7 (20 x 30 cm), 16-point (21.6, 21.7),
  09-curve ends (16.6 and 36.6, 26.7), middle y 19.7 (7 cm above). The "floats" reported earlier were these ints read 2 bytes early.
- A point record is x, y, 8 zero bytes, int32 1 to 3 (2 on a line's second end), then more (outline records of a piece are 28 bytes apart; the sixth int is
  0xffffff on the last one). A rectangle of lines stores each corner once per point; a piece outline stores each side's two ends.
- The first run of int pairs near the start of larger files (small steps, e.g. 09-curve from 0x60) is not in cm: probably the
  Open dialog's preview polyline (not checked).
- One 20 cm line: 463 bytes. Line colour blue (08 vs 12): single bytes go 00 -> ff at 0x75, 0x91, 0xad.
  Line type dashed (08 vs 11): bytes at 0xb7 (00 -> 02) and 0xc8 (00 -> 01).
- 10-line-red is 3 bytes longer than 08-line only because its size name is 基码, not M.
- Saving over a file or re-saving an opened one leaves NAME.bak beside it.

## .mkr (marker file)
- Magic "RPMF", then an "EGPRp" block. It holds the pattern file's full path, file name, "Load Time", "Modified Time",
  "File Length" and "FileID" as readable text, so a marker carries the folder the pattern was loaded from.

## ASTM export: .dxf + .rul
- ASCII DXF (HEADER, BLOCKS with one block per piece, e.g. PANEL_M1), ASTM/D13Proposal 1 Version D 6673-04.
- Text: Piece Name (written as `Piece1`, not the name typed), Sample Size, Creation Date/Time, "Author: RICHPEACE TECHNOLOGY", Units: METRIC.
- Coordinates are millimetres. The .rul holds "PRODUCT: DESGIN" (sic), VERSION: V8.0, SIZE LIST, SAMPLE SIZE, and per-point
  "RULE: DELTA n" triples (S, M, L), e.g. `-10.00, 0.00  0.00, 0.00  10.00, 0.00` for a 1 cm grade.
