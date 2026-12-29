# GFA Draft 2.0: what the guide rests on

## Tried in the program
- Start selector, Cancel to desktop (first session), new drawing, save, reopen after restart, leaving with "sans sauvegarde".
- Lines, line types, width, show width, fit ends, preferred direction, cut (deletes), trim (two clean cases).
- Circle, ellipse, rectangle, both segments, 3-point arc, corner rounding, hatching, dimension, dimension helper (Ligne de cote), text, text turned 90 with size 2.
- All Fenetre items; symbol save and load, one library symbol placed.
- A second layer named; plotter boxes (sheet size, rotation tick, start, interface, next sheet); printing to the printer port.

## Only from the program's texts, menu names or READ.ME
- Meaning of the Definitions items; Sélectionner ligne choices; Repères X/Y; Perpendiculaire and Angle/droites (what they are for is read from their names).
- Etat items; Image > Move, Scale whole, Rotate 90, Grid, Scale, Invert, inches; Offset XY, Densité, print Zoom ranges; error messages except "Polygone incréable", "File not found", "Le fichier n'existe pas".
- Supprimer / Renommer fichier, Effacer / Renommer symbole, function keys, Control keys, XON/XOFF, EXEMPLE files.
- Symbol folder contents: from the file names (translations are mine).

## Seen only once (retry these)
- Montrer plans with an unsaved layer: "File not found".
- Plot through Centronics with HP_7475 selected sent ESC A / ESC K dot graphics (7006 bytes), not HP-GL; RS 232 gave an empty file. No HP-GL file obtained. The guide does not claim either.
- CONFIG's missing TABLETR folder; going to PLOTTER in the selector was not tried.
- CONVERT on TRISYM.SYM: "File not found".
- Trimming lines that do not quite meet gave an odd result (guide says: use on crossing lines).
- Character rotation + size stored as high byte 0xAC (format.md).

## Not tried
Perpendiculaire / Angle gesture; choosing a Zoom extrait factor; the open list at the top of explored.md. Colour monitor and real TOS not tried (the guide claims neither).

## Worked example
Followed as written in a fresh start. The circle step failed with a sideways drag and was corrected (right and down); reopened after restart with frame, label and circle. The circle's size depends on the drag, so the guide gives no radius.
- The scroll arrows at the edges of the view were not tried (the guide says they scroll the sheet).
