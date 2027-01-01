# GFA-DRAFT plus 1.5E files

Reader: `tools/read_gfa15.py FILE...` (JSON). The 3.13 layout (programs/gfa-draft/new/format.md) is close but differs. Based on testdata/ and testdata/fine/ (1 January 2027).

## Level files (`.000` to `.009`)

Big-endian 16-bit words in 6-byte records (three words), padded with leftover bytes to a multiple of 512.

| Offset | Meaning |
| --- | --- |
| 0 | `0040` (3.13: `0060`) |
| 2 | number of records, header included. Only these count |
| 4 | usually the same number; higher in JOIN.000 (3, 5), LENGTH.000 (3, 5), ROUND.000 (36, 38), which lost or rebuilt records: looks like a high-water mark |
| 6 + 6(i-1) | record i: word, X, Y |

Coordinates: `mm = (value - 0x8440) / 48`, millimetres on paper. At input scale 1:10 the typed `0.2` (metres) is stored as 20 mm, so the scale lives only in `.INF`. In inch mode the typed `10` (tenths of an inch) is stored and plotted as 20 mm. Values wrap at 16 bits: end point (1000, 700) is stored as `3fc0 07..` which reads back as (-365.33, -665.33), though the program's plot after reopening still runs toward (1000, 700).

## Point records (first word odd, bits 8-11 zero)

| Bits | Meaning |
| --- | --- |
| 0 | always 1 |
| 1 | 0 move, 1 draw |
| 2-3 | line style: 0 solid, 1 short dashes, 2 long dashes, 3 dash-dot |
| 4-7 | width in 0.3 mm steps: 1 = 0.3, 3 = 0.9, f = 4.5. 0 = construction line (also dimension lines) |
| 12-14 | Linecode 1-8, stored as 0-7 |
| 15 | guide line |

So a plain line is `0011` move, `0013` draw. The width of a move record doesn't matter: Lengthen and Join write `0001` there.

Guide lines are an `8001` / `8003` pair. One end is a normal coordinate; the other is `7bc0` (= 0x10000 - 0x8440), which is not offset by the zero point (reads as -45.33 mm). Guide line x at height 59: `8001 8440 8f50`, `8003 7bc0 8f50`. Guide line y at x = 101: `8001 9730 8440`, `8003 9730 7bc0`.

## Text records (first word even)

| Bits | Meaning |
| --- | --- |
| 0-8 | 2 x character code (bit 0 is 0). Codes 224-237 are what Ctrl-A to Ctrl-N type |
| 9-11 | character set and rotation together: 0 set 1 upright, 1 set 2, 2 set 3 **or** turned 270, 4 turned 180, 6 turned 90 |
| 12 | reflected |
| 13-15 | size index: 1.25, 1.75, 2.5, 3.5, 5, 7, 10, 14 mm |

X, Y is each character's own position, so direction comes from the positions. Set 3 (the loadable set) and a 270 turn give the same first word. A `CP` text ends with a record of code 20 (low byte `28`, same size and flags) at the next position. Text typed in EDIT mode has no end record, no record for a space, and Return there is just character 236 (Ctrl-M).

## Groups

`0004` + 4 bytes opens, `0000` + 4 bytes closes. Groups nest (NEST.sym, SYMNEST.000).

| First payload byte | Group | Payload |
| --- | --- | --- |
| `02` | circle | second byte = number of sides (`24` = 36, `06`, `03`); close `2020 2020`. Inside: centre mark (code 28, word `0038`), move, one draw per side |
| `04` | dimension figure | open `04 'len'`, close `'gth '`; text records. The dimension line and arrows are ordinary records before it |
| `05` | entry (Options > Entries) | open `05 20 20 20`; glyphs with an end record per line |
| letter | symbol | the 4 + 4 bytes are the file name, e.g. `FLAG` `.SYM` |

Arcs, ellipses, segments, rounded corners, hatching and tangents are only chords or lines, with no parameters. Hatch lines have width 0.

## Editing

- Window > Delete contents, Rotate, Reflect, Zoom, Stretch, Skew and Move drop the old records and append new ones, but the drawing's first move record stays (WDEL.000 is header + one move; the others start with a stray `0011`).
- Rotated or rewritten shapes come back as separate move/draw pairs rather than one polyline.
- Break splits a line into two draws; Trim shortens.
- Join on two collinear pieces wrote one pair with nonsense coordinates (`0001 3a20 5f5f`, `0013 5f5f 5f5f`), so both vanish from the screen.

## Symbol files (`.sym`)

No header: starts with the `0004` group record, ends at the matching `0000`. Points are `value / 48` mm from the corner of the stored window (no `0x8440`). Junk follows. Loaded into a drawing it becomes the same named group, with the stored corner at the pointer.

## Other files

`.INF`: CRLF text, selector paths then numeric presets. `.BAK`: previous version of a level. `GFADRAFT.$$$`: work file. `.plt`: HP-GL, 40 units per mm, with `ESC .` device commands.
