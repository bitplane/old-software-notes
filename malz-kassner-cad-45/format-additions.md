# TVG 4.50: additions from the pairs in testdata/fine (29 December 2026)

Text format, so positions are given as comma-separated field numbers (from 1), not byte offsets. Coordinates: mm from the sheet's middle.

## Object attribute line `,,,,,OUT,SCREEN,WIDTH,STYLE,8704,LAYER,CLASS;`
| Field | Meaning | Settled by |
|---|---|---|
| 6 | output colour r/g/b (`//` black, `/1/` green) | outgreen |
| 7 | screen colour | scrgreen |
| 8 | width mm (`.5`) | width05 |
| 9 | line style = number in the LINE section, empty = solid (2 "Strichlinie schmal", 4 "Strichpunktlinie schmal") | lstyle5, lstyle7 |
| 11 | layer number | layer1, layer7 |
| 12 | class: empty Line, 5 Circle, 6 CircArc, 7 CircSec, 8 CircSegm, 12 Curve (both Kurve and Linienzug), 13 Surface, 15 Ellipse, 16 ElliArc, 25 DimDist, 26 DimRad, 27 DimDia, 28 DimAngle, 35 StdText, 41 Mark | |
Field 10 (8704) was the same in every object.

## LINE section
Count, then per style `"name",number,` and `n,,dash,gap[,...];` with lengths in 1/1000 mm (n = 1 dashed/dotted, 2 dash-dot, 3 dash-two-dot).

## LAYER first line `14,,N;`
N is the current layer (1 by default, 3 in layer1, 4 in layer7).

## DRAWING section, one string a line
title, subject, author, created, change author, changed, comment (title.t4g).

## Arcs: `,101,2,1,DIR;`
DIR 1 = anticlockwise from the first kind-5 point to the second, -1 = clockwise (arcccw/arccw have identical points). Also after CircSec, CircSegm, ElliArc.

## Arc inside a Surface: `,9,3,1,x,y;` (end point) then `,102,2,2,DIR,H;`
DIR as above. H = signed distance of the centre from the middle of the chord, divided by the chord length; positive = centre to the left going from start to end; empty = 0.
surfsemi: `1,` (half circle). surfflat: `1,.2666666666667` (centre (100, 73.33), 26.67 below a 100 mm chord). The earlier 19-area `-1,.8333` fits: clockwise, more than half a circle.

## Ellipse
`3` centre, two `6` points = ends of the two half-axes (perpendicular in ellrot: (76,182), (76,132) about (100,150)). ElliArc adds two `5` points and `101`.

## Turning: block instances and text
The two rows are the images of the local x and y axes: X = px + x*m11 + y*m21, Y = py + x*m12 + y*m22. 30 degrees anticlockwise is `.866,.5,` / `-.5,.866,` (checked against the picture of blkrot30). Empty rows 1,0 / 0,1 are written `1,,` / `,1,`.
Text: the same matrix times the height: unturned `5,, ,5`; 90 degrees `1.48e-012,5,` / `-5,1.48e-012,`.

## StdText
`,110,8,8000,"TEXT1¶ZEILE2";` lines are joined with `¶` (byte 0xB6).
`,235,,,1,A,400,"font",`: A = 2 underlined, empty not (textrot/textul).
Line after the position `,4,1,H;`: H = 2 right aligned, empty left (textul/textrght).

## Dimensions (DimDist, DimRad, DimDia, DimAngle)
- DimDist points: kinds 1, 2 = measured ends; then five points with an empty kind: the second end again, the dimension line's place moved to the middle (dim120 (100,120), dim130 (100,130)), an empty one, and that place twice more.
- DimRad, DimDia: kind 3 centre, kind 4 point on the circle, then four empty-kind points from the placing clicks.
- DimAngle: kinds 1,2 (first side), 1,2 (second side), then the place three times.
- Then five `,110,8,W,"..."` pieces (W 250, or -250 for the number): prefix (`R `, `Ø`), the number (`100`, `84,85`, `90`), unit (`°` for angles), two empty.
- Then font `,225,,,1,,400,"Arial",`, the text's attribute line, size `5,3.5,`, `,4,1,` and a line of parameters (`2,1,1,1,,1,2,1,2,1,1,1,,,2,10,,1;`, differs by dimension type; not decoded).

## Markers
`|OBJ Mark|`, one point of kind 10, layer 6.

## Reader
notes/tools/t4g.py reads all 38 files without error. It prints types, attributes and points, not the 101/102 lines or the line style, and shows an empty dimension point as (105, 148.5). All points agree with what was typed.

Open: field 10 (8704), the dimension parameter line, what the three entry points of Ellipse > Gedreht mean.
