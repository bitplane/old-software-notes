# ST CAD 1.2 by Yaron Kidron (Atari ST): what its files hold

Name in our repos: `st-cad-kidron`. Not related to ST-CAD 1.63 (German, Atari ST too, `.dvg`).

Worked out from our own drawings, saved by the program, and from hand-made files that it loaded. "Checked" names the files. The program was not taken apart.

- Program: `st_cad.prg`, 32423 bytes, sha256 `390aa1b7342e5f2a7bbfe08bad45520e95223a6fc20ba68988d77290ec143434`. Manual: `st_cad.doc`, 7019 bytes, sha256 `9753ade5832709bbc8e9cca94a073223b951e5e383b99615344de56556cf2e9c`. Both from `Atari Forever 1.iso`, folder `serie_xe/xe_157`: https://discmaster.textfiles.com/browse/10760/Atari%20Forever%201/Atari%20Forever%201.iso/serie_xe/xe_157 . We looked for no other version.
- Written in Personal Pascal, says the program. The numbers and strings behave like that language's text files.

## Recognising it (checked on all files)

Ending `.CAD`, as many other programs have. No header, no version, no unit, no size. Plain text with CR LF at the end of every line. The number of lines is a multiple of 6. Line 1 of each six is a single character out of `L K F C O A P X` or a zero byte, line 4 is up to 10 characters, the other four are whole numbers. A file has at least one record, so 17 bytes at least.

## A record: six lines (checked: `kinds`)

| Line | Content |
|---|---|
| 1 | kind, one character |
| 2 | x1 |
| 3 | y1 |
| 4 | text, empty for all kinds but `X` |
| 5 | x2 |
| 6 | y2 |

| Kind | Command | x1, y1 | x2, y2 |
|---|---|---|---|
| `L` | LINE | first point | second point |
| `K` | KLINE | the new point, where the line **ends** | the point it starts from: the end of the last `L` or `K`, or 0,0 |
| `F` | FRAME | first corner | opposite corner. Any order (`leftward`) |
| `C` | CIRCLE | middle | x2 is the radius. y2 is the y of the second click, and means nothing |
| `O` | OVAL | middle | radius across, radius up |
| `A` | ARC | middle | radius across, radius up. The angles aren't in the file |
| `P` | POINT | the point | left over: end of the last `L` or `K` |
| `X` | TEXT | left end of the line that the letters stand on | left over, the same |
| zero byte | none, an empty record | 0, 0 | 0, 0 |

- Radii are never negative: clicks to the left and above give the same (`leftward`).
- Order in the file is order of drawing.
- **Units:** dots of the screen, 0,0 at the top left, y down. Whole numbers without spaces or a plus sign. Nothing is rounded, as the mouse gives whole dots.
- **Screen:** 640x400 or 640x200, and the file doesn't say which. On the medium screen a dot is about twice as high as wide. A circle's radius is in dots across (`medium`). A y above 199 can only come from the high screen.
- **Text:** in the Atari's own character set (`84 94 81 F8` showed as ä ö ü °, in a hand-made file). Spaces are kept, also two in a row. Letters are 8 wide, 16 high on the high screen.
- **Not in the file:** line style, paint, paint style, text style, mode, grid, freehand lines, angles, "layers". `plain` and `styled` were drawn with every one of these settings different where there is one, and are the same byte for byte.

## The last record (checked: `before`, `undone`, `empty`)

The program always writes one record more than there are objects. It's the next free place in its memory.

- Normally it's an empty record. That's no end mark: empty records in the middle are skipped (hand-made file).
- After UNDO it's the object that was taken back (`undone`). After RESET and one new line, it was the second object of the old drawing.
- Load counts every record as an object. So a file that is loaded and saved again grows by one empty record (17 bytes) each time, and a taken-back object becomes a real one.

A reader should leave out the last record, or show it marked. The program itself shows it. We think leaving it out is right, since the user took it back.

## The radius: file and program don't agree (checked: `kinds`, `leftward`, and a hand-made file)

While drawing, a circle has the radius that was clicked, and the file holds that radius. But REDRAW, UNDO and LOAD take x2, y2 as the second **point**: radius = |x2 - x1|, for ovals and arcs also |y2 - y1|. A circle at 400 with radius 30 comes back with 370. A hand-made file with `C 100 100 150` was shown with radius 50.

- So every round shape that the program saves is shown wrong by the program itself. It's plain arithmetic, so it isn't the emulator.
- **For a reader:** take x2, y2 as the radii. That's what was drawn. The other reading could be offered as "as the program shows it".
- The two can't be told apart from the file. A file written by hand to look right in the program would need the other reading.
- Large radii are drawn past the screen's edge, into memory. That crashed the program (bus error), with 1 MB and with 4 MB.
- `P` records are loaded and saved again, but REDRAW and LOAD don't show them (799 points in one file, nothing on the screen).
- For all arcs REDRAW uses the angles that are set at that moment. A new start has 0 to 1800: the upper half. Angles are tenths of a degree, 0 to the right, anticlockwise.

## What LOAD takes (hand-made files, each in a fresh start)

| In the file | Result |
|---|---|
| any other printable character as kind, small letters, a space | loaded, not shown, saved again |
| a whole word as kind, `LINE`, `FRAME` | the first letter counts, the rest is dropped |
| no empty record at the end | fine |
| Ctrl-Z after the end | fine |
| LF only | error, "Attempt to read past end-of-file" |
| file cut off, or 0 bytes | the same error |
| spaces before or after a number | fine |
| `50.7` | 50, the rest is dropped |
| minus sign, numbers past the screen | fine. Lines come back in at the other edge of the screen |
| 32767 | loaded, but drawn in the wrong place |
| `+50`, or no number | error, "Bad digit in number encountered" |
| 40000 | error, "Overflow during READ of number" |
| text of 20 characters | cut to 10 |
| text in a line record | kept, not shown |
| 800 records | fine |
| 801 records | error, "Value out of range". The message names the procedure, `LOAD_IT` |

Every error ends the program. SAVE has the same limit of 800 and leaves a file that is cut off in the middle of a record, so such files may exist. A reader should take the whole records and warn.

## Checks

- `tools/st_cad_kidron.py` in the notes repo reads all of our files to the last byte.
- `tools/compare.py` compares our picture with the program's screen: six drawings as they were drawn, and eight after loading, with the radii read as the program does. Every dot fits within one dot (two on the medium screen, which was taken at double height). Left out: the texts, and one gap that the mouse pointer left in a circle.
- All nine drawings were loaded after a restart and saved again. Each came back the same, plus the one empty record.
- The program has no export and no print, so there's nothing else to check against.

## Guessed or open

- Low resolution (320x200) wasn't tried. The box at the start doesn't offer it.
- Whether other versions write the same. We only have 1.2.
- How Atari's own TOS draws past the edge of the screen. We only had EmuTOS.
- The folder on the disc has no drawings with the program, so we have seen none by other people.

## The numbered points of the survey

- 3 (unit): unknown, dots of the screen. The size of the screen is unknown too.
- 5 (colour): there is none at all.
- 30 (keep what isn't understood): the last record.
- Nothing in it fits none of the points. Two small things may be worth a line there: **an object that was taken back can still be in the file**, and **the file and the program that wrote it can disagree** about a value. An arc whose angles are missing is new as well: the model needs a default (0 to 180) and a warning.
