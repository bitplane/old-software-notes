# ESCAD A.63 .MOD format (plain text, CR LF, Atari character set)

    USERDEF  A.63
    DATE dd.mm.yyyy, TIME hh:mm:ss
    1,1,12,1,900,2,2.5,0,1,1,1        settings, loaded with the drawing
    ENDDEF
    one line per element

Settings: seen to mean 1 = line colour, 2 = line style, 3 = construction line length (SETA LEN), 5 = screen saver
seconds (SETA SCR), 7 = text size (SETA SIZE). Fields 1 and 2 are 0,0 when nothing is visible. Others unknown.

Elements, comma separated: `flag,type,...`. Flag was always 0.

| type | element | fields after type |
|---|---|---|
| 1 | slanted line (LINE, TG1K, TG2K), or help line (WINK) | x1,y1,x2,y2,colour,style,0,0,0 (length = 2 x SETA LEN, style 3) |
| 2 | circle or arc | startx,starty,endx,endy,colour,style,cx,cy,radius (circle: start = end = (cx+r, cy)) |
| 3 | horizontal or vertical line | x1,y1,x2,y2,colour,style, then three leftovers (ignore) |
| 4 | point | 0,0,0,0,colour,style,x,y,leftover |
| 8 | fill (FILL) | x,y (seed point),0,0,colour,style,0,0,0 |
| 9 | text | x,y,angle (0 or 90),size,colour,style,?,0,leftover,text |

Units are millimetres, **y grows downwards** (the status line shows y upwards). Arcs run from start to end
anticlockwise as seen on screen (one BRAK of a circle at its top gave start (r,0) -> end near (0,-r), and the rest).
Coordinates carry rounding noise (10.00002). Dimensions are not an element of their own: DIMH/DIMV write an
ordinary line plus an ordinary text with the value.
Styles: 1 Solid, 2 Dashed, 3 Pointed, 4 Centerline. Colour 1 = black; 0 = invisible on the mono screen.

Type 1 also came out of one ROTA-PIC of a solid line (testdata/ROTTYPE1.MOD: style 1), so read it as a straight
element, not only as a help line. An OFFS help line is type 3 with style 3.

Reader: tools/readmod.py. Seen: types 1,2,3,4,9. Type 8 = FILL (works unregistered; testdata/FILLSQ.MOD). Types 5-7 never seen. LINE stored every horizontal or vertical line as type 3 and every slanted one as type 1; TRIM keeps the type, so a type 3 line can be slanted after a bad trim.

## .APT (export for a Makino wire-EDM machine)
Text, one block per line ending in `;`: `G0G90X0.000Y0.000M6;`, `M17;`, `G90G42G44G50D0T0;`, `G1X..Y..D#1T0;`,
..., end lines, `M2;`, `%;`, `;`. Here y grows **upwards** (the drawing's y with the sign changed).
