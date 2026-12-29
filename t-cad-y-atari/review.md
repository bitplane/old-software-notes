# T-CAD-Y: for the reviewer

## Tried (Hatari, colour ST medium res, EmuTOS 1.4, 29 Dec 2026)
See explored.md (screenshots in notes/screens/ and testdata/reopened/). Checked again against the finished guide: the one-line repair
(Python and shell forms give the same file, 4 bytes differ, SHA-256 of the original matches); start from the desktop; the whole
first-drawing walkthrough, save, END, restart, load; CLEA then UNDO; UNDO removes only what came after the last menu selection, and
is lost after SAVE; TEXT type 4 is slanted; save over a file asks nothing; no extension added; END left click returns; DISC FRE;
SHAPES.TEX reloads; 91.0*65.0 shows the `display *1..*4` panel.

## Only from the manual or the program's own texts (marked so in the guide)
MAT bricks, blocks, timber and plastic sheet, plastic lengths, T&G, ROOF, `ser`; CLR MAT's effect; PEN width and horizontal thick line;
POLY 127 and steps 45 limits; erasing in the magnifier; HAR1/har2 (questions are program strings); screen blanking; ANIM sample use;
messages DISC FULL, not enough memory, file incorect, !NOT CONNECTED.

## Inferred, not confirmed
- Text style numbers other than 4 (1 bold, 2 light, 8 underline, 16 outline are the usual GEM effects).
- Metric grid scales other than 13.9*9.80 (taken as matching the inch grids in order).
- "Loading a missing file ends the program" for every loading command: seen only with poly L.
- "a right click away from the sheet" avoids F/shape's size-0 dot.

## Not tried
HAR2; HAR1 gave no prompt and printed nothing (screen redrew repeatedly); loading the disk's sample pictures; poly L of a sample.

## Seen only once, worth retrying
Missing-file crash; COP/MOV doing nothing when both corners were clicked without moving; overlay, ANIM, clrS; magnifier drawing;
in one run a line did not get drawn after UNDO (a clean retry was fine).

## Limits of the work
The tool-call limit of 95 was passed by a few calls (about 100). No check of every guide claim beyond those above; FILL, S line and
S FILL claims rest on the first session's work.
