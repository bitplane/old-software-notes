# Review notes for guide.md (29 Dec 2026)

## Followed in a freshly booted program, as written
Disk preparation step 1 (`ERA`, six `PIP`s, from clean copies of CP/M Plus side 1 and DR Draw side 1) and step 2 (`PIP B:=A:`; we booted with side 2 already in B instead of swapping and pressing Control+C). `|CPM`, `B:`, `A:DRAW`.
The first drawing, items 1-8, then reopening with `Rec`: all as written (`testdata/first.pix`, `first-reopened.png`). The reload was after leaving and restarting DR Draw, not the emulator.

## Tried (exploring)
Cre, Rec, Save, Exit, Edit (after Save: `No active picture file`), Dir, Outp Pntr; Add: Text, Poly, Circ Open, Line, Mrkr, Bar; Sel, Move, Del, Undl, Copy; Chng: Styl (strips seen for filled shape, line, text; applied: empty, vertical, long dash), View (Z In started, ZFul), Colr 2, Grid Sz*2.
Arc with `Open` and with `Fill`, saved and decoded. Simplex text and `Scal` on it (two sizes). Reopened after an emulator restart: test1, p4, p4-hollow, p4-vertical-red, and in a later session first, p3, both lines, p4-copy, both arcs, both Simplex files.
Open: a reload picture that shows the letters of `simp-large.pix` (only the selection box appeared, both after `Scal` and on reload) and a complete one of `p4-copy.pix`.
Put to Back (on a hatched bar over a line) and `Rdrw` were then run once by script: both ran without a message, and the picture looked the same afterwards, so it does not show what Back does. `Lout`, `ZOut`, `Z In`, `Pan` and `Scal Non` were not run. `simp-large` shows only its selection box on screen, probably because it goes past the top of the page.

## Only from the program's files or texts
Put to Back (80-column name of `Back`), ZOut, Pan, Scal Non, Lout, Rdrw, Grid on/off, Sz/2, snap off, Pltr, Scr1, Scr2, `Abandon` answer Y, 80-column words and ASSIGN2.CPC, KEYS.DRW, most error messages, Circ Fill, `SAMPLE1` loading.

## Not tried
Shift+cursor fine steps (from the earlier notes, not checked again), joystick, F1 disk saving in stock Caprice32 (we used a patched build), real hardware.

## Seen once, retry first
`PUT PRINTER FILE` leaving an empty file while the screen showed `LPT not ready`; the copy showing as a white outline until redrawn (the file has the same style and colour).

## Corrected against the earlier guide and notes
`Back` is Put to Back, not "previous view"; a polygon is always created solid (no Open/Fill question); `Save` removes the picture from memory; printing to a file with `PUT` did not work. `testdata/test1` elements are as listed; a file we briefly called arc held only a line and is not published.
