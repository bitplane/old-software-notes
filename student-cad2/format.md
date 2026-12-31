# STudent-CAD2 .ZEI: additions

The notes themselves are `programs/student-cad2/format.md` (110-byte records, offsets, kinds). This file only adds to them. Drawings and exact differences: `../testdata/README.md`. Program 3.5d, Hatari 2.6.1, EmuTOS 1.3, mono.

## What had no drawing before this round

Open questions of format.md: filling 4 (own picture) only in the maker's samples; filling 1; colour other than 1; t_satz, t_wide; macro's file name; kinds 9, 10, 16, 17; type 0; files older than 3.0.
Kinds: rounded rectangle, ellipse and elliptic slice with a filling.
Settings and things: line type and width on a circle; which end of an arc an arrow goes to; outline off as a pair; macro as a pair (loose, named, hidden, saved as macro file); marked as a pair; 11-letter name; text pairs, added styles, umlauts, length limit; large numbers; PI3, DOO, NEO beside a known drawing.

## Settled

| What | Where | Shown by |
|---|---|---|
| **Positions are signed 16-bit and wrap without a warning.** Scaling 24000 by 1.5 stores 8CA0; the program loads and draws it as -29536 | 0, 2, 60, 62 | BIGX02 and its `_page` picture |
| **Status can be 1: hidden and marked.** A macro hidden while marked keeps bit 0; its objects get 0. So test bit 1 for visibility, not `status != 0` | 20 | MACRHD |
| On arcs, word 48 ("Anfang") puts the arrow at the start angle (word 62), word 46 ("Ende") at the end angle (word 60) | 46, 48 | ARCBEG, ARCEND |
| On lines, "Ende" is the second point (60), where the button was let go. No reordering of points | 0, 60 | LINE01, LINE02 |
| Line type and width mean the same on circles as on lines | 42, 44 | CIRC01, 03, 05 |
| Kinds 1, 3, 5 take pattern and filling like the others | 52, 56 | RNDF, ELLF, EPIF |
| Outline off changes only this word | 50 | BOXF01, 02 |
| Filling 4 with pattern 39 is the program's own picture | 52, 56 | BOXF04 |
| Styles add up: all six 63, bold and slanted 5 | 102 | TEXT03, 05 |
| **Letters are the Atari ST's set, not code page 437:** ä 84, ö 94, ü 81, Ä 8E, Ö 99, Ü 9A, **ß 9E, § DD** | 60 | UMLAUT |
| A text holds 35 letters. Typing on past that overwrites the 35th | 60 | TEXT40 |
| Macro names of 11 letters are kept whole | 22 | MACR11 |
| An object drawn after a macro was made is in the same next/prev chain as the macro's objects | 12, 16 | MACR03 |
| A Macro > Sichern file of a whole drawing has the same records as Datei > Sichern, objects first and macro last | order | MACR01, MACF01 |
| "in Ablage" writes no file (nothing new on drive C:) | | |
| Ids came out the same in separate starts of the program on the same setup, so pairs compare byte for byte | 4 | all pairs |

## Found while writing files

- **Records are drawn in order, and fillings and texts cover what's behind them.** A white text is a white block. Where the macro records are in the file makes no difference to the order.
- Zoom factors go from 0.2 to 3.0, and the page view has 40 units to a dot.
- The program opens files with other addresses in `next` and `prev`. When it saves, it writes new ones and puts the macro records first.
- An empty drawing is saved as a file of 0 bytes.
- A drawing of 9000 lines opens.

## Reader

`tools/student-cad2.py` here is the laptop reader with one fix: it decoded names and texts as cp437, which showed ß as ₧ and § as ▌. It now has the Atari table, and reads E1 as ß too (the samples use it). Signed positions and status 1 were already handled. It reads all 35 new drawings without a `??`, and the numbers listed match what was drawn.

## Still open

- Colour other than 1: no setting for it. In medium resolution (colour monitor) the menu bar is garbled and no window appears, so nothing can be drawn there (tried once).
- t_satz (104), t_wide (108): neither the text settings box nor the text editor has anything for them.
- Kinds 9, 10, 16, 17, type 0, filling 1, the macro's file name: no way found in the program.
- Files from before 3.0: we have no older program or file.
- Seen once: in the text box, typing `_` and then `§` left both out of the text (an underscore is the box's fill sign).
