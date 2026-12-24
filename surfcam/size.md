# SURFCAM: how big it is, and how long the film should be

## In short

**One film of about 7 minutes.** One object with a bowl and a handle, from three arcs to a cutter running over it.

It is a very big program. Most of it is for making tool paths, and the demo can't save those. The part for drawing is enough for a film.

## Counts

| Group | Choices | Must | Worth | Leave |
|---|---|---|---|---|
| Lines | 10 | 1 | 2 | 7 |
| Arcs | 8 | 1 | 1 | 6 |
| Splines | 11 | 1 | 2 | 8 |
| Surfaces | 12 | 3 | 4 | 5 |
| Ready-made shapes | 7 | 0 | 1 | 6 |
| Text and dimensions | 10 | 1 | 0 | 9 |
| Edit | 13 | 0 | 1 | 12 |
| Edit surfaces | 10 | 0 | 1 | 9 |
| Display | 9 | 2 | 1 | 6 |
| Transform | 8 | 0 | 2 | 6 |
| Files | 10 | 2 | 1 | 7 |
| Layers | 4 | 1 | 1 | 2 |
| Milling, 3 axis | 9 | 1 | 1 | 7 |
| Analyze | 11 | 0 | 1 | 10 |
| Options | 5 | 1 | 1 | 3 |
| **Together** | **137** | **14** | **20** | **103** |

**Must be shown:** typing a place, drawing in a turned plane, arcs, a curve through points, a surface through sections, one along a curve, trimming or rounding, smooth shading, one dimension, save, and the cutter.

## Times

The practice scoop, worked by a script with short waits, without talking:

| Step | Seconds |
|---|---|
| New, view, plane, colour | 9 |
| First arc | 6 |
| Two more arcs | 14 |
| Surface through them | 7 |
| Save | 4 |
| The handle's path | 19 |
| Three circles | 15 |
| Sweep | 15 |
| Append the bowl | 9 |
| Shade, with its options | 12 |
| **Together** | **108** |

A hand would be slower. The rest is my estimate: about 2 minutes more for hand speed, 1 to explain planes and sections, 1 for a trim or a rounding, 40 seconds for the cutter, and 45 for an opening and an ending. That makes about 7 minutes, give or take one.

## For filming

- Set these before recording, as they last until the program is closed: shading on Full and Smooth, Points on Interpolate, picking on Single, NC mode on 3 axis. Restarting the program resets them.
- Set "Tool animation wait" to about 9 to see the cutter. Choose a big ball cutter, such as number 6 or 8, so that it shows.
- The cutter goes on the arrow's side. Check that it is the inside of a bowl before filming. Edit > Surfaces > Side or Arrow should turn it *(not tried)*.
- The background is black and the menus are plain. Shaded parts look best. Yellow, cyan, red and green read well, and dark blue doesn't.
- Shading takes only a second or two.
- Clicks have to be exact. Sections seen from the side are thin lines, and that makes them easy to hit away from the path.
- Type places with `K`. It is quick and shows the numbers.
- Say early that the demo's files only open in the demo.
- Nothing can be exported, so the film's part can't become an oldcad drawing. Its picture can, through the clipboard.

## Subjects

Each has a reason for the drawing. The package's own samples were avoided: teapot, bottle, tap, hip joint, phone, fork, spoon, dish, blade, valve, bulkhead.

1. **A feed scoop.** The old one is worn through, and a workshop wants a wooden former to beat a new bowl over. The practice piece is this. Safest: every step was tried.
2. **A tractor seat.** The pressed steel seat has rusted out, and a new one is to be pressed. A hollow surface from curved edges, trimmed to its outline, with drain holes. Shows trimming best. The steps were tried one by one, not together.
3. **A ship's ventilator cowl.** The copper one is dented flat, and a former is needed for a new one. A pipe that turns forward and opens into a wide mouth, by circles that grow along a curve. The best looking *(shape not tried; the handle is the same command)*.
4. **A grip for a crutch.** It has to fit one hand, so it is milled from a block of wood. A path and five or six ellipses. Small, simple, and the cutter makes sense.
5. **A mould for soap.** The shop's old mould is cracked. A shallow oval hollow in a flat block, with a rounding all round. Shows trim, rounding and cutter on one part *(rounding on a curved edge not tried)*.

I would take the first, or the third if somebody tries it out before.
