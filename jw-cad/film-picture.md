# The picture

A plan of a yard, seen from above, on an A4 sheet at 1:100, north up. It's our own plain design. Nothing was copied or traced, nothing comes from the program's own drawings, and there are no names in it.

- **At the top** the vegetable bed, 6 by 2 m, with three rows of eleven cabbages. It lies along the north fence, so nothing fits behind it.
- **Below it** the shed, 3 by 2 m, with a ridge, a door that swings open, and a gate in the fence in front of it.
- **Around it** the fence, 10 by 11 m, and beside it a line that points north.
- **Between shed and bed** the size 4,000, and the edge of the places that are in shadow for 2 hours or more on the shortest day. It stops short of the bed.
- Title "Shed and bed", 1:100.

The shed stands in two places, on layers of their own, and each has its shadows. The finished picture shows only the second place.

| Layer | Name | Holds |
|---|---|---|
| 0 | Yard | fence, gate, north line |
| 1 | Bed | bed and cabbages |
| 2, 3, 4 | Shed 1, Shade 1, Hours 1 | first place, its shadows every hour, its 2 and 3 hour lines |
| 5, 6, 7 | Shed 2, Shade 2, Hours 2 | second place, the same, only the 2 hour line |
| 8 | Spring | shadows of the second place at the equinox |
| 9 | Sizes | size, door, title |

Kinds of object: lines, boxes, circles, an arc, copies, a turned copy, heights, a north mark, shadow curves, a dimension, texts, layers with names. `film-picture.png` is the finished drawing on the program's screen.

## The two places

| | First | Second |
|---|---|---|
| Side towards the bed | 3 m, along the eaves | 2 m, the gable end |
| Distance to the bed | 1 m | 4 m |
| Longest shade on any part of the bed, midwinter, 8 to 16 | 8 h | 1.6 h |
| All the bed over 2 h | yes | no part of it |
| Part of the bed over 3 h | five sixths | none |
| Equinox | reaches the bed | stops 1.8 m short of it |

The first place isn't wrong by an invented slip. It keeps the shed near the bed, and only the shadows show what's the matter with it.

## The shadows, checked with our own sums

Eaves 2.2 m, ridge 3 m, 36 degrees north. Our sums use solar time, a sun 23.45 degrees south of the equator, and no refraction (`tools/sun.py`). The program's numbers are from the saved drawing.

| | Our sums | Program |
|---|---|---|
| Noon, 3 m ridge | 5.083 m north | 5.082 m north |
| 9 o'clock, the same | 6.69 m west, 7.25 m north | 6.69 m west, 7.25 m north |
| 15 o'clock | 6.69 m east, 7.25 m north | 6.69 m east, 7.25 m north |
| Equinox, all day | edge 2.18 m north | 2.18 m |
| Points on its 2 hour line | 2.00 h on average (0.3 off at worst, at the corners) | 2.0 |
| Points on its 3 hour line | 3.00 h on average (0.02 off at worst) | 3.0 |

- **North is up.** The noon shadow falls up, mornings to the left and afternoons to the right, as they should.
- **It's true solar time.** The shadows at 9 and 15 are mirror images. The narrator says so in one line.
- **Midwinter is the worst.** We worked out eleven dates from midwinter to midsummer, from sunrise to sunset. No part of the bed loses more than 1.6 hours on any of them, and from the middle of February it loses none. So the last line of the script holds, at 36 degrees north.
- The program takes a real pitched roof, so nothing is simplified there. Eaves that stand out aren't drawn.
