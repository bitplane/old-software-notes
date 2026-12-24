# VariCAD 9.0-2.3 trial: feature table

- Seconds is at the pace of our scripts, on a busy machine. A plain number was measured, ~ is an estimate from its steps.
- Film is how good it looks, from 1 (skip) to 5 (a highlight).
- Works: yes, care = with the trap named, fails = didn't work under Wine, untried = we saw it in a menu or the help and didn't use it.

| Feature | Command | Seconds | Film | Works | Remark |
|---|---|---|---|---|---|
| Box | `prs` | 8 | 3 | yes | type z, x, y |
| Cylinder | `cyl` | 10 | 3 | yes | lies along X |
| Cone, pyramid, pipe, cone pipe | `con` `tpy` `pip` `cpi` | ~9 | 2 | yes | |
| Pipe bend, solid bend | `pel` `elw` | ~9 | 3 | yes | |
| Turn an outline | `rso` | 25 with drawing it | 5 | yes | open outline: its ends are the axis. Closed: give two points |
| Turn part of the way | `rsop` | ~20 | 4 | yes | |
| Pull an outline up | `eso` | ~20 | 5 | yes | with holes in it |
| Square to circle | `prc` | ~20 | 4 | yes | asks for two outlines and two points |
| Spring | `hlx` | ~15 | 5 | yes | |
| Coil, similar outlines | `prr` `pyr` | | 3 | untried | we opened the window of `pyr` |
| Hole with chamfer or recess | `hol` | 14 | 5 | care | starts in the direction of the last solid |
| Mill, groove | `mil` `grv` | ~10 | 4 | yes | |
| Rounded and bevelled edge | `rn3` `ch3` | 9 | 5 | care | one run of edges at a time. Leaves a small notch at a cylinder |
| Join | `add` | 7 | 3 | care | pick a point where only one solid has a line |
| Cut, and cut but keep the cutter | `cut` `cuts` | 7 | 5 | yes | the cutter first |
| Move, turn, copy | `stc` | 10 | 4 | yes | linked copy with `*` |
| Colour of a solid | `cs3` | 8 | 3 | yes | colour first, then the solid |
| Mirror, scale | `mirr3` `rsso` | | 3 | untried | |
| Change a solid's sizes or outline | `mso` | 8 for a size, 50 for an outline | 5 | yes | also inside a joined and bored solid. Drops rounded edges of that piece |
| Undo | `und` | 2 | 1 | yes | solids too |
| Smoothness of round shapes | `3dc` | | 2 | untried | window seen |
| Smooth rendering | `srd` | 3 | 3 | yes | adds perspective |
| Section | `sec` | ~35 | 5 | care | needs a box as a tool |
| Volume and centre of gravity | `vol` | 7 | 4 | yes | our sums agree |
| Mass, surface, moment of inertia | `vol` `sar` `min` | | 2 | untried | |
| Do parts collide | `asch` | | 4 | untried | |
| View to the flat side | `32e` | 11 a view | 5 | yes | also keeps a list for updates |
| Update the views | `32en` | 8 | 4 | care | outlines only, not hatching or dimensions |
| Turn the view with the mouse | Ctrl+Shift+drag | 3 | 5 | yes | |
| Hatch a section by one click | `hse` | 4 | 5 | yes | |
| Unfold sheet metal | `sde` | ~12 | 5 | yes | zero marks and numbered pointers come with it |
| Bolts, nuts, washers, pins, rings, steel profiles | `@din_scr` and so on | ~10 | 5 | yes | we used one bolt and one nut |
| SKF bearings | `@skf` | ~12 | 5 | yes | gives the load too |
| Spur gears | `fdc` | ~15 | 3 | care | sizes and a flat half section, no teeth |
| Springs, bolts, belts, chains, shafts: sums | `csp` `bcc` `vbe` `rlc` `ben` | | 2 | untried | |
| Line, rectangle, circle, arc, point | `lin` `rect` `ccr` `acr` `poi` | ~4 each | 2 | yes | type positions with `k` |
| Ellipse, polygon, spline, arrow | `ell` `pol` `spl` `arr` | ~8 | 3 | yes | spline from 4 points on |
| Dimensions, 7 kinds | `hdi` `vdi` `sdi` `ddi` `rdi` `adi` `hsd` | 6 | 4 | yes | tolerances in a small window |
| Hatching, plain, crossed, pattern | `ahb` `aph` | 9 | 4 | yes | finds the edge itself |
| Text, note | `tex` `note` | 5 | 2 | yes | |
| Colours, line types, layers | `mpe` `mlt` `lay` | 5 | 2 | care | new lines go to a layer of the program's choice |
| Inches | `chu` | 3 | 1 | care | the flat side's zoom doesn't follow |
| Weld, finish and tolerance signs, sheet border, parts list | `wsy` `fsy` `tsy` `bor` `bom` | | 3 | untried | |
| Printing | `prn` | | 2 | untried | no printer in the box |
| Save, open | `dsv` `dop` | 6 | 1 | yes | |
| Export DXF, DWG, IGES, STEP | `sva` | 7 | 1 | care | a second Save As crashes under Wine |
| Convert many files | `fco` | | 1 | fails | no list of files under Wine |
