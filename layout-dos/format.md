# LayOut plan files (.LY4 and .LY3)

Little-endian, fixed size: 128-byte header + 2448 bytes per sheet. Text is DOS (cp437), space padded; NUL also occurs. 3.0 and 4.0 use the same layout; 4.0 "converts" .LY3 by renaming it. Reader: `tools/ly4.py`.

## Header
| Offset | Size | Contents |
|---|---|---|
| 0 | 30 | plan title |
| 30 | u16 | number of sheets |
| 32 | 66 | the six column titles, each as wide as its column |
| 98 | 6 x 2 | per column: width (u8), type `C` or `N` |
| 110 | u8 | printer: 0 never set, 1 dot matrix, 2 laser |
| 111 | u8 | video: 0 never set (640x200), 1 640x200, 2 640x480 |
| 112 | 16 | zero |

0 for "never set" is read from new files; 1/2 from the menu codes against files after setting.

## Sheet record
| Offset | Size | Contents |
|---|---|---|
| 0 | 20 | sheet name |
| 20 | 8 | units word |
| 28 | i16 | length (horizontal) |
| 30 | i16 | width (vertical) |
| 32 | u8 | index interval |
| 33 | u8 | index: 0 default (ticks), 2 grid, 3 none; 1 = ticks chosen from the menu (inferred) |
| 34 | u8 | ratio: 0 full, 2 quad, 3 half; 1 double, 4 quarter (from the menu codes) |
| 35 | u8 | border: 0 walls, 2 edges, 3 none |
| 36 | 6 x 8 | doors |
| 84 | 6 x 8 | windows |
| 132 | 26 x 8 | blocks A-Z |
| 340 | 26 x 15 | 14-character name + rotation byte: 0 or 0x20 = 0 deg, 1 = 30, 2 = 45, 3 = 60 (3 from the menu) |
| 730 | 26 x 66 | inventory, one line per block, cut at the column widths; numbers right-aligned as text |
| 2446 | 2 | CR LF |

Doors, windows and blocks are all rectangles `i16 w, h, x, y`; empty is `0,0,0,-256` (bytes `00 .. 00 ff`). Doors and windows are 2 units thick and lie just outside or on the wall: top y = -2, bottom y = width, left x = -2, right x = length. So the wall is implied by the rectangle. A label is a block with w = h = 0 and a position. A position is the top left corner before rotation; rotation is about it.

## Differences seen
- A block never touched has 0x20 in its rotation byte; one cleared with C has 0.
- One .LY3 made in 3.0 had a NUL as the first byte of the sheet name after a scripted rename; done again it was normal. Treat NUL as space.
- File names are made from the time: e.g. EL292105 = begun 29 December 21:05.

## .CSV
Line 1 `"title"," - Content Inventory as of MM/DD/YY"`, line 2 column titles, then per sheet a `"Sheet  n/N   name"` line, a line per block (`"            1A. name"`, six items; character quoted and padded, numeric bare or all spaces), and a blank line. CR LF. Blocks with no size or a `*` name are left out.
