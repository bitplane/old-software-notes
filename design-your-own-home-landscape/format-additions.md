# Landscape drawing, ProDOS $C5 / aux $C006 (little-endian). Reader: tools/land.py
Same layout as Architecture's $C000 (see its notes/format.md): 16-colour palette of $0RGB words at $1E, page height and
width at $4A (378, 320 here), a QuickDraw II picture marked `11 82 01 00 0A 00` at $156 (Architecture: frame at $D2),
then object records.
## Differs from the sister program, or new
- Aux type $C006; finished drawings have the same type as plans.
- The first word is not the fixed 00 00 00 00 of Architecture: A9 E5 03 00 (plans of rectangular houses),
  4E 00 29 00 (CUSTOM1), E6 FE 02 00 (finishing). It looks like a memory pointer.
- **Short lines ($22, $23) store dv before dh** (checked against the polygon points they close); Architecture's note
  says dh,dv, which is worth checking there.
- Plants are a painted and a framed polygon ($71, $70) in an 8x8 4-bit pattern, then short lines; the house is $20/$23/$21.
- **Item fields**: after `80 03 40 xx` and 13 zero bytes: word object number, word 0, word **age**. Number = 2 x the place in LANDSCAPE.OBJS palette order (all 53 confirmed by testdata/fine/ALL.*) (Window 0, Apple 14, American Holly 30, Pin Oak 38); in FIN1 (a front view) the same plants also appear with number+1 (15, 31, 39): the side-view shape (inferred). Ages match the printed plant list.


- Ageing changes the age words, the bounds and the polygon points; moving changes points and bounds only.
- LANDSCAPE.OBJS ($C5/$C001): before each Pascal name three words: mature height ft, spread ft, years to maturity
  (0,0,0 for house items). Each name is stored several times.
## Object records (tools/land.py; checked on testdata/fine, 101 drawings, 31 Dec 2026)
Records stand front-most first. In a saved side view or finished view the records of that view are followed by others
(the walls appear twice). Offsets from the start of a record:
| at | what |
|---|---|
| +0, +4 | next and previous pointers (memory addresses, differ between sessions) |
| +8 | type word: 1 line (and house wall), 2 double line, 3 rectangle, 4 rounded rectangle, 5 oval (also small shrubs), 6 arc, 7 polygon (plants), 11 text |
| +10 | data handle ($E0xxxx) |
| +18 | v1, h1, v2, h2 (signed words, sheet pixels) |
| +26 | 32-byte fill pattern (walls: FF) |
| +58 | 32-byte pen (frame) pattern; 00 = black |
| +94, +96 | pen width, height (1..5) |
| +98 | group word: 0 none; same value = one object. Grouped shapes 2 or 3; a predrawn item has its number + 1 |
| +102, +104 | arc: start angle, sweep (QuickDraw degrees; -90 = the other way). Junk in other types |
| +106 | byte, 1 = fill painted (Trn makes it 0; also 1 on double line, arc, text) |
| +108 | byte, 1 = locked |
| +116 | 80 03 40 at 1/16", 80 04 40 at 1/32" (as the word at $12) |
| +133, +137 | predrawn items: number, age. Junk in drawn shapes |
| +141 | text: font family word ($FFFE Shaston, $14 Times, $15 Helvetica), style byte (1 bold, 2 italic, 4 underline, 8 outline, 16 shadow), size byte |
| +145 | text: Pascal string. Long text is split at the sheet's edge into several text records |
Unused bytes hold left-over memory (pieces of alert messages).
## Header fields
| at | what |
|---|---|
| $08 | word: 1 = scale 1/16" = 1', 0 = 1/32" |
| $12, $1C | $4003/$4000 at 1/16", $4004/$4001 at 1/32" |
| $A8 | view saved in: 0 plan, 1 back, 2 front, 3 right end, 4 left end, 5 finishing tools on the plan |
| $AA | house height in inches |
| $13C, $13E | slope in degrees; 1 = right side high |

House width and depth are not stored as numbers: they are the wall records' coordinates (about 2.45 pixels a foot
across, 1.93 down at 1/16"). A custom house is just more or fewer wall records.
## Open
The pointer chain is not followed (land.py finds records by their shape). Hide Sky & Ground, rulers and the side-view
slope's effect on objects are not located. $C002 (custom objects) and $C005 (patterns) files are not read.
