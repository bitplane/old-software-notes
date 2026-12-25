# CAD-3D 1.0: how big it is, and how long the film should be

## In short

**One film of 5 to 6 minutes.** The program is small: eight menus, two drawing tools, four ways to join. One object that is spun, cut and lit shows nearly all of it. Film it in colour for the pictures.

## Counts

| Menu | Entries | Must | Worth | Leave |
|---|---|---|---|---|
| File | 14 | 2 | 4 | 8 |
| Modes | 11 | 3 | 4 | 4 |
| Views | 9 | 2 | 1 | 6 |
| Light | 4 | 1 | 2 | 1 |
| Generate | 8 | 2 | 1 | 5 |
| Join | 2, and 4 ways | 1 | 3 | 2 |
| Objects | 12 | 3 | 3 | 6 |
| **Total** | **about 60** | **14** | **18** | **32** |

The sorting is our opinion.

**Must:** spin, extrude, snap, segments, drag, rotate, subtract, solid, edges only, walking the camera round, full-screen picture, a light, save.

## Limits

- 20 objects. 50 points in an extruded outline, 32 in a spun one. Extrusions are 12 thick.
- 15000 points and 30000 faces, by the Info window, with 4 MB of memory.
- The space is 90 units wide each way. The drawing tools show about 60 by 30 of them.

## Times

A pipe flange with four bolt holes, at about the speed of a person, on an ST of 8 MHz:

| Step | Seconds |
|---|---|
| Open the spin tool, grid and snap on | 9 |
| Outline of 6 points, 24 segments, name | 26 |
| One eight-sided bolt | 24 to 27 |
| Everything up to the first cut | 2 min 30 |
| First cut, 288 faces with 28 | over 71 |
| Second cut, 367 faces with 28 | 105 |
| Full-screen picture | about 10 |

At 32 MHz the third and fourth cut took 34 and 40 seconds. The Sphere 3 took 12 seconds with four windows on.

## What looks good

- Spinning: a few clicks at the right, and the left side draws itself. Then a round solid.
- The full-screen pictures, red and blue on black, with "Outlined" and "Edges only".
- Subtract with a cutter in the second colour. The holes come out blue in a red part.
- Stamp, a blue patch on a red face.
- Moving a light, or going from wires to solid.
- An animation of the camera walking round, played in the program's own player.

## What looks dull or goes wrong

- **Joins are slow.** Draw with 12 to 16 segments, use at most two or three cuts, run at 32 MHz, and cut the waiting. The bar and its messages are worth showing once.
- Two solids that cut into each other are drawn wrong before they are joined. Look at them in wires until then.
- With "All lines" every triangle shows, and round things turn nearly black in the small windows.
- Let the cutter stick out at both ends, or a thin skin stays.
- Click points clockwise only.
- Things look small at zoom 200. Go to 300 or more before the full-screen picture.
- The wrong side is dark with only light A. Light B or some ambient light helps.
- In colour the program needs our EmuTOS helper, and the pointer has to go to the corner after each full-screen picture, so that the scripts know where it is.
- Don't click or type while the pointer is an hourglass.
- Save before each join. It has no undo.

## Subjects for a film

Reasons that haven't been used:

1. A new handwheel for a garden valve. Do fingers fit between the rim and the hub, and does the square hole fit the stem? Spin for rim and hub, stretched spokes, Add, one square cut.
2. A knob for a pan lid, to be turned from wood. Is there enough wood left round the hole for the screw? Spin, one cut, and a second cut in half to look inside.
3. A two-part mould for a plaster door stop. Will the piece come out? The door stop is cut from a block, in the second colour.
4. A wall hook of steel for a workshop. Can the screwdriver get to both screws? Extrude, turn, Add, two holes.
5. A bobbin for a sewing machine that has lost its own. How much does it hold, and does it slide on the shaft? Spin with a bore, and small holes in the sides.

The second is the best fit. It has few faces, so the cuts are short, and the half that is cut open answers the question in one picture.
