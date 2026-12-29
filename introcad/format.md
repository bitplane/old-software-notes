# IntroCAD 2.0 `.cad` / `.prt`: additions

The layout itself was already worked out in `programs/introcad/format.md` (the scripts'
folder, not `notes/`). Here it is again in short, then what the small drawings in
`new/testdata/` settle. Reader: `new/notes/tools/cad.py` (the same as `notes/tools/cad.py`).

## Layout

| Offset | Contents |
|---|---|
| 0 | `00 12 D6 44` (the number 1234500) |
| 4 | records to the end of the file; no count, no end mark |

Record: 6 bytes, then the points.

| Byte | Contents | First record, file offset |
|---|---|---|
| 0 | number of points, n | 4 |
| 1 | colour, 0 to 15 | 5 |
| 2 | line type, 0 to 6 | 6 |
| 3 | 1 = joined (grouped) with the next record | 7 |
| 4 | 1 = thick | 8 |
| 5 | 0 | 9 |
| 6 | n times x, y: Motorola fast floating point, 4 bytes each, inches, y up | 10 |

The next record starts 6 + 8n bytes after the start of this one.

## Settled by the new pairs

Each of these pairs differs in exactly one byte (checked with `cmp`):

| Pair | Offset | Bytes | Meaning |
|---|---|---|---|
| `line` / `linecol` | 5 | 04 / 06 | colour |
| `line` / `linedash` | 6 | 00 / 02 | line type |
| `two0` / `two1` | 7 | 00 / 01 | grouped with the next |
| `line` / `linethk` | 8 | 00 / 01 | thick |

- **A line has at most 253 points** (Line tool). `long.cad`: 262 clicks in one line. The first
  record (offset 4) has n = 253. The 254th click only ended the line and is in no record. The
  255th started a new line: a second record (offset 2034) with n = 8, not joined (byte 3 = 0).
- **A converter can write 255.** `txt_2_icad`, given one object of 300 points (`t300.in`), wrote
  n = 255 at offset 4 with byte 3 = 1, then n = 45 at offset 2050. So it splits a long object into
  records **joined as a group**. **The point at the split is not repeated**: the second record
  starts with the 256th point, so the segment from point 255 to 256 is in neither. A reader should
  not join the two records.
- **A record can have one point** (n = 1): a double click in one place with the Line tool
  (`dot.cad`).
- **A drawing that holds only that one point crashes IntroCAD 2.0 on Open** ("Software Failure ...
  Program failed (error #80000005)"), both times that it was tried. The same point with a line beside
  it (`dot2.cad`) opens. Likely the fit to a drawing of no size, but that is a guess. A reader should
  accept it.
- **Edit > Point on the first corner of a box** moves only the first of the five points. The fifth
  stays, so the box opens (`box1` / `boxpt`; offsets 10 to 17 differ).
- **Direction is kept**: a line clicked from 3,2 to 1,1 is stored in that order (`linerev`).
- **Arcs** repeat the end point when the angle is a multiple of 10 degrees: 90 degrees is 11 points
  (`arc90`). A full turn, ending on the start, is 38 points: the first equals the last, which is
  there twice (`arcfull`). A circle is 37.
- **Text:** `=` `;` `:` `!` `?` `"` are each two records joined (byte 3 = 1, then 0), 12 records for
  the six (`punct`). Lower-case letters and digits are one record each (`lower`). Backspace takes
  nothing away: typing A, B, Backspace, C gives three records, C lying over B (`bksp`).
- **Project > Save** writes the same layout over the named file (`saveas` / `saved`: `saved` has one
  record more).
- **Opening and saving again changes no byte** (see `testdata/README.md` for which were checked).
  This holds for `long.cad` and the
  255-point record of `t300.cad` too.

## The converter's text format (`txt_2_icad`, `icad_2_txt`)

Flags follow an object's points: `*L n` line type, `*C n` colour, `*>` joined to the next. A blank
line ends the object. `*D n` sets the colour for objects which follow, says `translate.doc`, but
**a `*D` on the first line did not reach the first object**. `tmarks.in` begins `*D 6`; its four
lines came out in colour 4 (no `*C`: the `*D` was lost), 2 (it has `*C 2`), 6 and 6 (no `*C`).

`icad_2_txt` wrote every point of every drawing here as the reader reads it, to 0.00002.

## The palette, `IntroCAD.rgb`

Not part of a drawing. Colors > Save Colors writes 57 bytes of text to the program's disk: 16
hexadecimal words, one per colour, one digit each for red, green and blue, leading zeros left out,
each followed by a space, then a line end. `palette0.rgb` is saved unchanged. `palette1.rgb` has
the red slider of colour 6 moved down one step: `f00` became `e00`.

## Open

- Byte 4 and 5 in other versions (1.9, 2.3.6, Plus) cannot be tried with this disk.
- The limit for FreeHand was seen as 253 in the earlier work; the other tools make short records.
- What IntroCAD does with a file whose record claims more than 255 points can't arise: n is one byte.
