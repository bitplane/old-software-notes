# DANCAD3D files: what we found, against the page `dancad3d-drawing`

From files that DANCAD3D 2.5G ("for release February 1991") saved for us from drawings with known positions. `dcread.py` reads all five kinds.
Ten drawings (484 lines) and an empty one were saved as 3D-Quick, Real-3D, text and element set. The four agree line by line, to 0.0000001. The program opened every file again and saved the same numbers.

## Where the page is wrong

| The page says | What we saw |
|---|---|
| 2D: "Y goes down, unlike in the text file" | Y goes down in all of them, the text file too. y -0.75 is above y 0 in the program's drawing editor, and the text file has -0.75. The 2D file has the same y, times the scale |
| 2D: attributes are "1, 1, 0, 0 and two bytes that are the same in the whole file" | Six bytes: colour, width, end shape, style, and two that aren't used. 1, 1, 0, 0 is only the default. See below. The last two were 0 in ours, 52 53 in both `DEMO3*.2D` and 255 180 in `HOOKUP1.2D`. That they're leftovers is a guess |
| Text: two of the ten numbers are "normally 0" | They're the end shape and the style |
| `.3d` is a 3D-Quick file | It can be 3D-Quick, or "Real-3D", the older versions' kind, under the same ending |
| "The program could write DXF" | It does, through a plotter driver: flat, only LINE, all on layer 0, no colours, whole numbers |

## Answers to the page's open questions

### 3D-Quick, `.3d`, and each numbered `.3de` (checked)

| Offset | Size | Contents |
|---|---|---|
| 0 | 2 | number of lines, n, low byte first |
| 2 | 126 | leftovers from the program's memory, among them bits of the file's name. Not needed |
| 128 | 6n | x of all starts |
| then | 6n each | y of all starts, z of all starts, x, y and z of all ends |
| 128 + 36n | n each | all colours, all widths, all end shapes, all styles |

The size is 128 + 40n. The numbers are the same 6-byte reals as in the 2D file. It's in columns, not line after line, so a reader that takes six numbers at a time gets nonsense.

There's no mark at the start. Test the size against n.

### Real-3D, `.3d` (checked)

n as a 6-byte real, then 36 bytes for each line (x y z, x y z), then 6 attribute bytes for each line. The size is 6 + 42n. It's the 2D file with z.

### Element set, `.3de` (checked)

`NAME001.3DE`, `NAME002.3DE` and so on, one 3D-Quick file for each element, and `NAMESET.3DE`: three 6-byte reals for each element, the centre that it turns about. The name is padded with zeros to five characters, so TEXT gives `TEXT0001.3DE` and `TEXT0SET.3DE`. The set file has no count. Its size is 18 for each element.

### The attribute bytes (checked by setting each in the program's menu)

| Byte | Meaning |
|---|---|
| colour | -127 to 127 as a signed byte. On EGA, 1 blue, 2 green, 3 cyan, 4 red, 5 magenta. 0 isn't drawn. The text file has the unsigned value, 250 for -6 |
| width | 0 to 255 |
| end shape | 0 equal, 1 tall, 2 wide, 3 right, 4 left. 16 more for a round pen, else it's square |
| style | 0 solid, 1 dotted, 2 dashed, 3 dots and dashes, and 8 times the spacing of 0 to 31 |

### Axes (checked)

x to the right, **y down**, **z towards you**. That's a left-handed system. Turn the sign of y for an ordinary one with y up. A height above the ground is a negative y.

- The top view shows positive z at the bottom, and the side view is from the right, with positive z at the left.
- Plotter output (DXF, HP-GL, PostScript, DANPLOT) has y up, so the paper looks like the screen.
- An old sample agrees: `DANPLOT.ASC` in the archive has a word in it, and that reads the right way up only with y down.

### Curves (checked)

There are none. Circle, arc, lathe, smoothed curve, letter and dimension all become short lines, and nothing tells which lines belong to a circle. A 24-sided polygon starts at x plus the radius and goes towards +y, clockwise on the screen.

### From 3D to 2D (checked with seven views, to 0.0000001)

The program turns about z first, then y, then x (degrees a, b, c for z, y, x):

- z: x' = x cos a + y sin a, y' = y cos a - x sin a
- y: x' = x cos b + z sin b, z' = z cos b - x sin b
- x: y' = y cos c - z sin c, z' = y sin c + z cos c
- then, with a distance d, x and y are multiplied by |d| / (|d| - z). The sign of d made no difference. 1E18 means no perspective
- then the shift is added, and all of it is multiplied by the scale

At a scale of 240, a 2D file is in 1/240 inch. At a scale of 1 it's in the drawing's own units. The file doesn't say which.

### Text file (checked)

- The first line also has a comment in braces with the file's name, before `ENTER`. An empty drawing is saved with the line of ten zeros too.
- After the ten zeros come a few lines of macro that put the centre back when the file is run.
- Numbers are rounded to 9 or so digits.

### Pixel files, `NAME.1`, `NAME.2` ... (checked for EGA)

28,000 bytes, 640 by 350, one bit for each dot, no head. A picture drawn in colour loses everything that isn't in the lowest bit of the colour, such as green and red.

### Dates

The program's start screen says "Copyright (c) 1986-1990" and "for release February 1991". The page has 1987 and 1990.

## Not tried

- Files from versions before 2.5G, other than its own Real-3D.
- Pixel files of the other video modes.
- Font files and alias files.

## From the finer test set (1 January 2027, `testdata/fine`)

- **Nothing new in the layouts**: `data/dcread.py` read all 56 new drawings in every format as it was.
- **Text file numbers are cut to about 10 characters**, sign and point included: `0.96592582`, but `-0.7071066`. Allow 1e-7 against the binary files.
- **Sines are good to about 7 figures**: a polygon or a turn is off by up to 3e-7 from the exact value. Typed numbers come back to about 1e-12.
- **Nothing says the unit.** Drawn with a world scale of 9.449 (millimetres), a line of -25 to 25 holds -25 and 25.
- **A deleted line or element leaves no trace.** A 5-line element has size 128 + 5*40. Elements are renumbered.
- **A symbol is a copy.** A `.3d` loaded twice gives two elements of their own lines, with no name or link.
- **Join** (`JOIN_ELEMENTS 1 2`) puts the second element's lines first.
- **Window** adds the part inside as a new element and keeps the old one (the macro command; by keys it asks whether to erase it).
- **Hole** is made of four windows (above, below, left, right of the box), joined. Lines are cut where the box's sides, carried on, cross them,
  so lines outside the box come in pieces too: a grid of 10 lines gave 20.
- Window and Hole cut to within about 0.00005 inch at scale 240: -0.6 came out as -0.599966.
- **Accented letters** (code page 437, Å é ñ ü) make no lines with `DANCAD3D.FON`.
- DXF: thick lines are many strokes (width 8: 17 to 68 lines for one), and lines are cut at the sheet's edge (x 0 to 1920, where 960 is x 0).
