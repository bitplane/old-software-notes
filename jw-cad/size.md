# Jw_cad 2.22B for DOS: how big it is, and how long a film should be

**A short film of 4 to 5 minutes would work, if every command is said in English and named on the screen by its key.** It isn't needed to show what the program is, though. The guide with its table and the test data already cover it.

## Counts

- 30 commands in two columns, all visible at once.
- About 100 choices one level down, in the message bar (a rough count). The program's own list of everything is longer.
- 256 layers in 16 groups, 6 pens, 9 line types, 10 text sizes.

| Must show | Worth showing | Leave out |
|---|---|---|
| left and right click, grid | parallel line, copy, mirror | printers, plotters |
| centre lines and double lines | hatch with a hole | elevations with depth |
| joining walls with one box | figures | point times for shadows |
| a door from the chart | second scale on the sheet | tidying commands |
| dimension chain, text | shadow for each hour | |
| heights and the turning view | | |

## Times

The garden shed, `drawings/plan.jwc`, at normal hand speed:

| Part | Seconds |
|---|---|
| Sheet, scale, centre lines | 27 |
| Five double walls | 46 |
| Six junctions | 15 |
| Four openings | 60 |
| Door and three windows by hand | 33 |
| Three dimensions | 23 |
| Three texts | 15 |

That's 3 minutes 40 seconds without mistakes, and about 60 steps. Picking a door from the chart took 10 seconds, and would replace most of the last openings.

**What went wrong:**

- Free clicks for the ends of the openings were 0.5 to 1 mm off. Snapping to the cut ends put them right.
- At the whole sheet, a click between lines 1.5 mm apart took the wrong one twice. After zooming in, it worked.
- A snap with nothing near was ignored, and the words typed next ran as commands.

## The menus and an English film

Honestly: it can work, but has a cost.

- For it: the commands are single keys, and the picture explains itself. Walls joining, shadows and turning views need no words. "Press Shift-W" is as clear as with an English menu.
- Against it: the viewer can't read along. Every step needs its key said, or shown as a caption, and our films have no captions so far. The message bar, which is half of the program, stays unreadable.
- So keep it to 12 to 15 commands, and show the two click kinds first.

## What looks good

- Walls that cut and join themselves.
- The chart of doors, and a door that lands in the wall.
- Shadows fanning out for every hour. This is the most striking picture that it makes.
- The plan rising into a wire house that turns.
- Bright pens on black, and a tidy screen.

## What looks poor

- 640x480 with small text. Zoom in, or use sizes 7 to 10.
- Blue on black is dark.
- Lines that were picked stay red for a while.

## Ideas for subjects

None uses a reason that a film already has. In each one the drawing is needed for a decision or for work.

1. **A new wall beside a vegetable bed.** Somebody wants to build a high shed, and has to know how many hours of winter sun the bed next to it loses. Uses the plan, heights, hourly shadows and equal-time curves. Nothing else that we have can do this, so it's the best fit.
2. **A timber stair in a tight stairwell.** A joiner has to cut the steps, and the rise has to come out even. Uses equal division, copies, dimension chains, and a detail of one step at a larger scale on the same sheet.
3. **A public washroom with a wide door for a wheelchair.** It has to be shown that the turning circle fits. Uses walls, the door chart, circles, dimensions.
4. **A tiled bath-house floor.** The tiler has to know where to start so that no thin strips are left at the walls. Uses hatching with bricks or squares, a base point, holes, areas.
5. **A split-level kiosk.** The owner has to choose between two roof heights before the frame is ordered. Uses heights on layers and the turning view.
