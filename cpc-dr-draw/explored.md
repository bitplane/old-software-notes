# DR Draw: what was explored

## For the writer
The guide is written (`../guide.md`); what is tried, what is only from the program's texts and what is open is in `review.md`. Traps: DONE must end Select; yes/no prompts need RETURN; Save closes the picture; arrow keys pressed at a text prompt type stray characters; redraws take up to a minute on a busy machine, and keys sent too early are lost. Format: `format.md`.

## Main menu
- [x] Cre: "Picture filename?", grid, edit menu
- [x] Rec: same prompt; "Abandon active picture file? (Y/N)" seen when a picture was active
- [x] Edit  - [x] Save: "test1? (or type new name)"; RETURN saves; old file becomes .BAK
- [x] Dir: `On which drive?`, `b` RETURN: names in four columns, `DIRECTORY complete, press DONE`
- [x] Outp Pntr: `LPT not ready - Retry, Ignore or Cancel?` without a printer (PUT PRINTER FILE left PLOT.PRN empty); with `-O system.printer=1` it prints to printer.dat. [ ] Pltr Scr1 Scr2
- [x] Exit: back to the B> prompt at once (picture already saved)

## Edit menu
- [x] Add: Text, Line, Circ (then Open/Fill; Open tried), Arc, Mrkr, Bar. [x] Poly: points, DONE: closed and solid, no question
- [x] Sel by rectangle  - [x] Move  - [x] Del (no question)  - [x] Undl ("No deleted element, press DONE" when empty)
- [x] Copy: `PICK reference point`, `PICK location(s), press DONE to finish`; copy shows white outline until redrawn, same style and colour in the file
- Chng: [x] Styl (filled: 14 patterns, empty/vertical applied; line: 5 types, long dash applied; text: Mach Simp Comp Ital)  [x] View: `Z In ZFul ZOut Pan Back`; Z In asks two corners then DONE; [ ] ZOut Pan Back
  - [x] Colr: strip 0-7 (1 white, 2 red, 3-7 green in mode 1), 2 applied  - [x] Grid: `Grid Sz*2 Sz/2 S Of`, Sz*2 applied  [ ] Lout  [ ] Rdrw
  - [x] Scal on Simplex text: no `Uni Non` question; `PICK corner of new extent`, `PICK opposite corner of new extent`; text grew, proportions kept. [ ] `Uni`/`Non` on other objects (menu seen)
  - [x] Arc: after the end pick the program asks `Open` / `Fill`; one of each saved (`testdata/arc-*.pix`); Fill = solid pie slice
Menu and prompt wording also in DRMSG40.TXT / DRMSG80.TXT on side 2.
