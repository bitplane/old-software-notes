# ST CAD 1.2 `.CAD`: additions to `notes/format.md`

From 44 more drawings in `new/testdata/`, saved by the program. Its README says what is in each.
The reader `notes/tools/st_cad_kidron.py` reads all of them, and its list matches what was drawn,
with one fault (characters, below).

A record is six CR LF lines, so there are no fixed offsets. Below, "line n" is the line within a
record, and record r (from 0) starts at line 6r+1 of the file. In the shortest records the lines
are at these bytes: `line1.cad` has its record 0 at 0 (`L` 0, x1 3, y1 8, text 13, x2 15, y2 20),
and its last record at 25.

## `K`: lines 5 and 6 are the start, and it need not be anything in the file

The start is a remembered point: the end of the last line drawn, or loaded.

| Before the `KLINE` | Start stored | File |
|---|---|---|
| nothing | 0,0 | `kfirst` |
| `L`, or `L` and `K` | its end | `kchain` |
| `L`, then `F` | the `L`'s end | `kframe` |
| `L`, `L`, `UNDO` | end of the **taken-back** line | `kundo` |
| `L`, `RESET` | end of the line that's gone | `kreset` |
| `LOAD` of a file with one `L` | its end | `kload` |

**A reader must take the start from the record itself, never from the record before.**

## Lines 5 and 6 of the other kinds

- `P`, `X`: the same remembered point; 0,0 if there's none (`point0`/`pointl`, `text0`/`textl`).
- `C`: line 6 is the y of the second click. `circ40` and `circy` differ only there, and look
  the same both when drawn and when loaded.
- Radius 0 can be saved (`circ0`, `zero`). Loading takes |x2 - x1| = x1 as the radius: `circ0`
  opens with radius 100. In `zero` the circle at x 300 runs off the screen and the program ends
  with "Value out of range, Error in *unknown*" (seen once).

## The last record

- A file can be **one record that isn't part of the drawing**, with no empty record at all
  (`undo1`, `undo2`, `reset1`, all the same bytes). That's an empty drawing.
- It can come from **another drawing**: `LOAD` sets the number of records, and what was in memory
  beyond them stays. `loadover` ends with a line of the drawing that was thrown away.
- Empty records in the middle are written by the program itself: load a file, draw, save
  (`midempty`). Load and save gives two at the end (`again`).

So leaving out the last record is right in every case we made.

## Text

- Line 4 can be empty in an `X` record (`textnone`).
- Typing more than 10 characters is refused: "Text exceeded 10 chars. Try again." (What follows
  OK wasn't seen.) Cutting to 10 happens on `LOAD` of a hand-made file.
- The characters are the Atari ST's: `84 94 81 8E 99 9A DD` = ä ö ü Ä Ö Ü § (`textum`).
  **The reader decodes cp437, which gets `DD` wrong** (shows `▌`, should be §). oldcad needs an
  Atari ST table.

## Screens

Low resolution (320x200) **works**: the box at the start offers High or Medium, either goes on.
The program draws and saves as usual. High, medium and low give the same bytes for the same dots
(`scrhi`, `scrmed`, `scrlo`), so the file says nothing of the screen. This settles the first
entry of "Guessed or open".

## Still open

Other versions; how Atari's TOS draws past the screen's edge; drawings by other people.

## How these were made

Scripts in `new/notes/tools/`, run in the box in a copy made by `tools/setup`, beside its
`tools/h.py` and `tools/st.py` (their folder and display changed to the copy's and :201):
`all.py make` and `all.py open`, with the drawings listed in `draw.py`. Two traps: in medium and
low resolution Hatari halves the mouse's steps and clicks landed a dot short (`pre.py` corrects
it); umlauts need `etos512de.img`, as Alt and the number pad entered nothing.
