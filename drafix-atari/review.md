# Review notes for guide.md (Drafix 1.00, Atari ST)

Per-command status with screenshots is in [explored.md](explored.md) and round3-a.md / round3-b.md. No manual and no on-screen help were found. Sources other than running the program: prompt and menu strings in `dfx.prg` (marked *(program)* in the guide) and Ian Chadwick's review in ST-Log issue 30, April 1989 (marked *(review)*; https://www.atarimagazines.com/st-log/issue30/80_1_REVIEW_DRAFIX_1.0.php, read as a fetched summary, so check wording there). Year 1988 is from `info.json`.

## Checked again while writing

Walkthrough start to finish (box, circle, lines with Move, note, horizontal dimension, save, End, restart, load); button panel columns (middle = right button); typed values without pressing Set; Just Centered; Font list; Fast / Detailed font after reload (new: corrects the earlier "Greek shows as Block"); diameter, Rotate, Contin (Chain), Ordin (x); VALVE.SYM loaded from disk and inserted; Modify Pen and Lintyp by clicking the list; Erase All question; Plot Setup menus.

## Only from the program's texts or menus (not completed)

Ptmark Align (preview only); OnItem point mode; unit and sum syntax in typed values; fraction precision list; Symbol SelLib; Contin Baseline; Ordin y value; Cenlin Align; the "first extension line" question; Hatch Angle and Space effect; Limit choices; Modify Symbol Undo and Replace; Shape Smooth and Edges; Group Save SelLib and Indraw (to the end); Check Area result, Symbol; Txtang Aligned sub-settings; Merge result; Drawing SelLib; File Symbol Delete, Dir, SelLib; Slide Delete, SelLib; Library Close and Delete; Plot Setup values, Fit, Scale.

## Tried in part, or without result here

- Hatch Angle / Space: typed value never showed (twice each).
- Smooth, Edges: no visible or saved change. Check Area: always `No area found`. Merge: nothing appeared (twice; not redrawn or saved to check).
- Special size: list marked, outline unchanged.
- Plot Start: no bytes on the emulated serial port. Print Setup: nothing appeared (once). Print Screen: no printer output seen.
- Symlist: only the empty message.
- Dimens Centyp effect and Ptmark Angle effect not seen.

## Seen only once

Extent overrun crash happened twice (not repeated while writing, as asked). Contin crash (once, and with clicks made during a text prompt, so the cause may be the clicks). Round/Bevel side behaviour; Polar and Rel entry; Library Create; DFXSETUP menus; DFXPORT import; Special size.

## A reviewer should retry

Contin with no earlier linear dimension (type at the text prompt, don't click) to settle the crash; Merge followed by Redraw; Shape > Undo and Fill on a fresh shape; a y ordinate; whether Fast font really uses the current font for all notes with three fonts and Block selected.

## Format and reader

`read_drafix.py` read all 19 DWG and 2 SYM files in testdata without error. The layout is documented in the reader and in round3-a.md (symbols); there is no separate format note.
