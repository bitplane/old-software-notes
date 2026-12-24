# ST-CAD test drawings

We drew all of these for this purpose, in ST-CAD 1.63. There are no names in them. They are `.DVG` files, version 0110. The unregistered program can't export DXF, so there is no second format.

All are on A4 sideways (297 x 210 mm), millimetres, scale 1:1, origin at the bottom left, one layer called "0", except where it says so. Coordinates are in mm, X to the right and Y up. Angles run anticlockwise from the right. "By layer" means the object takes the layer's colour and line type, which are black and solid on layer 0. The font is Liberation Sans (number 5693) except where it says so.

| File | What is in it |
|---|---|
| MEIN.PTP | The template the drawings started from. Nothing in it. A template is an ordinary drawing with another ending |
| 01EMPTY | Nothing |
| 02LINES | By layer, 36 lines. Single lines 10,10 to 60,10 and 70,10 to 120,10. Open polyline 10,20 40,20 40,40 25,50. Rectangle 70,20 to 120,50. Hexagon round a circle, centre 30,80, radius 12. Regular octagon standing on the side 80,70 to 95,70. Pentagon in a circle, centre 60,80, radius 12, point upwards. Turned rectangle, 40 long and 10 wide, its middle line starting at 130,20 at 30 degrees, saved as three lines. Line 35,10 to 35,2, drawn as a perpendicular. Line from 50,10, length 9, at 150 degrees. Three lines from 120 to 70, copies of the bottom of the rectangle made with offset, at y 31.388 and twice at y 23 |
| 03CIRCLE | By layer, 17 objects. Circles: 25,30 radius 15, 10 and 5. 67.5,26.614 radius 10. 105,30 radius 15. 145,25 radius 15.811. 190,20 radius 10, touching the lines 180,10 to 180,50 and 180,10 to 220,10. Arcs: 25,70 radius 15 from 0 to 90 degrees. 160,70 radius 10 from 180 to 90. 70,76.633 radius 12. 115,67.5 radius 9.014, a half circle, twice. Ellipses: 40,110 with half axes 30 and 12. 110,110 with 25 and 12.5, turned 30 degrees. Part of an ellipse: 170,110 with 25 and 10, from 30 to 200 degrees |
| 04MISC | Red circles 30,40 radius 15 and 90,40 radius 10, and a red line that touches both. Construction lines, black: y 100, x 200, and one at 45 degrees through 150,100. A construction ray from 200,100 at 45 degrees. Points 30,100 and 40,100. A freehand line of 21 short pieces near 135,40. Point size 2 % of the window |
| 05POINT1 | Red points 50,50 100,50 150,100. Shape: diagonal cross with a circle, 12 mm |
| 05POINT2 | The same points. Shape: diagonal cross with a square, 8 mm |
| 06LAYERS | Five lines, x 20 to 120. Layer "0": y 20 by layer, y 30 cyan dash-dot. Layer "Red dashes" (red, short dashes): y 40 and y 50 by layer. Layer "Hidden" (blue, switched off): y 60 by layer |
| 07PENS | Lines x 20 to 60 in the 16 colours, pen 0 to 15, at y 15, 20 ... 90. Pen 0 is white. Black lines x 80 to 180 in the six line types at y 20, 30 ... 70. Black circles round 230,60, radius 10, 15 ... 35, in the six line types |
| 08TEXT1 | Text heights 2.5, 3.5, 5, 7 and 10 mm at x 20. Text at 90, 180, 270 and 45 degrees. Widths 70, 140 and 150 %. Text at 200,20 set left, 200,30 centred and 200,40 set right. Mirrored text at 200,60 |
| 09TEXT2 | Slant 20 and -20 degrees. The three ways of fitting a text between two points: "align", "fit in" and "angle". The signs ø and °. "Serif" in Liberation Serif (number 23645). Three red lines of text in one group at 150,60 |
| 10DIMS | Rectangle 40,40 to 120,80. Dimensions: horizontal, whole number (80). Vertical, one decimal with the unit (40.0 mm). Slanting, two decimals in brackets (89.44). Turned to 30 degrees, from 170,40 to 230,60, with the words "free text" for the figure |
| 11DIMS2 | Circles of radius 20 at 40,40 100,40 160,40 220,40 with the four kinds of radius dimension, at 50,110 with a diameter across it, and at 120,110 with a diameter beside it (with the ø sign). Angles: between two lines from 170,100 (45°), between four points round 170,150 (90°), and along an arc 250,150 radius 25 (90°) |
| 12DIMS3 | Three horizontal dimensions of 50. y 20: arrows outside. y 45: dots, figure at the left. y 70: no end on the left and an arrow on the right, figure at the right. A leader 120,40 140,60 160,60 with the word HOLE. A surface sign at 140,100 with 6.3 |
| 13FILLS | Filled areas, 14 of them. Red with outline: rectangle 20,20 to 60,40 and four corners 80,20 120,20 120,40 100,50. Red without outline: eight rectangles 25 x 20 from 20,70, one every 30 mm, brightness 0, 32, 64, 128, 160, 192, 224 and 255. With outline: red 20,110 (brightness 128) and 50,110, green triangle 100,110 130,110 115,130, black by layer 150,110 |
| 14HATCH | Made from the program's own template, so the line group is 0.5. Red outlines. Rectangle 20,20 to 80,60 with a hole of radius 12 at 50,40: hatching 4 mm apart at 45 degrees. Rectangle 100,20 to 160,60: crossed, 5 mm at 30 degrees. Ellipse 220,40 with half axes 30 and 18: green, long dashes, 3 mm at 0 degrees |
| 15SYMBOL | Symbols from PARTS.SYM. "Plate" at 20,20, at 80,20 twice the size, at 220,20 turned 90 degrees. "Arrow" at 50,100, at 90,100 with scale 1.5 and turned 45 degrees, at 130,100 turned 180 degrees |
| PARTS.SYM | Our own symbol library. "Plate" has eight objects: rectangle 20,20 to 50,40, circle, half circle, filled rectangle and the text A1, base point 20,20. "Arrow" is a triangle, base point 85,20 |
| 16SCALE | A3 upright, scale 1:2, centimetres, line group 1.0, second dimension style, origin moved to 92.669,215.231. Red rectangle 0,0 to 200,100 with a dimension that reads 20, and a text |
| 17INFO | Free sheet size, 150 x 100 mm, inches. The keyword line and the four note lines are filled in. The author line is empty. Circle 76.2,50.8 radius 25.4 |

All drawings use the pen widths of the program's template, in mm: 0.13 0.13 0.5 0.18 0.35 0.25 0.7 1 1.4, then 0.1 for the rest except pen 12 with 0.25.
