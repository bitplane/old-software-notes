# The picture

A round kitchen table with four stools, and a lamp hanging over it: shade, bulb, socket and cord. Our own design with round numbers, not taken from a photo, a product or a sample.

10 units are an inch. 0,0,0 is the middle of the bulb, because the program's viewer always looks at 0,0,0. x goes right, y up, z away.

| Item | Object | Colour | Drawn, on the grid of 50 | Scale | Real size |
|---|---|---|---|---|---|
| shade, first | Root | Shade | sweep, 16 faces: -400,-150 -150,300 0,300 | 0.2 | 16 in wide below, 6 above, 9 deep. The edge is 3 in below the middle of the bulb |
| shade, deeper | Root | Shade | the same with the first point at -400,-300 | 0.2 | 12 in deep, the edge 6 in below |
| bulb | Root | Bulb | sweep, 12 faces: 0,250 -200,150 -250,0 -200,-150 0,-250 | 0.04 | 2 in across |
| cord with socket | Root | Cord | sweep, 8 faces: -100,0 -100,50 -50,50 -50,250 -500,250 -500,300 0,300 | 0.05,1.2,0.05 | the socket is 1 in across, the cord half an inch. A cup 5 in across and 6 high ends 36 in above the bulb, at an 8 ft ceiling |
| stool | Stool | Stools | sweep, 12 faces: -150,0 -50,50 -50,350 -200,400 -200,450 0,450 | 0.4 | 18 in high, seat 16 across |
| table | Kitchen | Wood | sweep, 16 faces: -350,-450 -350,-400 -50,-350 -50,200 -500,250 -500,300 0,300 | 0.4, moved 0,-420,0 | 30 in high, 40 across, foot 28 |
| four stools | Kitchen | | Stool at -270,-600,0 270,-600,0 0,-600,-270 0,-600,270 | | 27 in from the middle |
| two sight lines | Kitchen | Sight | planes with two corners in each end: -240,-150,0 to 0,-10,0, and -240,-80,0 to 240,-80,0 | | taken out again at the end |
| Kitchen | Root | | at 0,0,0 | | |
| lamp | Root | | at -350,700,-450 | | only for the shading |
| floor | Kitchen | Floor | plane: -700,-600,-500 -700,-600,1500 700,-600,1500 700,-600,-500 | | 11 ft 8 by 16 ft 8. It goes far to the back because Preview sorts faces by their middle, and the floor has to be painted first |

For the finished picture the two lines come out, a floor goes in, and everything in Root is moved up by 130, so that it fills the height of the screen.

Viewer from the seat: 90, -32, -283. For the finished picture: 20, 18, -4500.

Colors: Shade 20,80,40; Wood 100,60,20; Stools 40,60,100; Cord 60,60,60; Sight 100,0,0; Floor 80,80,80; Bulb 100,80,0. The first six are in the empty scene beforehand, Bulb is made in the film. They are chosen so that the colored lines (F6) come out right in 256 colors.

# The numbers

| Question | Answer |
|---|---|
| Table 30 in, seat 18 in | this drawing's own, ordinary sizes |
| Eyes above the seat, sitting upright | 27.48 in for the 5th percentile of women, 33.86 in for the 95th percentile of men. [Anthropometric Data for U.S. Adults, NC State ergonomics center](https://ergocenter.ncsu.edu/wp-content/uploads/sites/358/2026/02/01-Anthropometry-Summary-Tables.pdf), line 9 |
| Eyes above the floor | 45.5 to 51.9 in. The drawing uses 45 and 52, half an inch worse at the low end |
| Eyes from the middle of the table | 24 in, so 4 in behind the edge. This drawing's own |
| Which eyes decide the depth? | the low ones, as they look up most steeply |
| The sum | the bottom of the bulb is 1 in below its middle, the low eyes 15 in: 14 in between them. The edge is 8 in out of 24, a third of the way. A third of 14 is 4 2/3. So the edge has to be that far below the bottom of the bulb, 5 2/3 in below its middle. The drawing has 6 |
| Exactly, with the round bulb | 5.77 in. 0.23 to spare |
| With the drawing's flat faces, by ray tracing | short shade: the low eyes see the whole bulb. Deep shade: nobody at the table sees any of it, at 24 in or further |
| Leaning in | the low eyes see the bulb again once they are nearer than 22.9 in, so after about an inch |
| Which eyes decide the height? | the tall ones, 52 in above the floor. The edge hangs at 54 in, 2 above their level line, and 24 above the table. [A lamp maker](https://louispoulsen.com/en-us/reflections/lighting-above-your-dining-table) advises 24 to 28 in from table to lamp |
| Eye to bulb | 28.30 in, 32.01 degrees below level |

`tools/film/sums.py` works these out.
