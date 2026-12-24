# PV Elite demo: feature table

- Film is how good it looks, from 1 (skip) to 5 (a highlight).
- Reliable: yes = worked every time; care = works, with the trap named; missing = its program isn't in the demo.
- Most things were used many times, on about 30 test vessels. Reports, prints and units were used two or three times.

## Building

| Feature | Where | Film | Reliable | Remark |
|---|---|---|---|---|
| Adding parts by picture buttons | Build | 5 | yes | each part appears at once, and the vessel rescales |
| Starting values | Build, first part | 2 | yes | diameter, length, wall, material |
| Standing or lying | Build, `Flip` after the first part | 4 | care | only while there's one part |
| Turning a head round | `Flip` | 4 | yes | the last head always needs it |
| Shell | | 3 | yes | |
| Elliptical, torispherical, half-round heads | | 3 | yes | the shapes differ visibly |
| Cone | | 4 | care | the first guess widens; type the far diameter, then Update |
| Knuckles on a cone | Define, `Y` | 2 | care | Cancel leaves the Y |
| Flat head, flange | | 3 | yes | |
| Skirt with base ring | | 4 | yes | |
| Top ring and gussets | Define, `Y` | 2 | yes | |
| Insert a part | Define | 3 | care | needs a node number typed first |
| Delete a part | Define | 2 | yes | asks, then explains the new numbers |
| Share | Define | 2 | yes | not diameters |
| Material | `Mat` | 3 | yes | seven groups, long lists, a page of data for each |

## Details

| Detail | Film | Reliable | Drawn as |
|---|---|---|---|
| Nozzle | 5 | care | pipe with a flange, left, right or as rings in front. Other angles snap |
| Nozzle on a head | 4 | yes | takes an offset in inches from the middle |
| Saddle | 5 | yes | foot with its wear plate. Lying only |
| Legs | 4 | yes | with their real width and length |
| Lugs | 3 | yes | boxes at the sides |
| Platform | 5 | yes | with a railing |
| Stiffening ring | 3 | yes | |
| Trays | 4 | yes | lines across |
| Packing | 3 | yes | crossed box |
| Liquid | 3 | yes | dashed red line |
| Insulation | 4 | yes | brown band outside |
| Lining | 3 | yes | magenta band inside |
| Weight, forces | 2 | care | a symbol. No negative forces |
| Right click on a detail | 3 | yes | opens its form |

## Looking, calculating, output

| Feature | Film | Reliable | Remark |
|---|---|---|---|
| Ruler beside the picture | 4 | yes | follows every change |
| Zoom, Whole | 3 | yes | the part and its neighbours, with joint numbers |
| Units: English, MM, SI | 3 | yes | fields and ruler change, the file doesn't |
| Analyze | 4 | yes | text screens, about 17 steps, half a minute without stops |
| Error Check Only | 2 | yes | |
| Reports to screen or text file | 3 | yes | |
| Reports to a printer | 2 | yes | plain text |
| Print Graphics | 3 | yes | Epson dots |
| Print Screen | 1 | yes | the whole screen, in black. Worked from a fresh start |
| Graphics to PCX, screen to PCX | 2 | yes | puts the pointer back in the middle afterwards |
| Design change boxes | 1 | not tested | can be ticked. The notes say that they do nothing in the demo |
| Heading and title page | 2 | yes | |
| Wind and earthquake values | 1 | yes | |
| Configuration | 1 | yes | text menus: graphics, printer, colours |
| System Check, Make Unit File, Edit Material | 1 | missing | |

## Not tried

- File, Delete and Dos Shell, and changing settings in Configuration.
- User Defined material, and wind values typed by height.
- The help pages beyond a look at the lists of keys.
- Other printers than the Epson.
- EGA and Hercules screens.
- Working without a mouse. Alt with the underlined letters worked in the forms, and the whole program wasn't tried that way.
