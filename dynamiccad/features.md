# Commands and observations

## Menus

| Menu | Items observed |
| --- | --- |
| File | New, In, Out, Clear, Auto, Net, Save Sys, Quit |
| Parameters | Window Size Percent, Position, Level, Unit Size, Grid Set, Set Line Snap, Alpha Size, Set Lettering, Partial Elements Select, Off Screen Arc–Pseudo Display |
| Plot | Plot Drawing, Print Drawing, Plotter Setup, Printer Setup, Save Screen |

Hold the right mouse button and release over a command. **Clear** has one active choice at a time. **All** cleared the displayed geometry. After **Out**, previous geometry may still be displayed as old geometry. A new drawing saved after an earlier drawing showed both on screen and saved only the new line in the test.

**Grid Set** offers every grid through every 128th grid in powers of two. The initial view showed 33%, row 1, column 0 and every second grid. **Set Line Snap** can constrain to horizontal and vertical. **Level** exposes draw, search and entry settings. Changing the entry level to 2 produced red text and arc on the tested screen, and changed the file's `V` record.

## Keyboard and toolbox

- Tried line entry with `E L`, four-unit dash with `E D`, and line string with `E T`. Place the cursor at the intended start of a string before selecting it. Left clicks continue the chain.
- Tried horizontal alpha entry with `E A`. The current pointer becomes the letter anchor. Return finishes the text.
- Tried arcs using `E R`. Follow the center prompt and use `R` at the center. The saved examples include an arc and a full circle. The sequence is modal, and extra presses can start another arc.
- Tried `V`, a number and Return for entry level, `X` to leave drawing operations, `N` for repaint, and the top-level `?` prompt.
- The toolbox has entry, line, alpha, symbol, pseudo, arc, repeated item, group, grid, measure, zoom, redraw and turn-off controls.
- The supplied help also lists horizontal and vertical lettering justifications, two-unit dashes, 45-degree lines, line strings with quarter circles, and doglegs. The supplied drawings show dimensions and pattern placement. The isometric sample opened and displayed three colored planes with circular features. These outlines of capability come from the help and samples. The follow-up below verifies pattern authoring, dimension entry and hatch creation.

## Follow-up tests

- The horizontal dimension sequence is main-prompt `L F H`. Position, then `C` to center and `C` to compute. Use `X` and repaint. The result has separate geometry and lettering.
- Group cross-hatching uses two `G` corners, then `F`, spacing, diagonal direction and a line-weight key. The original entered bounds and the resulting hatch lines are recorded in the fixture inventory.
- An `EG` two-character symbol can serve as the reference for `G G S P`. This created a new named pseudo, stored within the DRW, which could be placed and repeated.
- Three packed plane levels were entered in a new drawing. Enabling Isometric Presentation, setting entry level 1 and clearing the display/search lists showed the three projections together.
- The electrical fixture pair contains the same two resistor pseudos and a wire whose endpoint changes by one snap interval. Native Net List for Auto output was empty in both cases. Selecting the supplied Auto net list reached the schematic router. Physical print and plot output were inspected through their dialogs.
