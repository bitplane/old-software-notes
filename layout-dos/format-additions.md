# LayOut plan files (.LY4 and .LY3)

Little-endian, fixed size: 128-byte header + 2448 bytes per sheet. Text is DOS (cp437), space padded; NUL also occurs. 3.0 and 4.0 use the same layout; 4.0 "converts" .LY3 by renaming it. Reader: `tools/ly4.py`.

## Header
| Offset | Size | Contents |
|---|---|---|
| 0 | 30 | plan title |
| 30 | u16 | number of sheets |
| 32 | 66 | the six column titles, each as wide as its column |
| 98 | 6 x 2 | per column: width (u8), type `C` or `N`; the type byte is 0 in a new plan that has not been opened a second time (shown as Char) |
| 110 | u8 | printer: 0 never set, 1 dot matrix, 2 laser |
| 111 | u8 | video: 0 never set (640x200), 1 640x200, 2 640x480 |
| 112 | 16 | zero |

0 means "never set" (the program shows Dot Matrix, 640x200); 1 and 2 seen after choosing each from the menu.

## Sheet record
| Offset | Size | Contents |
|---|---|---|
| 0 | 20 | sheet name |
| 20 | 8 | units word |
| 28 | i16 | length (horizontal) |
| 30 | i16 | width (vertical) |
| 32 | u8 | index interval |
| 33 | u8 | index: 0 default (ticks), 2 grid, 3 none; 1 = tick marks chosen from the menu (seen) |
| 34 | u8 | ratio: 0 full, 2 quad, 3 half; 1 double, 4 quarter (all seen in files) |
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

## Seen in the fine test set (testdata/fine, 1 January 2027)
- A 4.0 and a 3.0 plan that have only just been created are byte for byte the same.
- An untouched block has rotation byte 0x20; once N, S or P has been used it is 0, the same as a typed 0 degrees.
- A cleared block is `00 00 00 00 00 00 00 ff` again with a blank name, rotation 0. Nothing of the old block is kept.
- Sheet name, first byte at offset 0 of the sheet record: 4.0 writes 0 there when a door or window is cleared; 3.0 writes 0 there when a door or window is added. The screen and drawing then show the name without its first letter. Typing the name again repairs it.
- Negative numbers: minus signs typed for a position or size are dropped. A door may run past the corner (position 180, size 60 on a 200 wall is stored as typed). The ratio is not checked against the sizes (200 x 150 at Double is stored).
- [N] items are the characters typed, right-aligned in the column: `125` stays `125`, `-42.5`, `0.001`, `1234567.89`. Accents are cp437 bytes (82 81 a4 87 8e).
- Clearing a block, door or window does not mark the plan as changed: if nothing else is changed, the file on disk keeps the deleted thing.
- A block given a size but no position is `w, h, 0, -256`: y = -256 alone means "not placed". It is left out of the .CSV, like a block with no size.
