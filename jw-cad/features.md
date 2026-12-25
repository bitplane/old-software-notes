# Jw_cad 2.22B for DOS: features

"Yes" means that we did it. "Seen" means that we opened its menu. "Read" is from its help.

| Area | What it has | Tried |
|---|---|---|
| Sheet | A0 to A4, and larger ones up to 100 m | A1, A3, A4 |
| Scale | one for each of 16 groups, 100:1 to 1:30,000 by its manual | yes, 0.5 to 200 |
| Layers | 16 groups of 16, with names. Shown, for looking only, or hidden | yes |
| Pens, types | 6 pens, 8 types and a helper line. 8 more with `-L` | yes |
| Snapping | right button: ends, crossings, points, grid | yes |
| Typed input | lengths, sizes, angles, x,y from the corner, distances for moves | yes |
| Lines | free, level, parallel, square to, double, middle, touching circles | most |
| Round | circle, ellipse, arcs in four ways | yes |
| Polygon | equal sides, by typed corners, by two distances, from a file | first two |
| Curves | sine, parabola, spline, Bézier, freehand, arcs in a row, rounded line | yes |
| Hatch | single, double, triple, bricks, squares or circles or a figure, holes | yes, but no circles or figures |
| Fill | only when printed, by a layer's name, with `-L` | yes, in a plot |
| Text | 10 sizes and a free one, any angle, vertical, raised and lowered letters, text files | yes |
| Dimensions | level, upright, sloping, chains, radius, angle, arrows or dots, value changes | most |
| Editing | move, copy, mirror, turn, scale, stretch, join, cut, chamfer, change type | most |
| Walls | double lines, joined and cut by one box | yes |
| Doors, windows | plans, sections and fronts from its own data, any width | plan |
| Figures | own symbols in folders, placed with scale and angle | yes |
| Measuring | distance, angle, area, position, a small table calculator | distance, area |
| Shadows | every hour or half hour, one time, equal-time curves, time at a point | hourly, half-hourly, equal-time, latitude 25 to 46, midwinter, equinox and midsummer, a pitched roof |
| 2.5D | perspective, bird's-eye and isometric view from heights in the plan | yes |
| Files | JWC, DXF both ways, plot to file, add a drawing to another | yes |
| Printing | NM, PC-PR and ESC/P printers, plotters by a settings file | HP-GL to a file |
| Undo | one step at a time with Esc. Not after erasing an area | yes |
| Other | calculator, overview, last 20 files, help in Japanese | yes |

## Good

- One key and a few clicks for each step, and the bar always says what comes next.
- Right click for exact, left click for free. No mode to switch.
- Walls that clean themselves up, and doors from a chart.
- Several scales on one sheet.
- A plan with heights gives shadows and views, with nothing drawn twice.

## Poor

- Japanese only.
- Nothing is linked: dimensions, hatches, curves and figures are loose lines.
- Views show all lines, also the hidden ones.
- Esc to undo surprises anybody who expects it to cancel.
- Erasing an area is final.
- At 640x480, small text shows only as frames on a whole sheet.
