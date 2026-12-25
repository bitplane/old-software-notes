# CC-SURVeyor 4: how big it is, and how long the film should be

**One film of 5 to 6 minutes.** The program does sums with points. The plot is a view of the result and not a drawing board. One problem, worked through to an answer, shows it better than a tour.

## Counts

CC-COGO has 71 menu items, CC-PLOT has 47, and about 20 of those are in both. 7 layers, each with its own colour, 6 line types, 99 points. `pictures/cogo-menus.png` and `pictures/plot-menus.png` show nearly all of them.

| Menus | Items | Must show | Worth showing |
|---|---|---|---|
| COGO File, Edit | 20 | save, Draw lines | list points |
| Cogo | 13 | Traverse, Inverse, Area | Dist-dist, Brg-brg, a curve, 90 offsets |
| Road/lot | 8 | one of area/Rotate or cul De sac | |
| Topo | 4 | none | Radial topo |
| Utility | 12 | Station line or a stakeout | |
| Modules, Settings | 14 | layers for colour | linetYpes |
| PLOT File, Edit, Plot, Utility, Modules, Settings | 47 | Scale, Origin | Rotate view, DXF |

## Times

Measured on the practice piece, one run at the pace of a hand: 11 steps in 99 seconds, so 9 seconds a step. A side of a boundary takes 5.

| Film | Working time | With talk |
|---|---|---|
| Boundary, area and one answer | 1 min | about 3 min |
| **The same, setting out, layers and the plot** | **2 to 2.5 min** | **5 to 6 min** |
| A tour of everything worth showing | 6 min | about 10 min, and dull |

The working time of the first row is measured. The rest is my judgement; allow a minute either way.

## What looks good

- Typing a side and pressing F10: the boundary grows from one look to the next.
- The area as a number with one decimal, and the cut that makes it come out at the size asked for.
- Bright points and lines in seven colours, once layers are used.
- Clear cyan and red menus, and big letters that can be read in a small picture.

## What looks poor

- **Layer 1 has dark blue lines on black.** They nearly vanish on film. Set the current layer to 3 (cyan), 5 or 7 before starting.
- The picture jumps between 720x400 and 640x480 with every F10.
- Most of the work is numbers. Say what each means, and look at the plot often.
- The plot has only point numbers. Names, heights, sizes and a title can't be shown on the screen.
- Point numbers run into each other when points are close, as in small street corners.
- The first look at the plot fits the screen. After that F10 keeps the same view, and points added further out are cut off until Home is pressed.
- Nothing can be drawn with the mouse.

A finished sheet for the end of the film is best made from the `.PLF` file. It has numbers, heights and descriptions as text.

## Before filming

- Start the program afresh. Reset keeps the old layer names.
- Description toggle off, unless the descriptions are needed: it's one question less for each point.
- Work out every answer first. The program doesn't say when a typed number is silly.
- Keep curves under 180 degrees, and the area to cut off to seven characters.

## Ideas for subjects

None is one of the films we have. The land is invented and has no name.

1. **A field to be divided in two equal parts.** Two heirs each get half, and the fence has to start at the gate post. Boundary, area, area/Rotate, posts along the line. This is the practice piece, so it's known to work in 100 seconds.
2. **A corner post that has gone.** The old notes give its distance from two posts that still stand. Dist-dist finds two places, and the bearing in the notes says which. Then a stakeout tells where to dig.
3. **A turning circle at the end of a lane.** The fire engine has to turn round, and the owner wants to know how much of the meadow it takes. cul De sac, lines, a lot area. The best looking plot.
4. **A shed too near the boundary?** Two neighbours disagree. Measure its four corners from two points, and 90 offsets gives the distance of each from the line. A clear answer at the end.
5. **A curved path between two straight ones.** The digger needs a peg every 10 feet on the bend. inscribe Curve, Station curve, Curve stakeout. Good for showing curves.

The first one is my choice: it uses the strongest commands, and it ends with two areas that anyone can compare.
