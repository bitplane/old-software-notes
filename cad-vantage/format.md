# CAD Vantage 1.00 drawing: additions

Adds to `format.md`, from the 39 drawings in `new/testdata/`. Reader: `tools/cadvread.py`. `tools/check_new.py ../testdata` compares the new files with what was typed: 39 checked, 0 wrong. The reader also reads all of the older `testdata/` and the program's `SAMPLE.DWG`.

## What had no drawing before this round
- Open questions: the 32 header bytes; the int after the element type; white lines; vector fonts and orientation; element types 3 and 9 to 12.
- Kinds of object: Symbol and Wingdings text, vector-font text. No element type was missing.
- Settings and operations: single-change pairs for colour, line type, width, plot scale and text properties; scaling a wide line; a font entry without text; paste between drawings.

All have drawings now, except types 3 and 9 to 12, which no command makes.

## Correction: a text record is 54 + length bytes, not 56 + length
From the start of the record: +0 int type 8, +2 int 0, +4 long colour, +8 double x, +16 double y, +24 int font, +26 double height, +34 double angle, +42 double orientation, +50 int justification, +52 int length, +54 text with its zero. `sel0`: text at 0x127, length 4, next section at 0x161 = 0x127 + 58. The other sizes (line 50, arc 58, circle 42, point 34, font 54) are right.

## Settled
- **Header +70, 32 bytes:** still zero after changing every setting listed for `opt1`. Settings aren't saved there. `opt1` differs from `opt0` only by the font entry.
- **Element +2:** zero in every file, also when saved with elements selected (`sel0` = `sel1`, byte for byte). It isn't a selection mark.
- **White:** 0xFFFFFF (`lcwhite`, element +4).
- **Plot scale** (header +30) changes nothing else in the file (`lcblack`, `scale10`).
- **Scale** (Edit) multiplies positions about the reference point, radius, point size and text height. **It leaves line widths alone** (`xf0`, `xfscl2`, `xfsclh`). A factor of -1 was accepted by the box but changed nothing, for any element.
- **Rotate** is anticlockwise and adds to arc start and end and to the text angle (`xfrot90`). A zero can come out as 2.4e-15 (`XY`'s y).
- **Nothing of length or radius 0:** the program refuses ("Invalid Line - end points must be different!", "Invalid Circle - radius cannot be 0!", "Invalid Arc - radius cannot be 0!").
- **Open then Save** gave the same bytes (checked on `xf0`; the copy isn't kept).

## Font table
- Choosing a font makes an entry at once, used or not (`opt1`), and deleting its text leaves it (`fnt0`). So don't expect every entry to be used.
- Underline, strikeout, weight and italic are part of the entry (+15, +16, +12, +14). A new face or style gets the next index; another size reuses the entry (`fnt4`).
- After Open, no font is chosen, so new text gets -1 (`fnt2`).
- Paste brings the source drawing's whole table, unused entries too (`pst1`).
- Character set (+17): 0 for Arial, 2 for Symbol and Wingdings, 255 for Roman, Script and Modern.
- Pitch and family (+21): Arial 0x31, Symbol 0x12, Wingdings 0x02, Roman 0x12, Script 0x42, Modern 0x32.
- The vector fonts from Windows 3.1 have output precision 3, clip precision 2, quality 1 (+18 to +20); the fonts chosen under Wine have 0, 0, 0. TrueType fonts under real Windows weren't tried.
- After the name's zero: zeros in the files from this round's Wine run, leftover memory under Windows 3.1. Ignore it.

## Orientation (Windows 3.1, vector fonts)
Text +34 is the baseline angle and +42 the orientation, stored as typed, in radians.
- Angle 0, orientation 30: the same pixels as orientation 0. No effect.
- Angle 30, orientation 0: the letters turn with the line.
- Angle 30, orientation 30: the line at 30, the letters at about 60.

So on screen the letters seem turned by angle + orientation, unless the angle is 0. That rests on the one pair with both set; other values and plotting weren't tried.

## Still not known
Types 3 and 9 to 12; whether the `l` after `MAIN` and `FONT` means anything; what a registered copy writes.

## Running it in real Windows 3.1
DOSBox-X with a Windows 3.1 folder, the program's files in `c:\cadv`, `win cadv.exe` from there. No Wine workarounds are needed for what was done here, and the keyboard is enough. **F2 opens the coordinate box** there (sent by keycode 68), and its X field starts selected; `notes/how-to.md` says F2 did nothing under Wine. Options > "True Type Fonts Only" is ticked at the start, and Text Orientation is grey until it's unticked.
