# Review notes (writer stage)

## Checked by following the guide
First-drawing walkthrough complete (NEW, RECTANGLE, CIRCLE, LINE with end snaps, TRIM, DIMHOR, TEXT, ZOOMFIT, SAVE, Alt+F4, restart, OPEN, drawing intact).
Also: @dx,dy, @d<a, `from`, CIRCLE 2P and D, OFFSET D, 'ZOOMOUT inside LINE, typed TEXT insertion point, right button = Enter and repeat, U, REDO, UNDO input error, ZOOMWIN, PRINT alert, RTEXT first prompt, XPLODE dialog, ABOUT.
Corrected: in NEW, typing does not replace the proposed name (we got FIRSTNONAME_0.FLX, in Wine); CIRCLE D asks the diameter before the centre.

## Tried
See explored.md (both explore agents' list plus the writer-stage list at its top).

## Only from the manual or the program's texts
Marked "(manual)" or "(menu text)" in the guide. Chiefly: PCONTOUR, SKETCH, PASTE/COPYSELECT, PROPLAYER, TABLES, TABSERVICE, VTXEDIT Insert/Delete/Width, PCURVE D, TEXTEDIT, TCORRECT, FONT, HPEDIT, DIMSAVE/DIMREST, MERGE, PARTEXP, GROUP, XLINK, most view commands, FHIDE, RENDER, lights, raster, layout printing, palettes, tablet.

## Not tried
Printing (no printer in the setup), RENDER/FHIDE/ARENDER, send/mail, Help window and tutorial, CONFIG, Resource Manager items, raster, tablet, clipboard, Window commands, FCOMPILE, ATTDEDIT, template drawings. Nothing tried on real Windows, so the greyed menus may be Wine only.

## Seen only once
DIMCON/BAS/SER (one point each, result not inspected closely), DIMORD/A3P/A4P/TNEW/TMOVE/TROT/THOME/OBL/UPD, HIDE (result judged from the screen, its file not examined), ATT* editing, ATTEXP, library insert, UCS.

## A reviewer should retry
VTXEDIT Insert/Delete/Width; PCONTOUR; COPYSELECT/PASTE; HIDE output; dimension chains; whether the guide's DIMTYPE values are defaults or this drawing's (they were read from a new drawing).

## Reader check
`notes/tools/read_flx.py` over 37 testdata FLX files: 36 run; `all-flx21.flx` is refused ("not an FLX 3.0 drawing"), as expected since it only reads 3.0. It stops early on record types it does not decode (polyline, type 13), as format.md says.
