# CAD Vantage 1.00: our own drawings

All made in the unregistered shareware CAD Vantage 1.00 (it writes "1.00c" in the file). The program saves only its own
`.dwg`, so there is one file of each. Each was opened again in the program afterwards, and `../pictures/drawing-NAME.png` shows how it looked.

The first view of a new drawing runs from 0,0 to 133.9,100. The records below are read from the files with `../tools/cvdump.py`.
Drawings 02 to 09, 11 to 13, 15, 22 and 23 were also compared with what was typed, by a script, and every value agreed. (The program
turns negative angles into positive ones, so -30 is 330.) The others were read through by eye: they come from editing, or from picks
with the pointer.

- col is the colour as 0xBBGGRR.
- type is the line type: 0 solid, 1 dash, 2 dot, 3 dash-dot, 4 dash-dot-dot.
- shape is the point's: 1 plus, 2 x, 3 circle, 4 box.
- height is in inches on paper. Multiplied by the plot scale (scale), it's in drawing units.
- just is the text's position: 0 left, 6 centre, 2 right, plus 0 top, 24 baseline, 8 bottom, in hexadecimal.
- view is left, bottom, right, top.

## compass.dwg

The pocket compass from the film. Its 202 objects are listed in oldcad, in `tests/data/cad-vantage/list.md`, and `../film-steps.md` says how it was drawn. `../film-picture.png` shows it.

## 01-empty.dwg

A new drawing, saved at once.

```
scale 100.0 view 0.0 0.0 133.88429752066116 100.0
```

## 02-lines.dwg

Line types, widths, and a joined run of lines.

```
scale 100.0 view 0.0 0.0 133.88429752066116 100.0
LINE col0x000000 (10,90) (60,90) type0 width0
LINE col0x000000 (10,82) (60,82) type1 width0
LINE col0x000000 (10,74) (60,74) type2 width0
LINE col0x000000 (10,66) (60,66) type3 width0
LINE col0x000000 (10,58) (60,58) type4 width0
LINE col0x000000 (70,90) (120,90) type0 width0.5
LINE col0x000000 (70,80) (120,80) type0 width1
LINE col0x000000 (70,70) (120,70) type0 width2.5
LINE col0x000000 (70,60) (120,60) type0 width5
LINE col0x000000 (70,45) (120,45) type1 width5
LINE col0x000000 (10,10) (40,40) type0 width0
LINE col0x000000 (40,40) (70,10) type0 width0
LINE col0x000000 (70,10) (100,40) type0 width0
LINE col0x000000 (100,40) (130,10) type0 width0
```

## 03-colors.dwg

The 48 basic colours of the colour box, in the same rows and columns.

```
scale 100.0 view 0.0 0.0 133.88429752066116 100.0
LINE col0x8080ff (5,90) (17,90) type0 width0
LINE col0x80ffff (21,90) (33,90) type0 width0
LINE col0x80ff80 (37,90) (49,90) type0 width0
LINE col0x80ff00 (53,90) (65,90) type0 width0
LINE col0xffff80 (69,90) (81,90) type0 width0
LINE col0xff8000 (85,90) (97,90) type0 width0
LINE col0xc080ff (101,90) (113,90) type0 width0
LINE col0xff80ff (117,90) (129,90) type0 width0
LINE col0x0000ff (5,75) (17,75) type0 width0
LINE col0x00ffff (21,75) (33,75) type0 width0
LINE col0x00ff80 (37,75) (49,75) type0 width0
LINE col0x40ff00 (53,75) (65,75) type0 width0
LINE col0xffff00 (69,75) (81,75) type0 width0
LINE col0xc08000 (85,75) (97,75) type0 width0
LINE col0xc08080 (101,75) (113,75) type0 width0
LINE col0xff00ff (117,75) (129,75) type0 width0
LINE col0x404080 (5,60) (17,60) type0 width0
LINE col0x4080ff (21,60) (33,60) type0 width0
LINE col0x00ff00 (37,60) (49,60) type0 width0
LINE col0x808000 (53,60) (65,60) type0 width0
LINE col0x804000 (69,60) (81,60) type0 width0
LINE col0xff8080 (85,60) (97,60) type0 width0
LINE col0x400080 (101,60) (113,60) type0 width0
LINE col0x8000ff (117,60) (129,60) type0 width0
LINE col0x000080 (5,45) (17,45) type0 width0
LINE col0x0080ff (21,45) (33,45) type0 width0
LINE col0x008000 (37,45) (49,45) type0 width0
LINE col0x408000 (53,45) (65,45) type0 width0
LINE col0xff0000 (69,45) (81,45) type0 width0
LINE col0xa00000 (85,45) (97,45) type0 width0
LINE col0x800080 (101,45) (113,45) type0 width0
LINE col0xff0080 (117,45) (129,45) type0 width0
LINE col0x000040 (5,30) (17,30) type0 width0
LINE col0x004080 (21,30) (33,30) type0 width0
LINE col0x004000 (37,30) (49,30) type0 width0
LINE col0x404000 (53,30) (65,30) type0 width0
LINE col0x800000 (69,30) (81,30) type0 width0
LINE col0x400000 (85,30) (97,30) type0 width0
LINE col0x400040 (101,30) (113,30) type0 width0
LINE col0x800040 (117,30) (129,30) type0 width0
LINE col0x000000 (5,15) (17,15) type0 width0
LINE col0x008080 (21,15) (33,15) type0 width0
LINE col0x408080 (37,15) (49,15) type0 width0
LINE col0x808080 (53,15) (65,15) type0 width0
LINE col0x808040 (69,15) (81,15) type0 width0
LINE col0xc0c0c0 (85,15) (97,15) type0 width0
LINE col0x400040 (101,15) (113,15) type0 width0
LINE col0xffffff (117,15) (129,15) type0 width0
```

## 04-circles-arcs.dwg

Circles and arcs, start centre end, going anticlockwise.

```
scale 100.0 view 0.0 0.0 133.88429752066116 100.0
CIRCLE col0x000000 (25,75) r20 type0 width0
CIRCLE col0x000000 (25,75) r10 type1 width0
CIRCLE col0x000000 (25,25) r15 type0 width2
ARC col0x000000 (70,75) r15 0..180 type0 width0
ARC col0x000000 (70,55) r15 180..0 type0 width0
ARC col0x0000ff (100,75) r10 0..90 type0 width0
ARC col0xff0000 (120,75) r10 90..0 type0 width0
ARC col0xff0000 (65,25) r15 0..90 type2 width0
ARC col0x008000 (115,25) r15 90..180 type0 width3
ARC col0x000000 (55,10) r5 0..63.4349 type0 width0
ARC col0x000000 (80,10) r10 0..0 type0 width0
```

## 05-points.dwg

Points: 4 shapes at 4 sizes, 4 in colour, a run of 4.

```
scale 100.0 view 0.0 0.0 133.88429752066116 100.0
POINT col0x000000 (10,85) shape1 size2
POINT col0x000000 (10,70) shape1 size5
POINT col0x000000 (10,50) shape1 size10
POINT col0x000000 (10,35) shape1 size0.5
POINT col0x000000 (25,85) shape2 size2
POINT col0x000000 (25,70) shape2 size5
POINT col0x000000 (25,50) shape2 size10
POINT col0x000000 (25,35) shape2 size0.5
POINT col0x000000 (40,85) shape3 size2
POINT col0x000000 (40,70) shape3 size5
POINT col0x000000 (40,50) shape3 size10
POINT col0x000000 (40,35) shape3 size0.5
POINT col0x000000 (55,85) shape4 size2
POINT col0x000000 (55,70) shape4 size5
POINT col0x000000 (55,50) shape4 size10
POINT col0x000000 (55,35) shape4 size0.5
POINT col0x0000ff (80,85) shape1 size6
POINT col0xff0000 (95,85) shape2 size6
POINT col0x00ff00 (110,85) shape3 size6
POINT col0x000080 (125,85) shape4 size6
POINT col0x000000 (80,10) shape1 size2
POINT col0x000000 (90,10) shape1 size2
POINT col0x000000 (100,10) shape1 size2
POINT col0x000000 (110,10) shape1 size2
```

## 06-text-justify.dwg

The 9 text positions, each with a red x at the point given.

```
scale 25.0 view 0.0 0.0 133.88429752066116 100.0
POINT col0x0000ff (20,85) shape2 size2
TEXT col0x000000 (20,85) font0 height0.25 angle0 orient0 just0x0 len9 b'left top\x00'
POINT col0x0000ff (65,85) shape2 size2
TEXT col0x000000 (65,85) font0 height0.25 angle0 orient0 just0x6 len11 b'center top\x00'
POINT col0x0000ff (110,85) shape2 size2
TEXT col0x000000 (110,85) font0 height0.25 angle0 orient0 just0x2 len10 b'right top\x00'
POINT col0x0000ff (20,55) shape2 size2
TEXT col0x000000 (20,55) font0 height0.25 angle0 orient0 just0x18 len14 b'left baseline\x00'
POINT col0x0000ff (65,55) shape2 size2
TEXT col0x000000 (65,55) font0 height0.25 angle0 orient0 just0x1e len16 b'center baseline\x00'
POINT col0x0000ff (110,55) shape2 size2
TEXT col0x000000 (110,55) font0 height0.25 angle0 orient0 just0x1a len15 b'right baseline\x00'
POINT col0x0000ff (20,25) shape2 size2
TEXT col0x000000 (20,25) font0 height0.25 angle0 orient0 just0x8 len12 b'left bottom\x00'
POINT col0x0000ff (65,25) shape2 size2
TEXT col0x000000 (65,25) font0 height0.25 angle0 orient0 just0xe len14 b'center bottom\x00'
POINT col0x0000ff (110,25) shape2 size2
TEXT col0x000000 (110,25) font0 height0.25 angle0 orient0 just0xa len13 b'right bottom\x00'
FONT 0 h0 w0 esc0 ori0 wt400 it0 ul0 so0 cs0 prec0,0 q0 pf0x22 b'Arial'
```

## 07-text-angle.dwg

Text at angles.

```
scale 25.0 view 0.0 0.0 133.88429752066116 100.0
TEXT col0x000000 (70,50) font0 height0.25 angle0 orient0 just0x18 len6 b'0 deg\x00'
TEXT col0x000000 (67.07,57.07) font0 height0.25 angle45 orient0 just0x18 len7 b'45 deg\x00'
TEXT col0x000000 (60,60) font0 height0.25 angle90 orient0 just0x18 len7 b'90 deg\x00'
TEXT col0x000000 (52.93,57.07) font0 height0.25 angle135 orient0 just0x18 len8 b'135 deg\x00'
TEXT col0x000000 (50,50) font0 height0.25 angle180 orient0 just0x18 len8 b'180 deg\x00'
TEXT col0x000000 (52.93,42.93) font0 height0.25 angle225 orient0 just0x18 len8 b'225 deg\x00'
TEXT col0x000000 (60,40) font0 height0.25 angle270 orient0 just0x18 len8 b'270 deg\x00'
TEXT col0x000000 (67.07,42.93) font0 height0.25 angle315 orient0 just0x18 len8 b'315 deg\x00'
TEXT col0x000000 (5,95) font0 height0.25 angle330 orient0 just0x18 len9 b'minus 30\x00'
TEXT col0x000000 (95,10) font0 height0.25 angle22.5 orient0 just0x18 len5 b'22.5\x00'
FONT 0 h0 w0 esc0 ori0 wt400 it0 ul0 so0 cs0 prec0,0 q0 pf0x22 b'Arial'
```

## 08-fonts.dwg

Fonts, styles, sizes, underline and strikeout, text colours.

```
scale 25.0 view 0.0 0.0 133.88429752066116 100.0
TEXT col0x000000 (5,96) font0 height0.25 angle0 orient0 just0x0 len17 b'Arial Regular 18\x00'
TEXT col0x000080 (5,84) font1 height0.25 angle0 orient0 just0x0 len14 b'Arial Bold 18\x00'
TEXT col0x008000 (5,72) font2 height0.25 angle0 orient0 just0x0 len16 b'Arial Italic 18\x00'
TEXT col0x008080 (5,60) font3 height0.25 angle0 orient0 just0x0 len21 b'Arial Bold Italic 18\x00'
TEXT col0x800000 (5,48) font4 height0.25 angle0 orient0 just0x0 len23 b'Times New Roman Regula\x00'
TEXT col0x800080 (5,36) font5 height0.25 angle0 orient0 just0x0 len23 b'Times New Roman Bold 1\x00'
TEXT col0x808000 (5,24) font6 height0.25 angle0 orient0 just0x0 len23 b'Courier New Regular 18\x00'
TEXT col0x808080 (5,12) font7 height0.25 angle0 orient0 just0x0 len17 b'Arial Regular 18\x00'
TEXT col0xc0c0c0 (69,96) font8 height0.25 angle0 orient0 just0x0 len17 b'Arial Regular 18\x00'
TEXT col0x0000ff (69,84) font9 height0.25 angle0 orient0 just0x0 len17 b'Arial Regular 18\x00'
TEXT col0x00ff00 (69,72) font0 height0.111111 angle0 orient0 just0x0 len7 b'Size 8\x00'
TEXT col0x00ffff (69,58) font0 height0.5 angle0 orient0 just0x0 len8 b'Size 36\x00'
TEXT col0xff0000 (69,48) font0 height0.138889 angle0 orient0 just0x0 len8 b'Size 10\x00'
TEXT col0xff00ff (69,36) font0 height0.138889 angle0 orient0 just0x0 len8 b'Size 10\x00'
TEXT col0xffff00 (69,24) font0 height0.138889 angle0 orient0 just0x0 len8 b'Size 10\x00'
FONT 0 h0 w0 esc0 ori0 wt400 it0 ul0 so0 cs0 prec0,0 q0 pf0x22 b'Arial'
FONT 1 h0 w0 esc0 ori0 wt700 it0 ul0 so0 cs0 prec0,0 q0 pf0x22 b'Arial'
FONT 2 h0 w0 esc0 ori0 wt400 it1 ul0 so0 cs0 prec0,0 q0 pf0x22 b'Arial'
FONT 3 h0 w0 esc0 ori0 wt700 it1 ul0 so0 cs0 prec0,0 q0 pf0x22 b'Arial'
FONT 4 h0 w0 esc0 ori0 wt400 it0 ul0 so0 cs0 prec0,0 q0 pf0x12 b'Times New Roman'
FONT 5 h0 w0 esc0 ori0 wt700 it0 ul0 so0 cs0 prec0,0 q0 pf0x12 b'Times New Roman'
FONT 6 h0 w0 esc0 ori0 wt400 it0 ul0 so0 cs0 prec0,0 q0 pf0x31 b'Courier New'
FONT 7 h0 w0 esc0 ori0 wt400 it0 ul1 so0 cs0 prec0,0 q0 pf0x22 b'Arial'
FONT 8 h0 w0 esc0 ori0 wt400 it0 ul0 so1 cs0 prec0,0 q0 pf0x22 b'Arial'
FONT 9 h0 w0 esc0 ori0 wt400 it0 ul1 so1 cs0 prec0,0 q0 pf0x22 b'Arial'
```

## 09-scale-50.dwg

Plot scale 50.

```
scale 50.0 view 0.0 0.0 133.88429752066116 100.0
TEXT col0x000000 (5,95) font0 height0.333333 angle0 orient0 just0x0 len12 b'Scale fifty\x00'
FONT 0 h0 w0 esc0 ori0 wt400 it0 ul0 so0 cs0 prec0,0 q0 pf0x22 b'Arial'
```

## 10-scale-10.dwg

09 with the plot scale then set to 10 and one more text. That text has font -1, because saving 09 made the program forget the font.

```
scale 10.0 view 0.0 0.0 133.88429752066116 100.0
TEXT col0x000000 (5,95) font0 height0.333333 angle0 orient0 just0x0 len12 b'Scale fifty\x00'
TEXT col0x000000 (5,50) font-1 height0.333333 angle0 orient0 just0x0 len10 b'Scale ten\x00'
FONT 0 h0 w0 esc0 ori0 wt400 it0 ul0 so0 cs0 prec0,0 q0 pf0x22 b'Arial'
```

## 11-characters.dwg

Spaces, signs, accented letters, a long string.

```
scale 25.0 view 0.0 0.0 133.88429752066116 100.0
TEXT col0x000000 (5,95) font0 height0.194444 angle0 orient0 just0x0 len2 b'x\x00'
TEXT col0x000000 (5,84) font0 height0.194444 angle0 orient0 just0x0 len7 b'a b  c\x00'
TEXT col0x000000 (5,73) font0 height0.194444 angle0 orient0 just0x0 len10 b'1/2" + 3\'\x00'
TEXT col0x000000 (5,62) font0 height0.194444 angle0 orient0 just0x0 len28 b'# % & * ( ) [ ] { } < > ? !\x00'
TEXT col0x000000 (5,51) font0 height0.194444 angle0 orient0 just0x0 len16 b'\xe9 \xfc \xf1 \xdf \xb0 \xb1 \xf8 \xa3\x00'
TEXT col0x000000 (5,40) font0 height0.194444 angle0 orient0 just0x0 len63 b'abcdefghijklmnopqrstuvwxyz0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ\x00'
TEXT col0x000000 (5,29) font0 height0.194444 angle0 orient0 just0x0 len6 b'A & B\x00'
TEXT col0x000000 (5,18) font0 height0.194444 angle0 orient0 just0x0 len12 b'\\ ~ ` ^ | _\x00'
FONT 0 h0 w0 esc0 ori0 wt400 it0 ul0 so0 cs0 prec0,0 q0 pf0x22 b'Arial'
```

## 12-coordinates.dwg

Big, tiny and negative coordinates; Zoom Extents before saving.

```
scale 100.0 view -50.0 -45.25 2677696.867768595 2000000.25
LINE col0x000000 (-50,-20) (-10,-20) type0 width0
LINE col0x000000 (1e+06,2e+06) (1.0001e+06,2e+06) type0 width0
LINE col0x000000 (0.001,0.002) (0.123457,0.987654) type0 width0
LINE col0x000000 (-1e-06,0) (1e+06,0) type0 width0
CIRCLE col0x000000 (-30.5,-40.25) r5 type0 width0
```

## 13-view.dwg

A box, plain view.

```
scale 100.0 view 0.0 0.0 133.88429752066116 100.0
LINE col0x000000 (10,10) (40,10) type0 width0
LINE col0x000000 (40,10) (40,30) type0 width0
LINE col0x000000 (40,30) (10,30) type0 width0
LINE col0x000000 (10,30) (10,10) type0 width0
```

## 14-view-zoomed.dwg

The same after Zoom Window 5,5 to 45,35.

```
scale 100.0 view 5.0 5.0 45.16528925619835 35.0
LINE col0x000000 (10,10) (40,10) type0 width0
LINE col0x000000 (40,10) (40,30) type0 width0
LINE col0x000000 (40,30) (10,30) type0 width0
LINE col0x000000 (10,30) (10,10) type0 width0
```

## 15-edit-before.dwg

A line, an arc, a circle, a text and a point, before editing.

```
scale 25.0 view 0.0 0.0 133.88429752066116 100.0
LINE col0x000000 (10,10) (30,10) type0 width0
ARC col0x000000 (20,20) r10 0..90 type0 width0
CIRCLE col0x000000 (20,20) r5 type0 width0
TEXT col0x000000 (10,40) font0 height0.25 angle0 orient0 just0x0 len5 b'Edit\x00'
POINT col0x0000ff (10,30) shape2 size2
FONT 0 h0 w0 esc0 ori0 wt400 it0 ul0 so0 cs0 prec0,0 q0 pf0x22 b'Arial'
```

## 16-edit-pasted.dwg

After Copy at 10,10 and Paste at 60,10.

```
scale 25.0 view 0.0 0.0 133.88429752066116 100.0
LINE col0x000000 (10,10) (30,10) type0 width0
ARC col0x000000 (20,20) r10 0..90 type0 width0
CIRCLE col0x000000 (20,20) r5 type0 width0
TEXT col0x000000 (10,40) font0 height0.25 angle0 orient0 just0x0 len5 b'Edit\x00'
POINT col0x0000ff (10,30) shape2 size2
LINE col0x000000 (60,10) (80,10) type0 width0
ARC col0x000000 (70,20) r10 0..90 type0 width0
CIRCLE col0x000000 (70,20) r5 type0 width0
TEXT col0x000000 (60,40) font0 height0.25 angle0 orient0 just0x0 len5 b'Edit\x00'
POINT col0x0000ff (60,30) shape2 size2
FONT 0 h0 w0 esc0 ori0 wt400 it0 ul0 so0 cs0 prec0,0 q0 pf0x22 b'Arial'
```

## 17-edit-rotated.dwg

The pasted group turned by 30 degrees round 60,10.

```
scale 25.0 view 0.0 0.0 133.88429752066116 100.0
LINE col0x000000 (10,10) (30,10) type0 width0
ARC col0x000000 (20,20) r10 0..90 type0 width0
CIRCLE col0x000000 (20,20) r5 type0 width0
TEXT col0x000000 (10,40) font0 height0.25 angle0 orient0 just0x0 len5 b'Edit\x00'
POINT col0x0000ff (10,30) shape2 size2
LINE col0x000000 (60,10) (77.3205,20) type0 width0
ARC col0x000000 (63.6603,23.6603) r10 30..120 type0 width0
CIRCLE col0x000000 (63.6603,23.6603) r5 type0 width0
TEXT col0x000000 (45,35.9808) font0 height0.25 angle30 orient0 just0x0 len5 b'Edit\x00'
POINT col0x0000ff (50,27.3205) shape2 size2
FONT 0 h0 w0 esc0 ori0 wt400 it0 ul0 so0 cs0 prec0,0 q0 pf0x22 b'Arial'
```

## 18-edit-scaled.dwg

The first group made 1.5 times bigger from 10,10.

```
scale 25.0 view 0.0 0.0 133.88429752066116 100.0
LINE col0x000000 (10,10) (40,10) type0 width0
ARC col0x000000 (25,25) r15 0..90 type0 width0
CIRCLE col0x000000 (25,25) r7.5 type0 width0
TEXT col0x000000 (10,55) font0 height0.375 angle0 orient0 just0x0 len5 b'Edit\x00'
POINT col0x0000ff (10,40) shape2 size3
LINE col0x000000 (60,10) (77.3205,20) type0 width0
ARC col0x000000 (63.6603,23.6603) r10 30..120 type0 width0
CIRCLE col0x000000 (63.6603,23.6603) r5 type0 width0
TEXT col0x000000 (45,35.9808) font0 height0.25 angle30 orient0 just0x0 len5 b'Edit\x00'
POINT col0x0000ff (50,27.3205) shape2 size2
FONT 0 h0 w0 esc0 ori0 wt400 it0 ul0 so0 cs0 prec0,0 q0 pf0x22 b'Arial'
```

## 19-edit-deleted.dwg

The first line deleted (picked with a box over its left end).

```
scale 25.0 view 0.0 0.0 133.88429752066116 100.0
ARC col0x000000 (25,25) r15 0..90 type0 width0
CIRCLE col0x000000 (25,25) r7.5 type0 width0
TEXT col0x000000 (10,55) font0 height0.375 angle0 orient0 just0x0 len5 b'Edit\x00'
POINT col0x0000ff (10,40) shape2 size3
LINE col0x000000 (60,10) (77.3205,20) type0 width0
ARC col0x000000 (63.6603,23.6603) r10 30..120 type0 width0
CIRCLE col0x000000 (63.6603,23.6603) r5 type0 width0
TEXT col0x000000 (45,35.9808) font0 height0.25 angle30 orient0 just0x0 len5 b'Edit\x00'
POINT col0x0000ff (50,27.3205) shape2 size2
FONT 0 h0 w0 esc0 ori0 wt400 it0 ul0 so0 cs0 prec0,0 q0 pf0x22 b'Arial'
```

## 20-changed.dwg

Two equal groups; the second then changed with Edit, Change.

```
scale 25.0 view 0.0 0.0 133.88429752066116 100.0
LINE col0x000000 (10,10) (30,10) type0 width0
ARC col0x000000 (20,20) r10 0..90 type0 width0
CIRCLE col0x000000 (20,20) r5 type0 width0
TEXT col0x000000 (10,40) font0 height0.25 angle0 orient0 just0x0 len5 b'Edit\x00'
POINT col0x0000ff (10,30) shape2 size2
LINE col0xff0000 (60,10) (80,10) type1 width1.5
ARC col0xff0000 (70,20) r10 0..90 type1 width1.5
CIRCLE col0xff0000 (70,20) r5 type1 width1.5
TEXT col0x000000 (60,40) font1 height0.333333 angle20 orient0 just0xe len5 b'Edit\x00'
POINT col0x008000 (60,30) shape4 size5
FONT 0 h0 w0 esc0 ori0 wt400 it0 ul0 so0 cs0 prec0,0 q0 pf0x22 b'Arial'
FONT 1 h0 w0 esc0 ori0 wt700 it0 ul0 so0 cs0 prec0,0 q0 pf0x12 b'Times New Roman'
```

## 21-snaps.dwg

Four objects, then three lines joined by snaps: end of line, centre of circle, end of arc, the point.

```
scale 25.0 view 0.0 0.0 133.88429752066116 100.0
LINE col0x000000 (10,10) (50,10) type0 width0
CIRCLE col0x000000 (90,50) r10 type0 width0
POINT col0x0000ff (20,80) shape2 size2
ARC col0x000000 (100,20) r10 0..90 type0 width0
LINE col0x000000 (50,10) (90,50) type0 width0
LINE col0x000000 (90,50) (110,20) type0 width0
LINE col0x000000 (110,20) (20,80) type0 width0
```

## 22-orientation.dwg

Bitmap fonts, and text with an orientation as well as an angle.

```
scale 25.0 view 0.0 0.0 133.88429752066116 100.0
TEXT col0x000000 (10,20) font0 height0.25 angle0 orient0 just0x0 len7 b'Orient\x00'
TEXT col0x000000 (35,20) font0 height0.25 angle0 orient30 just0x0 len7 b'Orient\x00'
TEXT col0x000000 (60,20) font0 height0.25 angle90 orient0 just0x0 len7 b'Orient\x00'
TEXT col0x000000 (85,20) font0 height0.25 angle45 orient45 just0x0 len7 b'Orient\x00'
TEXT col0x000000 (110,20) font0 height0.25 angle30 orient330 just0x0 len7 b'Orient\x00'
TEXT col0x000000 (10,60) font1 height0.25 angle0 orient0 just0x0 len7 b'Orient\x00'
TEXT col0x000000 (35,60) font1 height0.25 angle0 orient30 just0x0 len7 b'Orient\x00'
TEXT col0x000000 (60,60) font1 height0.25 angle90 orient0 just0x0 len7 b'Orient\x00'
TEXT col0x000000 (85,60) font1 height0.25 angle45 orient45 just0x0 len7 b'Orient\x00'
TEXT col0x000000 (110,60) font1 height0.25 angle30 orient330 just0x0 len7 b'Orient\x00'
TEXT col0x000000 (10,95) font2 height0.25 angle0 orient0 just0x0 len13 b'Courier font\x00'
TEXT col0x000000 (55,95) font3 height0.25 angle0 orient0 just0x0 len12 b'System font\x00'
TEXT col0x000000 (100,95) font4 height0.25 angle0 orient0 just0x0 len14 b'Fixedsys font\x00'
FONT 0 h0 w0 esc0 ori0 wt400 it0 ul0 so0 cs0 prec0,0 q0 pf0x22 b'MS Sans Serif'
FONT 1 h0 w0 esc0 ori0 wt400 it0 ul0 so0 cs0 prec0,0 q0 pf0x22 b'Arial'
FONT 2 h0 w0 esc0 ori0 wt400 it0 ul0 so0 cs0 prec0,0 q0 pf0x31 b'Courier'
FONT 3 h0 w0 esc0 ori0 wt400 it0 ul0 so0 cs0 prec0,0 q0 pf0x22 b'System'
FONT 4 h0 w0 esc0 ori0 wt400 it0 ul0 so0 cs0 prec0,0 q0 pf0x31 b'Fixedsys'
```

## 23-metric.dwg

Made with Windows set to metric, plot scale then typed as 10 (units to 1 cm), 24 point text.

```
scale 25.4 view 0.0 0.0 133.88429752066116 100.0
LINE col0x000000 (10,10) (60,10) type0 width0
TEXT col0x000000 (10,50) font0 height0.333333 angle0 orient0 just0x0 len7 b'Metric\x00'
FONT 0 h0 w0 esc0 ori0 wt400 it0 ul0 so0 cs0 prec0,0 q0 pf0x22 b'Arial'
```

## practice-clock.dwg

Practice piece: a clock face. The hour marks are one line, copied and turned 11 times.

```
scale 10.0 view 0.0 0.0 133.88429752066116 100.41322314049587
CIRCLE col0xff0000 (65,50) r40 type0 width2.5
CIRCLE col0xff0000 (65,50) r37 type0 width0
LINE col0x000000 (80.5,76.8468) (83,81.1769) type0 width1
CIRCLE col0xff0000 (65,50) r37 type0 width0
LINE col0x000000 (65,81) (65,86) type0 width1
CIRCLE col0xff0000 (65,50) r37 type0 width0
LINE col0x000000 (49.5,76.8468) (47,81.1769) type0 width1
CIRCLE col0xff0000 (65,50) r37 type0 width0
LINE col0x000000 (38.1532,65.5) (33.8231,68) type0 width1
CIRCLE col0xff0000 (65,50) r37 type0 width0
LINE col0x000000 (34,50) (29,50) type0 width1
CIRCLE col0xff0000 (65,50) r37 type0 width0
LINE col0x000000 (38.1532,34.5) (33.8231,32) type0 width1
CIRCLE col0xff0000 (65,50) r37 type0 width0
LINE col0x000000 (49.5,23.1532) (47,18.8231) type0 width1
CIRCLE col0xff0000 (65,50) r37 type0 width0
LINE col0x000000 (65,19) (65,14) type0 width1
CIRCLE col0xff0000 (65,50) r37 type0 width0
LINE col0x000000 (80.5,23.1532) (83,18.8231) type0 width1
CIRCLE col0xff0000 (65,50) r37 type0 width0
LINE col0x000000 (91.8468,34.5) (96.1769,32) type0 width1
CIRCLE col0xff0000 (65,50) r37 type0 width0
LINE col0x000000 (96,50) (101,50) type0 width1
CIRCLE col0xff0000 (65,50) r37 type0 width0
LINE col0x000000 (91.8468,65.5) (96.1769,68) type0 width1
TEXT col0x000000 (65,71) font0 height0.666667 angle0 orient0 just0x1e len3 b'12\x00'
TEXT col0x000000 (90,47.5) font0 height0.666667 angle0 orient0 just0x1e len2 b'3\x00'
TEXT col0x000000 (65,24) font0 height0.666667 angle0 orient0 just0x1e len2 b'6\x00'
TEXT col0x000000 (40,47.5) font0 height0.666667 angle0 orient0 just0x1e len2 b'9\x00'
LINE col0x000000 (65,50) (49,59) type0 width2
LINE col0x000000 (65,50) (82,72) type0 width1.2
LINE col0x0000ff (65,50) (65,18) type0 width0
CIRCLE col0x0000ff (65,50) r1.5 type0 width3
FONT 0 h0 w0 esc0 ori0 wt700 it0 ul0 so0 cs0 prec0,0 q0 pf0x12 b'Times New Roman'
```

## practice-boat.dwg

Practice piece: a sailing boat, drawn with the pointer, so its numbers are not round.

```
scale 10.0 view 2.192982456140349 5.411877769401039 122.0233918128655 94.91483784448587
LINE col0x000080 (29.9708,29.8246) (99.7076,29.8246) type0 width0.6
LINE col0x000080 (99.7076,29.8246) (89.7661,17.9825) type0 width0.6
LINE col0x000080 (89.7661,17.9825) (38.0117,17.9825) type0 width0.6
LINE col0x000080 (38.0117,17.9825) (29.9708,29.8246) type0 width0.6
LINE col0x000000 (61.8421,29.8246) (61.8421,89.6199) type0 width1
LINE col0xff0000 (59.9415,33.9181) (59.9415,87.5731) type0 width0
LINE col0xff0000 (59.9415,87.5731) (34.0643,33.9181) type0 width0
LINE col0xff0000 (34.0643,33.9181) (59.9415,33.9181) type0 width0
LINE col0xff0000 (63.8889,35.8187) (63.8889,79.6784) type0 width0
LINE col0xff0000 (63.8889,79.6784) (91.8129,35.8187) type0 width0
LINE col0xff0000 (91.8129,35.8187) (63.8889,35.8187) type0 width0
ARC col0xc08000 (8.04094,13.8889) r8.37427 225.707..315 type0 width0
ARC col0xc08000 (20.0292,13.8889) r8.47701 225..315 type0 width0
ARC col0xc08000 (32.0409,13.8889) r8.37427 225.707..315 type0 width0
ARC col0xc08000 (44.0292,13.8889) r8.47701 225..315 type0 width0
ARC col0xc08000 (56.0409,13.8889) r8.37427 225.707..315 type0 width0
ARC col0xc08000 (68.0292,13.8889) r8.47701 225..315 type0 width0
ARC col0xc08000 (80.0409,13.8889) r8.37427 225.707..315 type0 width0
ARC col0xc08000 (92.0292,13.8889) r8.47701 225..315 type0 width0
ARC col0xc08000 (104.041,13.8889) r8.37427 225.707..315 type0 width0
ARC col0xc08000 (116.029,13.8889) r8.47701 225..315 type0 width0
```
