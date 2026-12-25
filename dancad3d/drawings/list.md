# Our DANCAD3D test drawings

We drew all of these for this purpose in DANCAD3D 2.5G (DOS, for release February 1991). There are no names in them.

This folder has the 3D-Quick files, five element sets and three macros. The other formats, plots, prints, pictures and the macros of all the rest are in the test data of oldcad, `tests/data/dancad3d`. The program opened every file again and saved the same numbers.

Positions are x,y,z. x right, **y down**, z towards you. In inches, except the gates, which are in feet. Lines are colour 1, width 1, solid, except where it says so.

| File | What is in it |
|---|---|
| empty | nothing |
| lines | 0,0,0 to 2,0,0. 0,0,0 to 0,1,0. 0,0,0 to 0,0,0.5. -2.5,-1.25,0.25 to -1.5,-0.5,1 to -1.25,0.75,-0.375. No length at 1,0.5,0 |
| curves | 24 sides, radius 0.75 at -1.5,-0.5,0. 5 of 24 sides, radius 1 at 0.5,-0.25,0.5. Both colour 4. 5 sides, radius 0.5 at 1.75,0.75,0, colour 2. -2,1,0 to -1.5,0.7,0 to -1,1.2,0 to -0.25,0.8,0.4, and the smooth line made from it |
| styles | 11 lines from -2,y,0, y -1.25 to 1.25 by 0.25, to x 1 to 2 by 0.1 and z 0 to 1 by 0.1. Colour, width, end shape, style: 1 1 0 0. 2 1 0 0. 3 4 16 25. 4 5 1 58. 5 2 18 251. -6 9 3 9. 0 1 20 18. 127 2 0 11. -127 0 16 129. 4 20 16 0. 4 20 0 0 |
| pens | five lines from -2,y,0, y -1.25 to 0.75 by 0.5, to x 1 to 2 by 0.25, y 0.25 further down, z 0.25. 1 1 0 0. 2 2 0 0. 3 1 0 58. 4 3 0 59. 5 1 0 57 |
| elems | triangle -2,-1 -1,-1 -1.5,-0.25, colour 4, centre -2,-1,0. 0,-1,0 to 1,-1,0 to 1,-0.5,0.25, colour 2, centre 0.125,-0.5,0.25. 0,0.5,0 to 0.25,1.25,0.75 |
| text | "Gate 7" at -2,-1,0. "Post B" at -2,0,0, turned 30 about z. "Rail" at 0.5,-1,0, turned 60 about y, slanted. "Slot 4" with its middle at 0.5,1,0.5. The letters are short lines |
| solids | a five-sided shape -2,-1 -1.25,-1 -1.25,-0.5 -1.625,-0.25 -2,-0.5, thickened to z 0.4. The profile 0.2,-0.5 0.5,-0.5 0.3,0 0.6,0.4 0.2,0.4 turned in 12 steps, moved 0.5 up. Its first three points turned through 4 of 12 steps, moved 1.5 right. The angle -2,0.5 -1,0.5 -1,1, sloped by 0.5 |
| copies | the L 0,0 1,0 1,0.25 0.25,0.25 0.25,0.75 0,0.75, and copies: at 1.25,0,0. At -2,0,0 turned 30 about z. At 0,-1.25,0 turned 40 about y. At -2,-1.25,0 turned 25 about x. At 1,-1.25,0 stretched 1.5 by 0.5. At 1.25,1.25,0.5 flipped |
| views | box -1.5,-0.5,0 to 0.5,0.5,0.75. -1.5,-0.5,0.75 to -1.5,-1.25,0.375 to -1.5,-0.5,0, colour 4. 0.5,0.5,0.75 to 1,0.5,0.75, colour 2 |
| dimen | drawn by hand: -1.5,-0.5 to 0.25,-0.5 to 0.25,0.75. The dimension 1.750 from -1.5,-1 to 0.25,-1 |
| gate1, swing | the practice piece. Posts -0.75,-5.5,-0.25 to -0.25,0,0.25 and 10.25,-5.5,-0.25 to 10.75,0,0.25. Ground -2,0,0 13,0,0 13,-1.5,-11 -2,-1.5,-11. Gate 0,-4.5 to 10,-0.5, rails at -3.5, -2.5, -1.5, brace 0,-0.5 to 10,-4.5, hinge 0,0,0. The macro `swing` opens it in ten pictures |
| gshut, guphi, gdown | the gate from the film: shut, turned 90 uphill with the hinge at 0,0,0, and turned -90 downhill with the hinge at 0,0,0.25. The README of oldcad's test data has all the numbers. `open.mac` is the macro from the film. `gates.mac` made the three |
