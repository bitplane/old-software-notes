# The garage door: what the film draws

A garage from the side, with a car in front of it and a door in one piece that hangs on two arms. It's our own design. Nothing was copied or traced. Everything is a thin outline, because the program has nothing else: black lines, and a small red, green and blue corner for each marker and each part's middle.

- **The car** faces the garage: a long box, a shorter one on top, two wheels.
- **The garage** is one side wall, as high as the ceiling, and a board over the door. The ground is a flat slab.
- **The door** is a slab as wide as a real one. That shows only from an angle. From the side it's a thin strip.
- **The two arms** are narrow strips beside the door. The other side of the door would have the same two, and the narrator says that they're left out.

`film-picture.png` is the picture from an angle, with the door as far out as it comes. All three drawings are in the test data of `oldcad`, in `tests/data/freecad-1`: `GARAGE0` with the parts apart, `GARAGE1` the first try and `GARAGE2` the second, with pictures. The README there has every number.

The short black line with two squares in `film-picture.png` belongs to the program. It's what tips the view, and it stays as long as the view is tipped.

## Sizes, in metres

Zero is the lower outer corner of the shut door. x goes into the garage, y up, z towards the viewer. So the car has minus numbers.

| Part | x | y | z |
|---|---|---|---|
| Door | 0 to 0.05 | 0 to 2.13 | -2.44 to 0 |
| Lower arm, drawn beside it | -1 to -0.94 | 0.4 to 1.71 | 0 to 0.02 |
| Upper arm, drawn beside it | 0.6 to 0.66 | 0.9 to 2.075 | 0.04 to 0.06 |
| Side wall | 0 to 2.4 | 0 to 2.44 | 0.1 to 0.2 |
| Board over the door | 0 to 0.05 | 2.18 to 2.44 | -2.44 to 0 |
| Ground | -5.6 to 2.4 | -0.05 to 0 | -2.6 to 0.2 |
| Car, lower box | -5.5 to -1.3 | 0.3 to 0.9 | -2.1 to -0.4 |
| Car, upper box | -4.9 to -2.5 | 0.9 to 1.45 | -2.1 to -0.4 |
| Wheels, radius 0.3 | middles at -4.65 and -2.15 | 0.3 | -0.6 to -0.4 |

| Hinge | Place on the shut door or the wall | First try | Second try |
|---|---|---|---|
| Lower arm, on the door | 0.025, 0.45 | | |
| Upper arm, on the door | 0.025, 1.85 | | |
| Upper arm, on the wall | 0.85, 1.10 | | |
| Lower arm, on the wall | | 0.025, 1.70 | 0.025, 1.25 |
| Lower arm, hole to hole | | 1.25 | 0.80 |
| Upper arm, hole to hole | | 1.115 | 1.115 |

The door is 7 by 8 feet. [Clopay, a maker of garage doors](https://www.clopaydoor.com/residential/buyingguide/what-is-the-average-garage-door-size), gives 8 feet wide by 7 high as one of the two most common sizes. All the other sizes are this garage's own, and the narrator says so for the car and the arms.

In feet, as spoken: 2.13 is 7 ft, 2.44 is 8 ft, 1.30 is 4 ft 3.2 in, 1.25 is 4 ft 1.2 in, 1.115 is 3 ft 7.9 in, 0.80 is 2 ft 7.5 in, 0.45 is 17.7 in.

## Does it work?

Worked out by hand with circles (`tools/film/door.py`) and compared with every picture that the program saved (`tools/film/compare.py`).

| | First try | Second try |
|---|---|---|
| Farthest that the lower edge comes out, in the program | 1.6722 (picture 93) | 1.1583 (picture 99) |
| The same, by our own sums | 1.6723 | 1.1583 |
| Car's front | 1.30, so it's hit at picture 53, 0.64 above the ground | 1.30, so 0.142 is left |
| Leaning when open (90 is level) | 90.1 degrees | 89.7 degrees |
| Room under the open door | 2.00 | 2.02 |
| Nearest to the board over the door | 0.048 | 0.039, at 17 degrees of the arm (picture 18) |
| Highest point of the door, ceiling 2.44 | 2.13 | 2.32 |

At no saved picture is the door more than 0.02 mm from where our sums put it. The 0.142 holds however high the car is. This car is lower, so its box is never nearer than 0.165.

With gravity on, the door takes the same path as without it, to a ten-thousandth of a millimetre.

- **It shuts flush.** The first picture of both tries has the door upright, with its corner at 0, 0.
- **The arms never meet a bolt.** The lower arm runs right beside the door, the upper one outside it, so they can cross. The nearest that an arm comes to the other one's bolt is 11 cm (`tools/film/pins.py`).
- **The lower arm is drawn too long in the second try**, by 45 cm. That's the piece to be sawn off. The narrator says it. It doesn't touch anything either.

## What it doesn't say

The door's weight, the springs and how the bolts are held in the wall. The narrator leaves the first two to somebody who does it for a living.
