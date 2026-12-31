# RiscCAD 8.01 drawing file (&020)

Worked out from our own files, 29 to 31 December 2026, and checked on the 481 drawings and symbols that come with the program (46 of them in the older form).
Reader: `tools/riscad.py`. `tools/fine/cmpdxf.py` checks it against the DXF that !RiscDXF writes from the same drawing.

Little-endian 32-bit words; lengths in micrometres on the paper, origin bottom left, y up. "Colour" is a RISC OS desktop colour, 0 to 15.

## Three kinds of file, all of type &020

| starts with | what |
|---|---|
| `RCAD` | a drawing, or a symbol or template saved with its settings: header, 32 layers, objects from 0x4C8 |
| `QCAD` | the short form (Quickboard preference on): `QCAD`, version, 0, 100, then objects from 0x10. Positions count from the reference point, so they can be negative. No layer table |
| `RiscCAD`,CR,`310`,CR | the older form, still used by the program's map symbols: see the end |

## Header of an RCAD file

| offset | what | seen by changing it in |
|---|---|---|
| 0 | `RCAD` | |
| 4 | version, 13, in the low byte (three CD drawings have &0D0D) | |
| 0x10, 0x14 | paper width, height (420000, 297000 for A3), as if lying down | setup-paper-* |
| 0x18, 0x1C | origin x, y | setup-origin-100-50 |
| 0x20 | micrometres in one unit: 1000 mm, 10000 cm, 1000000 m, 25400 inch, 304800 foot, 914400 yard, or the user's own | setup-units-* |
| 0x38, 0x3C | scale, a and b of a:b | setup-scale-* |
| 0x40 | 1 = paper upright: width and height change places | setup-paper-a4-portrait |
| 0x41 | paper colour | setup-paper-colour |
| 0x42, 0x43 | grid shown, grid dotted (bytes) | grid-* |
| 0x44, 0x48 | grid spacing; divisions in one spacing | grid-dotted-25mm-5 |
| 0x51 to 0x57 | 1 = not shown: points, lines, circles, arcs, text, symbols, dimensions. Points, lines and text were tried; the others follow the order of the box | display-* |
| 0x58, 0x59, 0x5A | line styles, line weights, redraw by layer (1 = on) | display-* |
| 0x5B to 0x5E | fast text, text origin, page rulers, print border (1 = on) | display-* |
| 0x5F | crossed zero (1 = on) | display-crossed-zero-off |
| 0x64 | current layer (low byte; the other three bytes mean nothing) | line-layer-* |
| 0x88 | minutes of editing | |
| 0x8C | date made: RISC OS five-byte time in hundredths of a second since 1900, highest byte first | |
| 0xC8 | 32 layer records of 32 bytes | |
| 0x4C8 | objects, ended by a word whose low byte is &FF | |

None of these change the stored positions: a drawing in inches at 1:50 still holds micrometres on the paper.
The words at 0x0C, 0x24 to 0x34, 0x4C and 0x68 were the same in every file here and are not known.

Layer record: name ended by CR (24 bytes, what follows the CR is leftover), three bytes 0, then

| byte | what |
|---|---|
| 27 | thickness in 0.1 mm, 0 = thinnest |
| 28 | colour |
| 29 | active (1), or locked (0) |
| 30 | visible |
| 31 | line style, 0 solid to 5 |

Layers from 0: Drawing_border_light, Drawing_border_heavy, Construction_1, Construction_2, Hidden_lines, Centre_lines, Hatch_boundary, Hatching, Dimensions and notes, Light_outlines, Heavy_outlines, Layer_11 to Layer_31.

## Objects

First word, bounding box (x0, y0, x1, y1), record length in bytes including these 24, data. First word: type, layer, then two bytes of flags.
A first word with low byte &FF ends the list. Bytes after the end of a string differ from save to save and mean nothing.

| type | data |
|---|---|
| 1 point | x, y, two words of leftover |
| 2 line | second point; first point (the reverse of the order drawn) |
| 3 circle | the point at 3 o'clock; the centre. The point clicked is not kept |
| 4 arc | end; centre; start. Always anticlockwise from start to end: a clockwise arc is stored with its ends changed over. RiscCAD takes the radius from the start point: after scaling in x or y only, the end is not on the circle (objects-x-scaled-1p5) and gives only the direction (!RiscDXF takes the radius from the end) |
| 5 text | x, y, angle in degrees, size in 0.1 mm, string ended by CR |
| 6 symbol | x, y, angle in degrees, size in 0.1 mm, number (below) |
| &46 to &72 dimension | 80 bytes, below |
| &82 to &85 pointer | below |
| &C8 group | the member records one after another; groups can hold groups |

Rectangle leaves four loose lines; Polygon leaves a group. A fill is a second group of plain lines on the current layer, with no link to the outline. A symbol from the library becomes a group of ordinary objects.
Arrays, copies, fillets and so on leave ordinary objects too.

Flags: 0001 selected when saved. Text: 0100 italic, 0200 underlined, 0400 boxed, 1000 centred on x,y, 2000 ending at x,y; 0800 comes with some style changes and changes nothing seen. In the maker's files other objects can have old bits in the upper byte; they mean nothing.

### Built-in symbols (type 6)
0 Dot, 1 Resistor 1, 2 Resistor 2, 3 Shunt, 4 Capacitor 1, 5 Capacitor 2, 6 Diode, 7 Zener, 8 LED, 9 Thyristor, 10 Transistor 1, 11 Transistor 2, 12 FET 1, 13 FET 2, 14 Coil 1, 15 Coil 2, 16 Terminal 1, 17 Terminal 2, 18 Chassis, 19 Earth, 20 N link, 21 Fuse, 22 Voltmeter, 23 Ammeter, 24 Op-amp, 25 Motor, 26 Crystal,
27 Contact N/O, 28 Contact N/C, 29 Button N/O, 30 Button N/C, 31 Switch N/O, 32 Switch N/C, 33 Relay, 34 Lamp.
Only the number is stored; the shape is in the program.

### Dimensions
Three points (where the figure goes, then the two measured), style word, text size and arrow size in 0.1 mm, typed value, text before (8 bytes, ended by CR), text after (8 bytes).
For diameters and radii the last two points are the centre and the 3 o'clock point; the internal ones keep only two points, the 3 o'clock point and the centre, and the third is 0,0.
The figure itself is not stored: it is the distance divided by the unit and by the scale: 60 mm reads 2 (no decimals) in inches, and 3000 at 1:50 (dim-units-inch, dim-scale-1-50).

| type | kind |
|---|---|
| &46, &47, &48, &49 | linear: internal, external, external with the text at the left, at the right |
| &50, &51 | horizontal internal, external |
| &5A, &5B | vertical internal, external |
| &64, &65 to &68 | diameter internal, four external kinds |
| &6E, &6F to &72 | radius internal, four external kinds |

Style word, lowest byte first: 1 = use the typed value (micrometres, 75000 for 75); decimals 0 to 3; text 1 left, 2 centred, 3 right; 1 = boxed.
A negative arrow size (-2 mm) draws slashes in place of arrows.

Mirroring changes the two measured points over and the figure is then drawn upside down (objects-mirrored-y); turning leaves a horizontal dimension horizontal, with a new figure (objects-group-rotated-30).

### Pointers
&82 one arrow, &83 two arrows: end, start, arrow size. &84 pointer with a bubble, &85 the same with a bend: bubble centre, tip, bend (the tip again for &84), arrow size, text size, 12 bytes of text ended by CR.

## The older form, 310

| offset | what |
|---|---|
| 0 | `RiscCAD`,CR,`310`,CR |
| 0x14 | where the drawing ends; one word of leftover follows |
| 0x24, 0x28 | paper height, width |
| 0x2E | 16 bytes: the layers' colours, it seems |
| 0x64 | objects, in the same records as above, ended by &FF |

## Exports
- Plot with the DXF driver: LINE, CIRCLE, ARC, POINT and TEXT with the layer NUMBER as its name, millimetres. The exploded DXF driver turns text into lines. Dimensions, pointers and built-in symbols come out as lines and text. CSV lists points only. Object Lister writes sentences, CR line ends.
- !RiscDXF: a DXF with the layer names, line types, and blocks for the built-in symbols.
- The default plotter driver and the DXY-1300 and DraftPro ones write HPGL; MP3x00 writes Graphtec's language.
