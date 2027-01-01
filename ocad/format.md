# OCAD 6 maps: what the one-thing-each maps add

This continues the older notes on the format, which follow the maker's description
(`format8.txt` on the maker's old site). Seen in the 59 maps of `testdata/fine/`, OCAD 6.10 under Wine.
`notes/ocd.py` lists a map, and `notes/check.py` compares the set with the numbers that were drawn.
All offsets are from the start of the file unless said otherwise. Numbers are little-endian.

## Head

| Offset | Type | Meaning |
|---|---|---|
| 8 | i32 | first symbol block. **0 in a map without symbols** |
| 12 | i32 | first object index block. **0 in a map without objects**, also after Optimize/repair removed the last one |
| 16, 20 | i32 | place and size of the settings (19272, 1080 here) |
| 24, 28 | i32 | place and size of the File Information text: 256 bytes set aside, CR LF between lines, ends with 0. Both 0 without a text |

- `empty.ocd` (OCAD's "Empty Symbol Set"): 20352 bytes, one colour "Black", no symbol block, no index block.
- Index blocks hold 256 entries and are chained: `many-300.ocd` has two.

## Index entries that are left behind

An entry with symbol 0 is a deleted object, and its bytes stay in the file. We got them from Delete, Cut hole,
Merge (two of them) and from typing a long text (`text-long.ocd`: the object outgrew its first place).
Extras > Optimize/repair removes them.

## Objects

- **The symbol number of an object is not updated when the symbol gets a new number.** `sym-renumbered.ocd` has a
  line with symbol 201.0 and only a symbol 999.1. OCAD shows the line thin and grey. A reader must cope with a
  number that no symbol has.
- Offsets 10 and 14 of an object (i16 each) are **not data**. They were 10 and 200 in most maps of the older set,
  12 and 60 in others of it, and 185 and 185 in all of these. Bytes 12-13 go with them. Left over from memory.
- The Rectangular tool writes the same five points as a closed run of the Straight tool (the first again at the end).
- An empty text is kept as an object: five points with no width (`text-empty.ocd`).
- "Fill or make border" gives a line the same points as the area. It isn't closed unless the area's last point is its first.
- Merge of two lines that meet gives one line with the shared point once (`lines-merged.ocd`).

## Symbols

| Where | Meaning |
|---|---|
| symbol offset 11 | 0 normal, 1 protected (`sym-protected`), 2 hidden (`sym-hidden`) |
| rectangle symbol, offset 354 | grid flags: 0 grid off (`rect-grid-off`), 3 on, 7 on and numbered from the bottom. The number of cells without a number doesn't change them |
| line symbol, 348, 350, 352 | colour, width in 0.01 mm, ends (1 round) |
| line symbol, 358, 362 | main length and main gap in 0.01 mm. 360 is the end length |
| text symbol | every "Arial" line of the font list that we tried (1, 2, 5, 7, 8) wrote character set 0 |

## Still open

GPS points, the CRT table, "minimal number" of line symbols, and versions 7 and 8.
