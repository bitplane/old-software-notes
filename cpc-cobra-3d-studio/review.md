# Review
## Proof stage, 29 Dec (guide followed in a fresh program, fresh copy of the original disk)
- First drawing: every step worked as written (face alone makes the four edges: confirmed). Added: reload, quitting.
- Verified in files with the reader: centrée rewrites coordinates (.BAK keeps the old); fixe does not (AF/FX save); translation, rotation 90° Oz, affinity Oy x2.
- Verified: COPY prints to printer.dat (decoded, shows the square); Autre objet; ESC on first menu.
- CORRECTED (29 Dec, later run): Démonstration (ENTER leaves it), playing the in-memory "3D" animation and loading+playing NAVETTE.ANI all work on a fresh copy of the original (shots3/ in the work folder). The "P4 . not found" runs used working copies (prog.dsk, prog-explore.dsk) that had lost P2-P5.BIN and held 0/1/2.BIN (screen dumps showing "Un instant..."). The preserved image is intact; no cure script needed. User areas are not the cause: P6.$$$ is the program's scratch file and |USER is only switched around the catalogue.
- Later run, 29 Dec: fresh original + our CUBE.OBJ added to the free space, loaded, projection, Animation (Ox, 360°, 6 pictures). During the calculation the disk already had 0/1/2.BIN and no P2-P5 (27K free before; no COPY, no reset). So Animation itself does it, not printing, a full disk or a reset. The routine and reason are unknown (no ERA in the BASIC). Not checked: "Calculs pour une animation" from the first menu; write-protected disk; swapping before the calculation.
- CUBE.ANI saved to an empty data disk by swapping at the file box. Guide's axis step was wrong (↑↓ sets +/−/nothing per axis; Oz starts at +): corrected.
- Three views: layout in the guide is from line 806 of P2 (au, gu, gv) and the lower-left labels, not told apart on screen (the cube is symmetric). Retry with MAISON.
- Not tried: point images by homothétie/rotation/affinité, midpoint completed, paramètres, Catalogue Disquette, Impression des données, joystick, error messages except "impossible". Guide marks program-text facts.
- Seen once: .BAK, Dim's save-then-reload. Year 1987 is from info.json.
