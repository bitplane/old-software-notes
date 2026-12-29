# TVG 4.50 (*.t4g), as seen in our files

Plain text, Windows-1252, CRLF. First line `Malz++Kassner TVG 4.50;`. Then sections `=NAME=;` ... `=END=;`, ending with `=EXIT=;`:
DRAWING (title, subject, author, created, change author, changed, ...), DEFAULT, PAGE (`1,1,210,297`), COLOR (named colours), HATCH, SYSTEM (scales; holds the origin -105,-148.5), PEN, LINE (dash patterns), LAYER, WINDOW, OBJECT.
Fields are separated by commas; an empty field is 0. Colours are `r/g/b` in 0..1, empty = 0 (`1//` red, `/.502/` green). Records end with `;`. (TommySoftware TVG 4.00 is the older form: the program's own system\*.t4g files have that header.)

## OBJECT
    |OBJ Line|
    ,,,,,//,//,,,8704,1,;          attributes: field 6 output colour, 7 screen colour, 8 width mm, 10 (8704) unknown, 11 layer, 12 class
    ,1,3,1,-84.52,-49.26;          point: ,kind,3,1,x,y   (mm, from the middle of an A4 upright sheet: add 105 and 148.5)
    ,999,,;                        end of points
    |END|
    ,999;                          end of object list
Types seen (class field): Line (empty), Surface (13: rectangle, regular polygon), Circle (5), CircArc (6), Spline (11), Ellipse (15), StdText (35).
Point kinds: 1 start, 2 next vertex, 3 centre, 4 point on the radius (start of circle), 5 arc angle points (two: start, end; on the circle), 6 ellipse axis ends (two). CircArc has a further `,101,2,1,1;` (probably direction/mode).
Text: attributes `,,2,,1,//,//,,,8704,4,35;` (layer 4 = Texte), then `,110,8,8000,"Test 123";`, `,235,,,1,,400,"Tahoma", 2,...` (font, weight 400), then size (`5,, ,5`) and position, `,4,1,;`. Layers are numbered as in the LAYER section (1 Zeichnung, 3 Bemaßungen, 4 Texte).
Dimension (15-dimension.t4g) is not decoded.
`tools/t4g.py` reads types, colours, width, layer and points.

## Added by the second explore stage
- A Fläche with an arc (19-area.t4g) is `|OBJ Surface|` with point lines `,kind,3,1,x,y;` of kind 1 (start), 2 (line end), 9 (arc end), followed by a line `,102,2,2,-1,.8333333333333;` that carries the arc's shape (meaning of the two numbers not worked out). `t4g.py` does not print that line.
- Hatches (16-18) are stored as Surface objects with their lines as point pairs (kind 1, kind 2), not as a pattern reference alone.
- WMF export: the optional "placeable header" adds 22 bytes.

## Layers and blocks (finish stage)
- LAYER section: first line `14,,4;` (number of layers, ?, current layer), then per layer `"name",number,` and two attribute lines (screen, output). Sub-layers are written `Dokumentation\\Texte`.
- A block instance in OBJECT is `|INS|`: attribute line (`,1,64,...,5,"*",`), `"name",`, `a,b,` , `c,d,` (2x2 matrix, x' = a*x + b*y, y' = c*x + d*y), then `x,y;` of the insertion point, `,999,,;`. There is no |END| per instance. A 90 degree anticlockwise turn is stored as `0,1,` / `-1,0` (so rows may be the transposed form; with a symmetric block check direction with another rotation).
- Block definitions are in a section `=BLOCK=;` written AFTER `=EXIT=;`: `|BLK|`, a header line with the name, a bounding-box line (1e+300 when unset), then ordinary |OBJ ...| records with coordinates relative to the insertion point.
