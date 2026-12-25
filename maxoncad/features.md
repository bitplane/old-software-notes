# MaxonCAD 2.5 demo: feature table

- **The demo can't save.**
- Film is how good it looks, from 1 (skip) to 5 (a highlight). This is our judgement.
- Seconds are at hand speed. "~" is worked out from the number of clicks.
- Works: yes = did its job each time, care = works, and the trap is in the last column, no = the demo refuses.
- Most were tried a few times. It isn't a long test.
- Keys are typed over the drawing. Commands without keys here are in the menus. We used most of the keys. Those for groups, layers, colours, fonts, attributes and files are from the program's `shortcuts` file, and we used the menus instead.

| Feature | Keys | Seconds | Film | Works | Remark |
|---|---|---|---|---|---|
| Line, from its middle | `l1` `l2` | 3 | 3 | yes | |
| Parallel, square to a line | `l3` `l4` | ~5 | 4 | yes | `l5` asks for the line first |
| Tangents | `l6` `l7` `l8` | ~4 | 4 | yes | `l8` for two circles was only started |
| Circle | `k1` `k2` `k3` | 4 | 3 | yes | |
| Circle fitted between others | `k4` `k5` `k6` | | 4 | | not tried, except for the question that `k6` asks |
| Arc | `b1` `b2` `b3` | ~5 | 3 | yes | |
| Ellipse, turned, arc of one | `e1` `e2` `e3` `eb` | ~5 | 4 | yes | |
| Rectangle | `re` `rm` | 3 | 3 | yes | take it apart before rounding |
| N-Eck | `nk` | ~5 | 4 | yes | |
| Polygon, freehand | `py` `fh` | ~6 | 3 | yes | |
| Double line and opening | `dl` `db` | ~6 | 4 | care | type the width of the opening |
| Text | `tl` `tm` `tr` | ~6 | 3 | care | only a menu or a tool ends it |
| Text size, font | `tg` `tf` | ~5 | 2 | yes | two fonts. The font was only looked at |
| Hatching by edges | `sb` `ss` | 13 | 5 | care | edges have to end at the corners |
| Hatching by corners | `sg` `ss` | 13 to 25 | 3 | yes | |
| Hatch pattern | `st` | ~5 | 4 | yes | list with a preview. Only the 45 degree lines were used |
| Dimension | `bv` `bp` | 5 to 12 | 4 | yes | |
| Diameter, radius | `bd` `br` | ~5 | 4 | yes | |
| Angle | `bw` | ~6 | 4 | care | three of its four clicks tried |
| Pointer | `pf` | ~4 | 3 | care | the last click wasn't tried |
| Look of dimensions | `bf` | ~10 | 2 | yes | arrow, slash, dot or none. Window only |
| Measure distance, angle, area | `ms` `mw` `mf` | ~5 | 3 | yes | |
| Points: crossing, centre, side of a circle, middle, square to | `ps` `pz` `pq` `pm` `pl` | 2 | 4 | yes | |
| Typed positions | | 5 | 4 | yes | |
| Grid | `ra` `rg` | 1 | 3 | care | makes picking harder |
| Turned axes | | ~6 | 2 | yes | for the numbers only |
| Zoom, all, larger, smaller | `z` `v` `+` `-` | 3 | 4 | yes | |
| Trim | `t1` `t2` | ~3 | 5 | yes | keeps the clicked end |
| Round, chamfer | `r2` `f2` | 5 | 5 | yes | |
| Select in a window | `sm` | 3 | 4 | yes | |
| Select a chain | `sk` | 3 | 4 | care | takes the wrong way where three lines meet |
| Selection filter | `sf` | ~6 | 4 | yes | kind, width, pattern, colour |
| Delete | | 3 | 2 | care | choose it before selecting |
| Move, turn | | ~5 | 4 | yes | |
| Mirror with a copy | `kf` | 8 | 5 | care | the original stays selected |
| Row of copies, copies round a centre | `mv` `md` | 10 | 5 | yes | |
| Stretch | | ~5 | 4 | yes | |
| Group, ungroup | `gp` `gl` | ~4 | 2 | yes | |
| New attributes | `fa` | ~4 | 3 | | not finished |
| Undo | `u` | 1 | 2 | care | one step |
| Layers | | ~8 | 4 | yes | |
| Symbols | `sy` | ~6 | 4 | yes | list with a preview |
| Own symbols | `sd` | ~12 | 3 | care | can't be saved |
| Count of objects | `si` | 2 | 2 | yes | |
| Open, also DXF | `ld` | ~8 | 3 | yes | |
| Add a drawing | `hl` | | 2 | | window only |
| Print | `dr` | 5 and the wait | 4 | care | needs a driver that prints pictures |
| Save, save as, DXF, save a library, plot | `sp` `sa` `bs` `pt` | | 1 | no | |
| PostScript, IFF/TIFF | `pc` `if` | | 1 | no | nothing happens |
| Standard parts (Normteil) | `no` | | 1 | no | the parts aren't in the demo |

Not tried: Maßstab ändern (window only), Referenzpunkt and the other ways to give a point, splitting, trimming several, scaling, mirroring without a copy, taking symbols apart, Polygon glätten (smoothing), the function keys (window only), the drawing tablet, Bogenmaßlinie, moving to another layer, the icon and backup settings.

## It doesn't have

3D, solid fills and pictures inside a drawing. We found no command list to run and no clipboard. Undo has one step.
