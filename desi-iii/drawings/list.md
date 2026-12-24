# Test drawings made in DESI-III 6.03

All drawn by us through the program, with typed positions. Nothing is copied. Each `.DIN` is the binary export and the `.ASC` of the same name is the text export.

**Take the layers from the `.DIN`.** Version 6.03 writes the number of the drawing in the text file where the layer belongs. Dates after 1999 come out as `******` there too.

Unless a line says otherwise: sheet A2, 594 x 420 mm, unit 1 mm, scale 1/1, grid 1 x 1, 0,0 at the bottom left, layer 1, width 3 (0.35 mm), pattern 1 (solid). `50,50` is x,y in mm.

| File | What's in it |
|---|---|
| LINE | a line 10,20 to 110,70 |
| COLOURS | ten lines from x 20 to 120, at y 20, 40 ... 200, with widths 1 to 10 in that order. In this program the width sets the colour |
| LAYERS | lines from x 20 to 120 at y 30, 40, 50, 70, 200, 340, on layers 1, 2, 3, 5, 18, 32. Layer 1 active, 3 invisible, 5 visible but not detectable, the rest detectable |
| PATTERNS | lines from x 20 to 220 at y 20, 40 ... 160, with patterns 1 to 8. Pattern 7 asked for a number and got 2 |
| SPECIAL | the same at y 200, 220 ... 300, with patterns 10 to 15. Pattern 10 asked for the number of wires and got 2 |
| DIMS | 14 dimensions, listed below |
| SHAPES | rectangle 50,50 60 x 40. Triangle, centre 150,70, first corner 170,70. Hexagon, centre 220,70, first corner 250,70. Circle 80,150 radius 20. Same radius: arc at 80,200 and sector at 80,250 from 0 to 90 degrees, segment at 80,300 from 0 clockwise to 90. Ellipse 200,150, half width 40, half height 20, and its arc, sector and segment at 200,200 200,250 200,300 with the same angles |
| CURVES | open 50,50 100,90 150,40 200,80 with 5 steps between points. Open 250,50 300,90 350,40 400,80 with 0 steps, so straight. Closed 50,150 100,200 150,150 100,120 with 10. Open, 12 points, x 200 to 365 in steps of 15, y 150 and 170 in turn, with 15 |
| HATCH | rectangles 70 x 50. Bottom row, y 50, x 30, 120, 210, 300, 390, 480: the six modes in the order of the menu, 45 degrees, width 1, distance 5. Second row, y 150: x 30, single, 0 degrees, width 2, distance 3; x 120, 90 degrees, width 3, distance 3, shift 1/2; x 210, "Full", 90 degrees, width 2. Triangle of three lines 30,250 100,250 65,300, hatched as an area, 45 degrees, width 1, distance 1 |
| TEXTS | 33 texts, listed below |
| PART | a symbol: rectangle of four lines 0,0 to 20,10, and a circle 5,5 radius 3 |
| PLACED | PART nine times: at 50,50; 100,50 twice the size; 200,50 turned 90 degrees; 250,50; 330,50; 430,50 at 2.5 and turned 30 degrees; 250,100 mirrored in X; 330,100 mirrored in Y; 410,100 in both. The `.DIN` holds PART as well |

## DIMS

| Where | Kind | Setting |
|---|---|---|
| 50,50 to 110,50 | linear | level -1 |
| 50,100 to 110,130 | linear, upright | level -3, no extension lines, reads 30 |
| 50,160 to 110,160 | linear | level +2, "ABC" typed after the number |
| 50,200 to 110,200 and 170,200 | coordinate | two dimensions from one start |
| 250,50 to 290,50 to 340,50 | chained | two dimensions |
| 250,100 to 300,100 and 350,100 | referenced | two dimensions |
| 250,150 to 310,150 | linear+ | number outside, at 330,160 |
| 50,250 to 110,250 | linear | tick, number inside the line, size 3.5/2.5, gap 5 |
| 50,300 to 110,300 | linear | hollow arrow, number above the line, size 2.5/1.8, gap 15 |
| 50,350 to 110,350 | linear | open arrow, number above the line, size 2.5/1.8, gap 0 |
| 450,50 to 500,80 | arrow | open arrow, no text |

The others have filled arrows, the number above the line, size 2.5/1.8 and a gap of 20 mm.

## TEXTS

- At x 50, each in the size that it names: `Roman 3` y 50, `Size 1` 70, `Size 2` 90, `Size 4` 110, `Size 5` 130, `Size 6` 150, `Size 7` 170, `Size 8` 195, `Size 9` 225, `Size 10` 260.
- `Oblique 5` at 50,300. `Way 90` at 300,50, `Way 180` at 450,60, `Way 270` at 330,150.
- `Z1` to `Z9`: the nine zones, 1 to 3 at y 180, 4 to 6 at 210, 7 to 9 at 240, at x 400, 460, 520. `Z11` to `Z14` and `Z16` to `Z19`: the same with a gap, at y 280, 310, 340.
- `Under_` at 50,350, which shows underlined. `A b C 1/2 + - ( ) .` at 50,370, where `( )` becomes one round sign.
