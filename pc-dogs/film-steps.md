# Steps

The times are from the finished film, 5:19, and are where the words start. `tools/film/take.py` does all of it in one take of about 8 minutes, from an empty sheet, with everything typed in keyboard mode (`K`). It was done twice, and the two files are the same byte for byte. "Cut" is work that the film leaves out: most of the typing, all but the first four lines of the file, and going back to the full page.

The wheels in e2 and g1 come up at their true speed. The screen is only enlarged by whole steps, 2, 3 or 4 times, so that thin lines stay even. The command lines at the bottom are kept in the picture when the drawing is enlarged. `tools/film/data.sh` and `data2.sh` made the drawings on the way and the extra wheels, the plots and the pictures.

Not in the film: the start of the program, the initials, the main menu and "Start" for a new sheet (A3, one view).

| Line | At | What's typed | What's seen |
|---|---|---|---|
| a1, a2 | 0:00 | | the finished pair, without its text, then the old wheel with only the roller of the new one |
| b1 | 0:16 | `K` | the empty sheet, the pointer goes down the letters and the numbers |
| b2, b3 | 0:28 | `FA15` inches, `LT3` dashes. `LN5`: `X=4.5,Y=6`, `A=0,L=3.75`, `A=360`, then `X=10.5,Y=6`, `A=0,L=2.25`, `A=360`, `AC` | two dashed circles that touch |
| b4, b5 | 0:48 | `LN2`: `X=.2,Y=6 X=12.9,Y=0`, `X=4.5,Y=1.2 X=0,Y=9.2`, `X=10.5,Y=1.2 X=0,Y=8`, `AC`, `LT1` | center lines |
| c1, c2 | 1:08 | | still |
| d1, d2 | 1:30 | `SY30`, `WHEEL.PAR`, `Y`, `I`, then lines 1 to 17 of `wheel.par` | the page fills. Line 2 and 3 marked for d1, line 4 for d2 |
| d3, d4 | 1:49 | Return for a new page, lines 18 to 33 | the four groups of three lines marked in turn |
| d5 | 2:02 | | every T at a start marked |
| d6 | 2:12 | lines 34 to 37 | the last three marked, then `*TOOTH` |
| e1 | 2:24 | line 38, Return for a new page, lines 39 and 40, an empty line, `FILTXWHEEL.PAR`. `SY2`, `WHEEL.PAR`, `30,4.5,0` | back to the drawing |
| e2, e3 | 2:30 | | the old wheel comes up in 8 seconds, at its true speed. Then `FA1`, `VS9`, `X=4.1,Y=9.15`, `X=1.6,Y=1.13`: one tooth, with four middles marked |
| f1 | 2:49 | `VS1`, `0,1` | drawing in view 0, with view 1 below it |
| f2 | 3:00 | `SY2`, `WHEEL.PAR`, `20,10.5,9` | a wheel of 20 |
| f3 | 3:09 | `VS9`, `X=6.3,Y=4.5`, `X=4.2,Y=3` | the teeth cut into each other |
| f4 | 3:17 | `VS12`, `DE1`, `AC`, `FA1` | only the old wheel |
| g1 | 3:22 | `SY2`, `WHEEL.PAR`, `18,10.5,10` | a wheel of 18 |
| g2, g3 | 3:33 | `VS9` as before, `VS12` | the teeth mesh. Then f3 and g2 side by side |
| h1 | 3:44 | `DE1`, `AC`, `FA1`, `SY2`, `WHEEL.PAR`, `18,11,10` | the wheel half an inch farther over |
| h2 | 3:54 | `VS9` as before | the tips still pass each other |
| i1 | 4:01 | `VS12`, `DE1`, `AC`, `VS1`, `1,0`, `SY2`, `WHEEL.PAR`, `18,10.5,10` | the real one |
| i2 | 4:08 | `LN5`: `X=10.5,Y=6`, `A=104.48,L=.5`, `A=331.04`, then `X=10.5,Y=6`, `A=0,L=1`, `A=360`, `AC`. `LN1`: `X=10.375,Y=6.484`, `X=0,Y=.141`, `X=.25,Y=0`, `X=0,Y=-.141`, `AC` | shaft hole, slot, hub |
| i3 | 4:18 | the two cut faces with `LN1`, `HA12` `.12`, `HA1` `A`, one point on each. Then teeth, hole and ends, and a center line. All points are in `take.py` | the wheel cut through |
| j1 | 4:27 | `TE3`, `TE17`, `X=10.8,Y=2.2`, `NEW, 18 TEETH`, `AC`. `VS9`, `X=8.7,Y=1`, `X=5,Y=3.55` | a bow tie, then the words |
| j2 | 4:38 | `VS12`, `FA3`, `TE4`, `TE17`, the same again, `X=.4,Y=.6`, `OLD, 30 TEETH`, `AC` | readable labels |
| j3 | 4:45 | `DI2`, three points for each size. `DI13` `1` before 5.2 and 1.5. `DI27` for the shaft | the sizes |
| j4, j5 | 4:57 | `FA1` | the finished sheet |
