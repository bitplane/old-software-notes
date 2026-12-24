# ST-CAD: feature table

- Everything is from version 1.63, unregistered.
- Film is how good it looks, from 1 (skip) to 5 (a highlight). That is our opinion.
- Reliable: yes = worked each time. Care = works, with the trap named.
- We tried most features two or three times, some only once.
- The program answers at once on a 32 MHz 68030. Hatching takes a second or so.

## Tried

| Feature | Where | Film | Reliable | Remark |
|---|---|---|---|---|
| Line, polyline, rectangle | toolbox 1 | 3 | yes | they follow the pointer |
| Polygons, three ways | toolbox 1 | 4 | yes | |
| Turned rectangle round a middle line | toolbox 1 | 3 | yes | three sides, on purpose |
| Circles, six ways | toolbox 1 | 4 | yes | the one with the same centre is good for wheels |
| Circle touching two objects | toolbox 1 | 5 | yes | |
| Arcs, four ways | toolbox 1 | 3 | yes | |
| Ellipse, part of an ellipse | toolbox 1 | 4 | yes | can be turned |
| Square to a line, at an angle to it | toolbox 1 | 3 | yes | |
| Offset | toolbox 1 | 4 | yes | |
| Line touching two circles | toolbox 1 | 5 | yes | two clicks |
| Freehand | toolbox 1 | 4 | yes | short lines in a group |
| Construction lines | toolbox 1 | 4 | yes | across the whole window |
| Points in 16 shapes | toolbox 1 | 1 | care | one shape for the whole drawing |
| Text | toolbox 1 | 3 | care | the window keeps old lines. Angle not shown in our setup |
| 16 colours, six line types | toolbox 1 | 3 | care | the lists vanish with a line group |
| Dimensions: level, upright, aligned, turned | toolbox 3 | 5 | yes | the figure appears by itself |
| Radius, diameter, angle | toolbox 3 | 5 | yes | |
| Arrow to a note, surface sign | toolbox 3 | 3 | yes | |
| Dimension ends, place of the figure | toolbox 3 | 2 | yes | |
| Move the figure of a dimension | toolbox 3 | 2 | yes | |
| Trim both, trim one | toolbox 2 | 4 | yes | |
| Round a corner, cut a corner | toolbox 2 | 5 | yes | |
| Cut a piece out | toolbox 2 | 3 | care | by click only |
| Change length, divide, close an arc | toolbox 2 | 2 | yes | |
| Delete, by kind of object | toolbox 2 | 2 | care | click exactly |
| Filled areas, eight strengths | toolbox 4 | 5 | yes | four corners at most |
| Select | `Alt M` | 2 | care | right click to leave. Unselect afterwards |
| Copy, move, turn, scale | `Alt C`, `V`, `W`, `T` | 4 | yes | |
| Copies in a row | `Alt X` | 5 | yes | |
| Copies round a centre | `Alt R` | 5 | care | angle 0 asks for the total |
| Mirror | `Alt S` | 5 | yes | on a line that is already there |
| Stretch | `Alt Z` | 4 | yes | |
| Hatching, single and crossed | `Alt K`, `Alt F` | 5 | yes | the outline is shown alone for a moment |
| Break up a group | `Alt A` | 1 | yes | |
| Undo | Undo key | 2 | yes | 40 objects unregistered, by the settings window |
| Clipboard | Control C, V | 2 | yes | |
| Make and place symbols | `Alt N`, `Alt B` | 5 | yes | preview in the window |
| Layers | `Shift L` | 4 | yes | |
| In front, behind | Extras | 3 | yes | |
| Brightness | Extras | 3 | care | changes every filled area |
| Change layer, colour, line type | `Shift C` | 3 | yes | |
| Object numbers | `Shift O` | 2 | yes | we only looked |
| Measure, point query | Extras | 2 | yes | |
| Zoom | Extras | 3 | yes | |
| Catch end, crossing, centre, middle, quarter, touching point | `e`, `s`, `z`, `m`, `q`, `t` | 4 | yes | only while a point is wanted |
| Sums in the value box | | 2 | yes | |
| Sheet, scale, units, origin | Optionen, Extras | 2 | yes | |
| Templates | save as .PTP | 2 | yes | |
| Import DXF | Datei | 3 | yes | polylines come apart |

## Not tried

- Changing the numbers in the window of `Shift O`.
- Printing and output to IMG or GEM. There was no driver.
- DXF export. It's grey without a key.
- GEM import, and DXF from Technobox CAD.
- Isometric mode, automatic catching, stored points on F1 to F6, values from the last point with R.
- Dimensions on the real NVDI or SpeedoGDOS, and with the program's own fonts.
- The help. It needs ST-Guide, which we didn't install.
- Linked drawings in other programs (OLGA).
- Text in Vektorgrafik. It refused without NVDI 5.
