# CC-SURVeyor 4: what our surveys say about the files

Compared with `formats/c/cc-surveyor-coordinates.md` as it stood on 24 December 2026. 17 surveys of ours, saved, opened again after a restart, plotted, and exported as DXF and HPGL (`../../testdata`), and on 1 January 2027 a second set of small ones (`../testdata/fine`). `read_cc.py` beside this page reads them.

## Disagreements with the page

None of its statements turned out wrong. It leaves these open, or says less than we now know:

1. **Line type numbers.** 1 continuous, 2 dashed, 3 hidden, 4 center, 5 phantom, 6 dot. Checked: a layer was set to each type by its name on the screen, and the number read from the `.lay` file. The DXF "by object" names 5 PHANTOM.
2. **`.set` files.** Seen now. See below.
3. **"A byte 1A can stand at the end."** Only the sample that comes with the program has one. The 17 files saved by this version have none.
4. **"Only points that have one are listed"** is right, but a missing height can't be told from a height of zero. A height typed as 0 and no height at all are both written `0.000`. The program takes 0 as no height: the DXF has no height text for such a point. If the point has a height but no description, the description is written as `0`.
5. **`.tic` pairs count from 0.** The page found that from the samples, against the manual. Checked now with the program: we wrote a net and contours with pairs that count from 0, CC-PLOT drew them right, and its DXF joins the right points. The first pair in the file is `0,1` and the DXF line goes from the first tic to the second.

## The two main questions

**Which column is north?** The second column of `.ccc`, after the point number, is north and the third is east. Checked in three ways:

- `points`: point 2 is 150 more in the second column, and stands straight above point 1 on the screen. Point 3 is 80 more in the third, and stands to the right.
- The program asks for Northing first and Easting second, and writes them in that order.
- The DXF has the third column as x (group 10) and the second as y (group 20), for all points of all 17 surveys, to 0.000001. The HPGL plots agree within two plotter steps of 1/1016 inch.

`.tic` is the other way round: east, north, height. Checked with the DXF of `contours`.

**How is a bearing counted?** No file holds a bearing. They are only typed and printed. On the screen a bearing is an angle from north or south towards east or west (N12.3045E), written degrees, point, two digits of minutes, two of seconds. With the Azimuth toggle it goes clockwise from north, 0 to 360. Checked: azimuth 200 for 100 ft goes from 1000,1000 to 906.0307,965.7980. For seconds with decimals, the digits go on after the seconds.

## `.ccc`

Checked:

- Text, CRLF. Numbers have 8 decimals for coordinates and 3 for heights.
- Character set is code page 437: é is the byte 0x82 (`ptaccent`).
- Typed fields are cut at a fixed width, and further typing overwrites the last place. Descriptions hold 12 characters (`ABCDEFGHIJKLMN` is stored as `ABCDEFGHIJKN`), layer names 9 (`Ab c,d-123456` became `Abcd-1236`), and a coordinate 12 (`9999999.12345678` became `9999999.1238`).
- Spaces and commas that are typed into a description are dropped (`a,b;"c" d` is stored as `ab;"c"d`). Quotes and semicolons stay.
- Points are written in the order of their numbers, not of entry. A deleted point leaves no trace, and lines to it go with it.
- Drawing a line between two points that already have one adds nothing, in either direction. The file keeps the first direction.
- A curve whose two radii differ isn't stored (`curveune`, 50 and 80).
- Lines are always written as pairs: `1`, `2`, `-1`, `2`, `3`, `-1`. A chain of lines is never kept as one, not even one drawn in one go. The sample does the same.
- Curves follow `-999`, each on one line: start, centre, end.
- The curve goes the short way. A curve typed as 200 degrees to the right comes back as 160 degrees on the other side, and no longer fits the lines next to it. At exactly 180 degrees the screen and HPGL took one side and the DXF the other.
- Curve and line order is the order of drawing. A line between other points isn't removed when one is drawn on top of it.
- Descriptions have up to 12 characters. Spaces that are typed are left out.
- Point numbers go from 1 to 99 in the shareware version. The registered one has 4000 (read only).

Guess: the first line `4,0,0` begins with the program's version. All of our files and the sample have it.

## `.lay`

Checked:

- `NET` and `CONTOUR` have 1 and 1 in all 17 of ours, which CC-COGO saved. The sample has 6 and 2. Those are also CC-PLOT's own settings, so it probably writes them when it saves (guess).
- Ranges are `first , last , layer`. They are split where a number isn't used: points 1 2 3 5 7 give `1,3`, `5,5` and `7,7`.
- A line is on the layer of its first point.

Colours aren't in the file. On the screen they belong to the layer number: 1 blue, 2 green, 3 cyan, 4 red, 5 magenta, 6 brown, 7 white. Points are in the bright shade (yellow for brown) and lines in the dark one. The DXF "by object" gives layer 3 colour 4 and layer 4 colour 1.

## `.set`

Written when a plot is made. Text, one setting on a line, `NAME,on , pen`:

- `CROSS`, `PTNO`, `ELEV`, `DESC`, `LINE`: the parts of a plot, with pen 0. Then the seven layers by name with pens 1 to 7, then `NET`, `CONTIC`, `CONTOUR` with pen 8.
- `-1` is on and `0` is off. Checked: `CONTROL  , 0 , 1` after that layer was switched off.
- Then `PenOption`, `Scale`, `PenTextHt`, `PlotSize`, `PrTextHt,-1`. Scale is feet per inch. PenOption 2 is a plotter with many pens (the first number after a part's on/off flag is then its pen), 3 is one pen. PlotSize 1 is an A sheet, 2 B, 5 E and 6 a user's own size, whose two sides aren't in the file. PenTextHt is the lettering height in inches. The view rotation and the choice of HPGL or DM/PL aren't in the file.

## `.ccx`

Export and import. One point on a line, `number,north,east,height,description`, with 8 decimals for coordinates. Checked with one file, out and in again. The manual says that -999999 stands for no height (read only). Lines and curves aren't in it. It was read into an empty survey.

## `.net` and `.tic`

We wrote these by hand, since the contour module isn't in the shareware version. Our files were read without complaint, so this is checked as far as reading goes:

- `.net`: `first , second` point numbers of the `.ccc` file on each line. No end mark.
- `.tic`: `east,north,height` lines, `-1,-1,-1`, then pairs counted from 0.
- The DXF puts contours at whole multiples of 10 on a layer of their own, CONTINDEX (one case: 20, with contours 2 apart).

## `.dxf`

- Only an ENTITIES section. No header, tables or layers list. Layers are named after ours with an ending: `CONTROL-PT`, `-PTNO`, `-ELEV`, `-DESC`, `-LINE`.
- POINT, TEXT, LINE and ARC. The net and contours are 3DLINE, and tics are POINT with a height.
- "By layer" writes no colours or line types. "By object" adds `62` for the colour and `6` for the line type.
- A point without a description still gets a TEXT, with only spaces in it.

## `.plf`

- HPGL: starts with `ESC.(;`, `ESC.I512;;17:`, `ESC.N0;19:`, then `IN;SC;LT;VS20;`. 1016 steps to an inch, origin in the middle of the sheet. Points are single `PA` with symbol mode `SM+`. Text is `LB`, ended by byte 3. Curves are short lines, about 4 to 5 degrees each.
- Houston Instruments: DM/PL, `;: AHO P1 EC1 L0 V10 ET03`. 1000 steps to an inch, and the numbers start from the corner.
- HPGL line types: dashed `LT3,1.6`, hidden `LT2,0.4`, center `LT5,2.4`, phantom `LT6,2.4`, dot `LT1,0.2`.

## Not known

- Files of the contour and balancing modules, apart from `.net` and `.tic`.
- `.set` for sheets C and D, and for a plotter with a pause for pen changes.
- How many lines a file can hold (see below).- A `.ccc` file with more than 99 points, or from another version.

## Too many lines

99 points with 178 lines, typed with Draw lines, were all drawn on the screen. The saved file (`lineover`) has 177 line entries, the first 72 of them made of the wrong numbers and one of them `12611,80`, and binary bytes in the descriptions of points 1 to 12 (they look like point numbers as 16-bit words, so the line list seems to have run into the descriptions). The program said nothing. Opened again, the file gives points without lines, heights or descriptions. 90 lines with 99 points are saved correctly (`many99`). The limit wasn't looked for.

## CC-PLOT and 99 points

CC-PLOT, opening `many99` (99 points with heights and descriptions, 90 lines), shows and exports only 86 points and 79 lines: 1 to 7, 32, 33 and 96 to 99 are missing from the screen and from both kinds of DXF. CC-COGO shows them all. So a DXF from CC-PLOT is not proof of what a full file holds.

## Numbers too big for their field

Seen with point 1 at N 9999999.1238, E 8888888.5, height 9999.999 (`ptlarge`). The `.ccc` is right. The `.ccx` is not: `1,C%99999.12380000,C%88888.50000000,C%99.999,LARGE`, with the first two characters of each number replaced by `C%`. In the `.dxf` the POINT is right, but the label heights `C%000.00` stand for 10000.00, and one text position reads `%10000001.12380`, which isn't a number.
