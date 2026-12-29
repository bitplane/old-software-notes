# Review notes for guide.md (writer stage, 29 December)

## Followed in the running program (DOSBox-X, the job's install)
- The first-drawing walkthrough: rectangle, circle, dimension, text, save, EXIT, restart, NEW DRAWING, GET DRAWING. All came back.
- SAVE DRAWING with NUMBER empty: nothing written (second time it was seen); with only NUMBER filled it wrote. The earlier note of a save with empty fields was probably with fields already filled from the loaded drawing.
- Overwrite: warning, second press, FIRST.BAK kept.
- FILTER: after saving or loading FIRST.DWG the list showed only that file; after NEW DRAWING it showed `*.*`.
- Menu words must be clicked on the word (x about 540-548); x=558 misses TEXT and LINE.
- Function keys: only F7 SECTION, F8 DELETE, F9 DWG SET UP, F10 exit (also Alt+F7, Shift+F7 for SECTION). F1-F6, F11, F12, Shift+F1/F2/F3/F5, Ctrl+F4-F6, Alt+F3/F4 did nothing. Cause unknown; only tried with synthetic X key events. **A person at a real keyboard should retry this.**
- Three-point arc with level ends: nothing drawn (seen again).
- Hatch at 45 degrees on the same 4 x 2 rectangle filled completely; the earlier INVALID BOUNDARY did not repeat.
- Panning by clicking in WINDOW; `1'x0y`; `procad first.dwg`; `procad dwgini`; STATUS.
- `corrupted entity file - reinitialized` appeared at the first start, after an earlier session had cut the program off.
- MOVE TEXT from the text's corner, drag and click-click: still fails.
- The reader in notes/tools read all 33 .DWG, .PRT and .SYM files in testdata (one file per run).

## Only from the manual, release notes or help
Everything marked so in the guide: most of PARAMS, plotter driver lines, keyboard letters for facilities, documented function keys, ELLIPSE other than CTR/PT, SPLINE point editing, FIND, file lengths, DOS switches other than the two above.

## Not tried
The `[ ]` lines in explored.md, apart from panning.

## Seen once, worth a retry
INVALID BOUNDARY on hatching; port snap choice with two ports; FILL toggling a picked boundary off; NEW CENTER and BEG.ANG. on ROTATE; which end EXTEND LINES moves; the outer-side result of TANGENT/TANGENT (two trials).
