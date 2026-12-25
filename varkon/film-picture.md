# Pantry shelves: what the film draws

Shelves for a pantry, under a beam that's 75 inches off the floor. At least 40 half-gallon jars of dry beans and 90 half-pint jars of jam have to fit. The question is how many shelves each kind should get, and the answer is four and four. Our own design, in inches.

There are two drawings.

1. The front, flat, with sizes. It starts with three lines from the menus. The rest is written into the text that Varkon made of them: a loop, a condition that stops at the beam, and a number called `rows`.
2. The same shelves in space, shaded, under the beam, with the front row of jars. Boards and jars are parts with their own sizes. This one was written ahead of time.

`film-picture.png` is the second one. Both are in the test data of `oldcad`, in `tests/data/varkon`: `pantry3`, `pantry4`, `pantry5`, `pantryjars` and `pantrytall`. The README there has every number.

| `rows` | Height | Under the beam | Jars of beans, 12 to a shelf | Jars of jam, 24 to a shelf |
|---|---|---|---|---|
| 3 | 71.25 | 3.75 | 36, too few | 144 |
| 4 | 70.75 | 4.25 | 48 | 96 |
| 5 | 70.25 | 4.75 | 60 | 48, too few |

With jam jars of 5.5 there's room for three shelves of them, 72 jars. That's too few.

`tools/film/sums.py` has the sums, and the wood: nine boards of 28 and two sides of 70.75 come out of three 1x12s, 12 feet long. From corner to corner it's 71.64, so it can be put together on the floor and stood up.

## Where the sizes come from

| Size | From |
|---|---|
| half-gallon jar, 9.4 high, 4.4 wide | a shop's listing. The drawing allows 9.5 |
| half-pint jar, 3 15/16 to 4 high | shops' listings. The drawing uses 4, and 3 for the width |
| 1x12: 0.75 × 11.25 | the usual planed size |
| beam at 75, boards of 28, 1.25 above each jar | our own |

Measure the jars before sawing.
