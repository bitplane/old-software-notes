# The bush: what the film draws

A plain bronze bush with a flange, for a gate hinge whose eye has worn. Our own design. Left: the bush seen from the flange end, three circles, the middle one dashed because the body is hidden behind the flange. Right: the bush cut in half along its length, with hatching where metal is cut. Centre lines in green, shapes in yellow, sizes and hatching in light blue, on black. Two lines of notes below.

The finished drawing is `film-picture.png`. The three stages, before, after and with the copy of 80 that says 40, are in the test data of `oldcad`, as `BUSH30`, `BUSH40` and `BUSHX2` in `tests/data/megacad`. Its README has every coordinate.

## Numbers, in mm

| Part | Before | After the stretch |
|---|---|---|
| End view, centre 36,52 | circles of radius 16, 8 and 11 (dashed) | same |
| Flange | x 72 to 77, diameter 32 | same |
| Body | x 77 to 107, diameter 22 | x 77 to 117 |
| Bore, all the way through | diameter 16 | same |
| Corner off the far end | 1 x 1 | same |
| Centre lines | 18,52 to 54,52; 36,34 to 36,70; 68,52 to 111,52 | the last one to 121,52 |
| Sizes, layer 2 | 30, 35, Ø32, Ø22 +0.035/+0.022, Ø16 +0.205/+0.095 | 40, 45, the others the same |
| Notes, layer 2 | Hinge bush, bronze, make 1 / End corner 1 x 45 deg. | same |

No line crosses a tolerance figure. So Ø16 is on a pointer from the end view, and not on the cut view.

## The fits

Read in the tables of IS 919 (Part 2):1993, which is the same as ISO 286-2:1988: https://law.resource.org/pub/in/bis/S01/is.919.2.1993.pdf (tables 2, 6, 22 and 26, PDF pages 13, 17, 33 and 37).

| Where | Hole | Shaft | By hand |
|---|---|---|---|
| Bush in the eye | 22 H7: 0 to +0.021 | 22 p6: +0.022 to +0.035 | 0.022 - 0.021 = 0.001 and 0.035 - 0 = 0.035. The bush is always larger, by 0.001 to 0.035 |
| Pin in the bush | 16 C11: +0.095 to +0.205 | 16 h11: -0.110 to 0 | 0.095 - 0 = 0.095 and 0.205 + 0.110 = 0.315. The pin is always loose, by 0.095 to 0.315 |

Pressing in can close the bore by at most what the bush was too large, 0.035. That leaves 0.060 or more.

What they are for: H7/p6 for bushings that are pressed in, C11/h11 for loose running, pivots and latches, and parts with dirt or rust (https://en.wikipedia.org/wiki/Engineering_fit; also https://amesweb.info/fits-tolerances/preferred-tolerances-table.aspx).

The drawing gives the numbers and not the names H7 and so on. The film says that the eye is reamed to no more than 0.021 over. That comes from the table and is not on the drawing.

## Polish words in the captions

| On the screen | English | Looked up |
|---|---|---|
| L, P | left, right (lewy, prawy) | Wiktionary |
| Siatka | grid | Wiktionary has net, mesh; the program's points jump to the grid |
| powrót | back, return | Wiktionary |
| Kreskowanie | hatching | Wiktionary: lines covering a surface |
| Rozciąganie | stretching | Wiktionary, noun of rozciągać |
| Skalowanie | scaling | Wiktionary, noun of skalować |
| Odbicie | reflection, here mirror | Wiktionary |
| Fazowanie | chamfering | Wiktionary has only faza, chamfer |

## The frame

The program's window at 1440x960, pixel for pixel, at the top of a 1920x1080 frame. A strip of 120 below it for the captions. The voice says what to press and where; the caption has the command's name, for example "Rozciąganie = stretch". Closer looks at the two tolerances, at 30 turning into 40, and at the 40 on the large copy. No box with files or folders is shown.
