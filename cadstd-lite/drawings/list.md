# CadStd Lite test drawings

We drew all of these for this purpose, in CadStd Lite 3.7.9 except number 15. There are no names in them.

All are on A4 sideways (297 x 210 mm), millimetres, scale 1:1, grid 10 mm, origin at the bottom left. Coordinates are in mm, X to the right and Y up. Each comes as `.cad` and, except where it says so, in every export format: `.dxf`, `.hpg` (HPGL), `.pdf`, `.ps`, `.svg` and `.dae`. The `.pdf`, `.ps` and `.svg` files hold a grey line of text from the program that names it. Most of the `.dxf` files were made with Simplify on, so their words are short lines. `practice-1-flange.dxf` was made with it off, and so were 12 and 15.

"Thin" is line type 2 and "thick" is line type 1.

| File | What is in it |
|---|---|
| 01-empty | Nothing. Only `.cad` |
| 02-line-types | 12 lines from x 10 to 100. Types 1 to 10 at y 10, 20 ... 100, then type 11 (own width) at y 110 with width 3 mm and y 120 with width 5 mm. Layer 0 |
| 03-layers | 16 thin lines from x 10 to 100, layers 0 to 15 at y 10, 20 ... 160 |
| 04-circles-arcs | Thin, layer 0. Circle at 50,50 radius 30. Arc centre 130,50 from 160,50 to 130,80. Arc from 180,50 over 210,80 to 240,50. Arc from 180,100 over 210,110 to 240,100. Ellipse at 50,130 with half axes 40 and 20 |
| 05-polylines-splines-arrow | Thin, layer 0. Rectangle 20,20 to 60,50. Open polyline 80,20 100,50 120,20 140,50. Closed triangle 160,20 200,20 180,50. Open spline with control points 20,80 50,120 80,60 110,100. Closed spline 130,80 160,120 190,80 160,60. Arrows with the head at the first point: 20,140 60,160 90,160 and 100,140 140,170 |
| 06-dimensions | Horizontal 20,20 to 80,20 with the figure at 50,40 (reads 60). Vertical 120,20 to 120,80, figure at 140,50 (60). Diagonal 180,20 to 240,60, figure at 200,60 (72.111) |
| 07-dimensions-aligned | Horizontal 20,60 to 80,60, figure 50,80 (60). Vertical 120,60 to 120,100, figure 140,80 (40). Diagonal 180,60 to 240,100, figure 200,100 (72.111). Arrow 255,60 to 270,100. Dimension style 1, accuracy 1, arrow 1, leader 1, counted from 0 |
| 08-dimensions-above | The same objects with settings 2, 2, 2, 2 |
| 09-dimensions-ticks | The same objects with settings 2, 0, 3, 0 |
| 10-text | Text sizes 1 to 5 at x 20 and y 20, 35, 50, 70, 90. Text at 45, 90 and 180 degrees at 150,20 200,20 260,60. A line with all letters at y 120, one with signs at y 135, one with degree, plus-minus and diameter signs at y 150 |
| 11-text-slant | The same with slanted text and slashed zeros on, and one more line at y 165 |
| 12-one-of-each | Eleven kinds of object on their own layers. Rectangle 20,20 to 80,60, thick, layer 1. Circle 50,40 radius 12, thin, layer 2. Centre line 10,40 to 90,40, type 4, layer 7. Arc centre 130,40 radius 30 from 0 to 90 degrees, type 3, layer 3. Turned ellipse at 220,50, type 8, layer 6. Spline 20,100 50,140 80,80 110,120, thick, layer 5. Polyline 130,100 150,130 170,100 190,130, own width 2.5 mm, layer 9. Arrow 62,40 100,80 120,80 and the text HOLE, size 3, at 122,78, layer 0. Horizontal dimension 60 and vertical dimension 40, layer 0. Text ONE OF EACH, size 5, at 20,170, layer 14 |
| 13-back-from-dxf | `12-one-of-each.dxf` opened in the program and saved again. Shows what the DXF loses. Only `.cad` |
| 14-simplified | Drawing 12 with everything put through Simplify, 145 objects. Dashes, dimensions, arrow, spline and ellipse are now lines and arcs. Saved while everything was selected, so it opens like that |
| 15-version-5 | Drawn in 3.6.4, which writes file version 5. Only `.cad`, `.dxf` and `.hpg`. Layer 0, line type 11 with width 0.61 mm. Line 20,20 to 100,20. Circle 50,100 radius 30. Rectangle 120,20 to 180,60. Spline 120,100 150,140 180,80 210,120. Horizontal dimension of 60 under the rectangle, figure at 150,8. Text VERSION 5, size 5, at 20,170 |
| 16 to 22 | One line from 20,20 to 60,50 each, with other settings. Only `.cad` |
| 16-grid | Grid 5 by 7 mm |
| 17-hidden-layers | Layers 3 and 5 hidden, grid 5 by 7 mm |
| 18-upright-paper | A4 upright. The line is on layer 4, and layers 3 and 5 are hidden, here and in the next four |
| 19-a3-half-scale | A3 sideways, scale 1:2, sheet corner at 10,20 |
| 20-custom-paper | Paper 100 x 80 mm, scale 1:2, sheet corner at 10,20 |
| 21-inches | Units inches |
| 22-feet-and-inches | Units feet and inches |
| practice-1-flange | A flange with six holes in two views, drawn at hand speed. Layers 0, 1, 2, 3 and 7, dimensions 100 and 40, an arrow and two texts |
| practice-2-belt | Two wheels with a belt that touches both, eight spokes, a centre line and a diagonal dimension of 130. Layers 0, 2, 3, 7 and 9 |
