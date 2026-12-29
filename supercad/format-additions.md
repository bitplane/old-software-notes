# SuperCAD files: additions to notes/format.md

From a second set of drawings in `../testdata`, made in the same copy (SuperCAD from `p_2015.zip`, EmuTOS 1.3, Hatari 2.6.1, mono). Byte offsets are from the start of the file unless it says "layer +n". **[checked]** means a pair of files, or numbers drawn that came back.

## Layer +28 is the sheet format, not "always 3" [checked]

The 16-bit word at layer +28 (in a `.ZNG` with one layer at byte 80: offset 108, 0x6c):

| Value | Sheet | Drawable area seen, units | Files |
|---|---|---|---|
| 1 | DIN A3, upright | 3616 x 5120 | `ECKEA3` |
| 2 | DIN A4, sideways | 3616 x 2560 | `ECKEQ` |
| 3 | DIN A4, upright (the start setting) | 2560 x 3624 | `ECKEA4`, everything else |

It's the format that was chosen **when the layer was first worked on**. Choosing another one afterwards doesn't change it (`BLATT2`, `BLATT3`). That is why the old test (`PLINIE`, `PQUER`, `PADREI`: format changed after drawing) gave identical bytes, and why "the sheet isn't in the file" was wrong. `BLATT1`, `2`, `3` are byte for byte the same (A4 upright; saved again after choosing A3, then A4 sideways, the tick in the menu looked at). **Opening a drawing chooses its format again**: `ECKEA3`, opened after a restart with nothing chosen, showed the A3 sheet and its line ending in the corner.

The areas are the far corner of the white sheet on the screen, clicked and read back from the `ECKE*` files, to one screen dot (4 units).

**Points can lie outside the sheet.** `RAND` has a line from x 1400 to 3400 on a sheet 2560 wide. Nothing is clipped or refused.

## Header of a `.ZNG`: symbol slots 2 and 3 [checked]

A drawing with one symbol file in slot 2 or 3 is saved like that: the offset is at byte 36 or 40, the length at byte 72 or 76, and byte 4 (the count) is 1. `SLOT2`: offset 40 words at byte 36, length 60 at byte 72. `SLOT3`: offset 40 at byte 40, length 109 at byte 76. So the slot is the position in the header, and the file number in a placed record (word 1) is that slot: 2 and 3. Don't treat the count as "slot 1 is used". The name in the layer is in the matching slot too (layer +12 or +20).

A `.BID` can use all three at once: `DREI.BID` has names `WINKEL`, `RING`, `WINKEL` at layer +4, +12, +20 and counts 1, 1, 2 at +30, +32, +34.

## The order of records is not only the order of drawing [checked]

- **Marking moves a record to the end**, even if nothing else is done with it: `BASIS` is line, rectangle, circle; `MARKIERT` (the line marked, then unmarked) is rectangle, circle, line. Filled shapes hide what's before them, so the order is what is seen.
- Deleting takes the record out, nothing is left (`WEG` from `BASIS`; the file is 16 bytes shorter, one rectangle record).
- Copy puts the copy at the end, moved by +30, +30 units in the normal view (`KOPIE`), so coordinates needn't be multiples of 4.
- Moving rewrites the coordinates (`VERSETZT` from `KOPIE`).
- Turn, mirror and size work only on placed symbols. On plain shapes the buttons are grey. The four arrow buttons scroll the sheet and change nothing.

## Shapes come out normalised [checked]

- A rectangle drawn from lower right to upper left is stored as x1 < x2, y1 < y2: `RECHTAB` and `RECHTAUF` are byte for byte the same.
- Radii are positive whichever side the second point is on: `ELLIAB` = `ELLIAUF`; `KREISLI` has r 160.
- Arcs always run counterclockwise from a1 to a2. An arc swept clockwise from 90 by 60 degrees is stored as 300 to 900 (`BOGENNEG`).
- **a2 can be smaller than a1**: the arc goes through 0. `BOGEN300` has 3000, 400; so do `EBOG300` (ellipse) and `SEKT300` (filled slice).

## Placed symbols

- Both mirrors together are stored as mirror 3, turn 0 (`SPIEG3`), and turning 180 as turn 1800, mirror 0 (`DREH180`). The lines come out the same, but the word doesn't: letters are turned with the turn and never mirrored. A reader mustn't turn 3 into 180.
- Scale (word 9) goes from 3 to 40, where the buttons stop (`KLEINST`, `GROESST`). Width and height in the record are those before scaling: 240 by 240 in both.
- **A symbol file never holds a placed symbol in what we tried.** A symbol made from a placed `RING` and a line has `RING`'s circle and rectangle as its own records (`NEST.SMD`).
- A symbol can hold a flood fill (kind 5), measured from the symbol's middle like the rest (`ARTEN.SMD`). The program runs it in every placed copy, turned or mirrored (`ARTEN.ZNG`), so a reader has to move the seed with the shape and fill after drawing what's before it.
- `ARTEN.ZNG` also shows a filled slice and an elliptic arc mirrored left to right (2), upside down (1) and turned 90, for checking a reader's angle rules against the pictures.

## Symbol words

- Word 11 is 10 for a symbol of 2080 by 1200 units and for one of 16 by 16 (`GRKL.SMD`), so it isn't a scale that depends on the size of the small picture. Still unexplained.
- A page number (word 1) of 1: `KLEIN` in `GRKL.SMD`, put on the second page. A cell is at least 104 dots wide, for the name.

## Text: the Atari's character set [checked for those listed]

| Byte | Letter |
|---|---|
| 0x81 | ü |
| 0x84 | ä |
| 0x8E | Ä |
| 0x94 | ö |
| 0x99 | Ö |
| 0x9A | Ü |
| 0xDD | § |

`UMLAUT` (typed with EmuTOS set to German). **The reader `tools/supercad.py` decodes text as cp437**, which gets the umlauts right but shows § as a block. It would also get ß wrong: the Atari has it at 0x9E (cp437 has another sign there; not typed by us). `cstr` should use the Atari table.

## How the reader did

`notes/tools/supercad.py -v` reads all the new files to the last word. The only complaints are `?? layer header` on `ECKEA3` and `ECKEQ`, which is the sheet format above: its check `w[0]!=3` should allow 1, 2 and 3.
