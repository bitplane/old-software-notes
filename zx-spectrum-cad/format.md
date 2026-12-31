# Saved drawing

`SAVE name CODE 32976,w` to tape or to Microdrive (`SAVE *"m";1;name CODE 32976,w`): the same bytes either way. Reader: `tools/spectrum_cad.py` (.tzx, .tap, .mdr). All numbers low byte first.

| Offset | Size | Content |
|---|---|---|
| 0 | 16 | eight addresses (of sections 0-6 in memory, and the end); offset in file = address - 32976 |
| 16 | 2 | 0 |
| 18 | 2 | number of points, P |
| 20 | 2 | number of lines, L |
| 22 | 2 | 0 |
| 24 | 1 | section 0 |
| 25 | 4×L+1 | section 1: lines, two point numbers each (from 1), lower one first; then one spare byte |
| 26+4L | 3×P+1 | section 2: points, right, up, deep, one byte each; then one spare byte |
| 27+4L+3P | 4 | sections 3-6, one byte each |

So the file is 31+4L+3P bytes (empty: 31; 100 points, 180 lines: 1051).

## The one-byte sections are leftovers

Shift+0 (clear) points the eight sections at one byte each from 0x80E8 and zeroes the counts, but writes nothing into those bytes (code at 0xC585). Adding points and lines then moves them along. So the spare bytes and sections 0 and 3-6 hold whatever lay at 0x80E8-0x80EF at the last clear: usually the start of the old line list. Proof: `fine/line-reversed` and `fine/line-after-dots` were cleared over different drawings; after the second, section 3 is 1 instead of 2. A reader should ignore them.

## Other rules seen
- A new line goes at the end of the list; its ends are stored in low-high order whichever was placed first (`fine/line-to-earlier`, `pick-join`).
- Erasing a line closes the gap (`fine/sq-erased-first`); its points stay.
- `p` on an existing place reuses the point. No two equal lines: placing one again asks to erase it.
- A line may be from a point to itself (testdata `dot`, `fine/mixed`).
- Coordinates are mod 256. `z` adds 90 - floor((min+max)/2) to each axis (`fine/odd-centred`).
- The view, view point, angle and cursor are not saved (`fine/axes-view-changed` = `fine/axes`).
- The working section addresses are at 0xC52B in memory and are copied to 0x80D0 before saving (from the code).

## Microdrive cartridge (.mdr)
254 sectors of 543 bytes and a write-protect byte. In a sector: header 15 bytes, then record flag, record number, length (2), name (10), checksum, 512 data bytes, checksum. The file's data starts with 9 bytes: type 3 (CODE), length, start, two more words.
