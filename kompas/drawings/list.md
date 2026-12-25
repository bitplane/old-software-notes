# Drawings from KOMPAS-3D LT V8 Plus

The main set, 73 files with a list and pictures, is oldcad's test data: `tests/data/kompas`. Here is the rest. They were made to compare two files, or came out differently than meant. All were made by `tools/js.d/*.js`, except `marks-base`.

Millimetres. "Plate" means the outline 0,0, 60,0, 60,20, 20,40, 0,40, 10 high.

| File | What is in it | Compare with |
|---|---|---|
| `line2` | a line from 0,0 to 30,20 | `line` (to 30,10) |
| `line3` | lines from 0,0 to 30,10 and from 5,20 to 25,40 | `line` |
| `line-s2` | a line from 0,0 to 30,10, thin | `line` |
| `point` | a point at 12,7 | |
| `empty` | nothing | |
| `dim-one`, `dim-one-b` | the level size between 0,0 and 40,15, and between 0,0 and 42,15 | each other |
| `sheet-a4` | A4 upright with the standard frame, empty | `sheet-line` |
| `marks-base` | the same contents as `sheet-marks`, saved before one more step | `sheet-local` |
| `solid-empty` | a part with nothing in it | |
| `solid-sketch` | one sketch, a rectangle of 30 x 20 at 0,0, and no solid | |
| `solid-box-15` | from 5,0,0 to 35,20,15 | `solid-box` (12 high) |
| `solid-cylinder` | radius 8 round 10,5, 25 high | |
| `solid-middle` | 30 x 20 on plane ZX, 6 to each side of it | |
| `solid-plane` | 30 x 20 x 12 on a plane 15 above XY | `solid-box` |
| `solid-clip` | a foot of 60 x 40 x 8 round 0,0 with two uprights of 10 x 30, 14 high, and a hole of radius 6 in the middle. The second upright is a mirrored copy | |
| `solid-turned-part` | a section 30 long and 8 thick, 10 from the X axis, turned by 120 degrees | |
| `solid-pattern-round` | a disc of radius 30, 8 high, one hole of radius 4 at 20,0. **Six holes were meant** | |
| `solid-mirror` | the plate with a block of 10 x 8 x 6 on it. **A mirrored block was meant, and it isn't there** | |
