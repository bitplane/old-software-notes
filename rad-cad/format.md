# Rad CAD 1.01 drawing (`.CAD`): layout and additions

Reader: `tools/radcad.py FILE... [-p]`. Check of our drawings against what was typed: `tools/check.py FOLDER`.
The layout below was worked out before (`../../format.md`, from the drawings in `../../testdata`); it is set down here again so that these notes stand alone. "Additions" is new, from the pairs in `../testdata`.
All numbers little-endian. Offsets in an object are from its first byte.

## Layout

File head, 6 bytes: u16 screen width - 1 (639), u16 screen height - 1 (479 VGA, 349 EGA, 199 CGA), u16 number of objects.
Then the objects. An object is 74 bytes and then 16 bytes a point. An object whose u16 at offset 72 is 1 is followed by its other state, a whole object, which isn't counted in the head.

| Offset | Type | Meaning |
|---|---|---|
| 0 | u16 | kind: 0 points, 1 line, 2 outline, 3 3D shape |
| 2 | u16 | last change: 0 none, 1 move, 2 turn about X, 3 about Y, 4 about Z, 6 scale, 7 spin. See additions 6 |
| 4 | u16 | number of points |
| 6 | u16 | 3D shape: points in one copy of the outline (copies = number / this) |
| 8 | 4 x i16 | box: left, top, right, bottom |
| 16 | 4 x f32 | x, y, z of the middle of the box, and w (junk) |
| 32 | 4 x i16 | 3D shape: the axis on the screen |
| 40 | 8 x f32 | 3D shape: the axis' two ends, x, y, z, 0 and x, y, z, 1 |
| 72 | u16 | 1: the other state follows |
| 74 | n x 4 f32 | points: x, y, z, w |

x goes right and y down from the top left of the screen, in screen dots. A closed outline repeats its first point. The first of a pair is what is on the screen; the other is what Undo and Animate bring back. A circle of n sides has n + 1 points at c + r(cos ks, sin ks), k = 1..n, then k = 1 again. A spun shape is the outline copied every s degrees round the axis (s: 10, 18, 20, 24, 30, 36, 72, 90; not written), the first copy being the outline as drawn. The next copies go the other way round from Rotate about Y with a positive angle: with an upright axis, a point dx right of it goes to z = -dx sin s.

## Additions

Each names the files that show it.

1. **The box is signed.** Left of or above the screen it is negative: SCD top -20, OFF left -60, SPSCA left -29. A reader that takes u16 gets 65516 for -20.
2. **The box is cut toward zero**, not rounded or rounded down: SPSCA has a point at x -29.503 and left -29. Float error shows: RZ90 has a corner at x 90 and left 89, RZ360 (turned a full circle) box 99,99 for 100,100. Don't check boxes to the last dot.
3. **Turning something that already has z.** With (dx, dy) from the centre of turning, which lies at z 0 (not at the object's own middle depth):
   - about X: y = cy + dy cos a + z sin a, z' = z cos a - dy sin a (SPRX30)
   - about Y: x = cx + dx cos a - z sin a, z' = z cos a + dx sin a (SPRY30 to SPRXY)
   - about Z: x = cx + dx cos a + dy sin a, y = cy - dx sin a + dy cos a, z unchanged (SPRXZ)
4. **Scale changes x and y only**; z stays (SPSCA against SPCLEAN). It is about the middle of the box. The factor comes from the box and the pointer and needn't be round: SPSCA is 1.9945 wide, 2 high. Uniform and Differential both write change 6 (SCU, SCD).
5. **The axis fields** (offsets 32 and 40) after a change. Move: the second end follows, the first stays (SPMOV). Scale: the second end follows, the first is scaled about the screen's corner 0,0 (SPSCA: 150,80 becomes 299.17,160). Turn: the first turns about 0,0 by the formulas above (SPRY30, SPRX30, SPRXZ). **A copy has no axis**: SPCOPY's second object has 0,0,0 to 320,0,0, which is only the distance that it was copied (one case seen).
6. **Change 0 doesn't mean never changed.** Erase and then Unerase sets it to 0, though the other state is kept: UNERPAIR is MOV with change 0 instead of 1, and SPUNER is SPCLEAN with 0 instead of 7. Guess: 5, which no file of ours or sample has, is what Erase puts there in memory; erased objects aren't written.
7. **Erased objects leave nothing**, whether first, last, with another state, or all of them (SHORT, ERPAIR, ERALL). Unerase puts an object back at its old place in the order (UNER1 is LINES3 but for w).
8. **w at offset 28 is junk**: it differs between files that are otherwise the same (BASE and NUMPT, LINES3 and UNER1). It isn't random: BASE2, drawn by the same steps after a restart, is identical to BASE. Loading a file and saving it again changes no byte (tried with SPCOPY, SPMOV, OFF, EGAVGA; the second saves weren't kept).
9. **Undo twice** gives the same file as no Undo (MOV, MOVUU: identical, byte for byte).
10. **A copy** takes only the state on the screen: change 0, no other state, also of a moved object (MOVCOPY) or of a freshly spun shape (SPCOPY).
11. **Num Points** (which turns the object cyan) writes nothing (NUMPT against BASE).
12. **A circle's "final place"** moves it before it exists: CIRFIN is CIR 100 further right, change 0, no other state.
13. **EGA and CGA drawings on a VGA screen**: all y are multiplied by 479/349 or 479/199, of points, box, middle and axis; x and z stay. The same with Load > Merge (EGAVGA, CGAVGA, MERGEGA).
14. **Saving over a longer file cuts it to length**, with the name typed or clicked in the list (three lines saved as OVER, then two saved over it: 218 bytes, the same layout as SHORT; 378 bytes saved over with 112 by clicking the name: 112. These files aren't kept).

## The sample with one object too many

`3DPICS.CAD` of the package counts 12 and holds 13. The 13th is 1,802 bytes: a 3D shape of 108 points, change 6; no counted object has 108 points. Additions 7 and 14 rule out two ways that it might have got there (a tail left by saving over a longer file, and an erased object). **Still open.** A reader must go by the count, and may keep or drop the rest.

## Still open

- Change 5 (see 6).
- The sample above.
- Other revisions: we have only 1.01.
