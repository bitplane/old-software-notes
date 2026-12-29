# Rad CAD: what had no drawing yet (written before drawing, from testdata/README.md against features.md and format.md)

Open questions of the format
1. Sample with one object more than its head counts. Guess to test: saving over a longer file.
2. Change number 5 (never seen).
3. Turn about Y (and Z) of something that already has z.
4. What Scale, Move and Copy do to a 3D shape, its z and its axis fields.
5. Coordinates outside the screen: what do the u16 box fields hold?
6. Which bytes differ between two identical drawings (junk).
7. Order of objects after Erase + Unerase; Copy of an object that has two states; Undo twice.
8. An EGA or CGA drawing opened on VGA and saved; Merge of one.

Kinds of object: all four (points, line, outline, 3D shape) have drawings.
Settings: no colour, layer, line type or units in the program. Num Points (turns an object cyan) not compared.
