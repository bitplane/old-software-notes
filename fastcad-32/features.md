# FastCAD 32 demo 5.16: feature table

- Seconds: a plain number was measured at the speed of a hand, ~ is an estimate from its steps.
- Film is how good it looks, from 1 (skip) to 5 (a highlight).
- Works: yes, care = with the trap named, fails = didn't work here, untried = seen in a menu or the help only.

| Feature | Command | Seconds | Film | Works | Remark |
|---|---|---|---|---|---|
| Points by typing | `4,2`, `@3,1`, `<90,2`, `~90,1` | 2 | 3 | yes | |
| End, middle, centre, crossing, nearest | `EPT` `MID` `CEN` `INT` `ON` | 2 | 3 | care | pick well along the line. Perpendicular, tangent, bearing and others: untried |
| Line, path, polygon, box | `LINE` `PATH` `POLY` `BOX` | 3 | 3 | yes | |
| Double line | `DBLN` | ~5 | 3 | yes | |
| Regular polygon | `RPOLY` | ~4 | 3 | yes | |
| Line on two circles | `TANGENT` | 2.7 | 5 | yes | |
| Circles | `CIRR` `CIRP` `CIR3` `CIR2` | 2 | 3 | yes | tangent circles, `CIRTAN2` and `CIRTAN3`: untried |
| Arcs | `ARCS` `ARC3` `ARCB` | 3 | 3 | yes | wedge: untried |
| Ellipse and its arcs | `ELIPP` `ELIPA` | ~5 | 3 | yes | |
| Curves, 3 kinds | `SPLINE` `PSPLINE` `BEZ` | ~5 | 4 | yes | |
| Arrows on lines | `LINEA` `LINEDA` `PATHA` | 3 | 3 | yes | |
| Rounded and cut corners | `TFIL` `TCHAM` `FIL` | ~4 | 4 | yes | |
| Parallel copy | `OFFSET` | ~4 | 3 | care | a curve's copy is a path of short lines |
| Break, trim | `BREAK` `TRIM` | 4.5 | 4 | yes | |
| Move, turn, scale, mirror, stretch | same names | ~4 | 4 | yes | |
| Copies | `COPY`, `REPEAT`, `CARY` | ~7 | 5 | yes | in rows, and round a centre |
| Front and back | `FRONT` `BACK` | ~3 | 3 | yes | changes the order in the file |
| Corner by corner | `PEDIT`, `INSNODE`, `DELNODE` | | 3 | untried | |
| Change the numbers of a thing | `EDIT` | ~6 | 3 | yes | |
| Solid fill, one shape with holes | `MPOLY2` | 7.7 | 5 | care | leaks when ends don't meet |
| Own hatch, dots | fill field | ~25 | 4 | care | set every field. Up to four sets of lines |
| Picture, symbol as a fill | fill field | ~20 | 4 | care | the picture stays outside the drawing |
| Line widths | `LWIDTH` | 2 | 3 | care | hollow without a solid fill |
| Own line style | `LSTYLEDLG` | ~25 | 2 | yes | |
| Colours | click one, `COLOR` | 1.5 | 4 | yes | 256 |
| Layers | `LAYERDLG`, `HIDE`, `FREEZE` | ~8 | 2 | yes | |
| Text | `TEXT` `TEXTM` | 4 | 3 | yes | in Windows fonts, turned, wide, several lines |
| Dimensions | `DIMH` `DIMV` `DIMP` `DIMA` `DIMR` `DIMD` `DIMO` `DIMB` | 7.1 | 4 | yes | click the place of the line, don't type it |
| Dimension that follows | `STRETCH` | ~6 | 5 | yes | with both in the window |
| Fixed number, tolerance, added text | `EDIT` | ~10 | 2 | yes | |
| Groups | `GROUP` `UNGROUP` | 2 | 2 | yes | groups in groups too |
| Symbols | `DEFSYM` `SYMBOL` | 7.2 | 4 | yes | turned, stretched, mirrored, in each other |
| Blanks in symbols, and the list | `ATTRIBM` `EXTRACT` | 2.4 | 5 | yes | |
| Parts of other drawings | `PARTM` | ~5 | 3 | yes | brings its symbols along |
| 3D lines | `LINE3` `PATH3` `POLY3` | | 1 | fails | stored, but never shown |
| Zoom, views | `ZWIN` `ZEXT`, `VSET` `SVNAME` | 2 | 2 | yes | |
| Box that runs a command | `ACTION` | ~6 | 2 | yes | |
| Notes | `NOTES` | ~10 | 1 | yes | |
| Length and area | `DISTANCE` `AREA` and others | | 3 | untried | |
| Counts and numbers of things | `LIST` | 3 | 1 | yes | `COUNT`: untried |
| Units | `UNITM` | ~3 | 1 | yes | |
| Save as DXF and DWG | `SAVEASM` | ~4 | 1 | care | seven versions. Loses hatches and widths |
| Save as a picture | `.EMF` | ~4 | 1 | yes | BMP didn't save |
| Lists of commands | `SCRIPTM` | 3 | 2 | yes | macros: untried |
| Print, print assemblies | File, Assembly | | 1 | untried | no printer here |
| Undo | `UNDO` | 1 | 2 | yes | the last command only |
