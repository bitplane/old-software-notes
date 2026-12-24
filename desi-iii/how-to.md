# DESI-III: how to use it

A flat CAD program for DOS, written in Belgium. It draws lines, shapes, curves, hatching, texts and dimensions on 32 layers, and any drawing can be used as a symbol in another. It's driven by mouse, with typed positions.

These notes are from running version 6.03 of January 2011 in English. Things marked *(read)* are only from its manual. Things marked *(not tried)* are in the menus, and we didn't use them.

## Versions and terms

| Version | From | Terms |
|---|---|---|
| 2.11e, 1996 | shareware collections: `desi211f.zip` | shareware, with a trial of 20 days |
| 5.72, 2004 | the program's home page, archived in 2006, and `DESI3572.EXE` on DiscMaster | freeware. The whole package may be passed on. It may not be changed or taken apart, and its manual may not be copied |
| 6.03, 2011 | the package `desi3` of FreeDOS 1.1 | the package calls it freeware. Its manual is an older one, with the text of the shareware version still in it |

The manual is `DESI3.MAN`, a text file in the `SYSTEM` folder. It was written for version 3.11, so the pictures of the screen and some commands differ.

## Starting it

It wants a 486 or better, a mouse, expanded memory (EMS), and about 540 kB of free DOS memory.

1. Run `DESINT.EXE` once. Choose the picture size: 1 is 1024x768 in 256 colours. Say whether the screen is an LCD, look at the test picture, press Enter, and answer whether it was good.
2. It makes an empty database for the drawings. Press Enter.
3. From then on, run `DESI3.EXE` in its own folder.

Drawings don't live in files. They're in a database in the folder `DATABASE`, in projects, and are exported to files when they're needed elsewhere.

## Finding your way round

![shapes](pictures/shapes.png)

- **Top:** the drawing's name, sheet, unit, scale, grid, text style, line style and layer. Click one to change it. Then the snap buttons.
- **Left column of buttons:** aids, which are switched on and off, and zoom, sheet, undo.
- **Right column:** the commands.
- **Bottom:** the prompt, which always says what the program wants next, and the position of the pointer.

Hold the pointer over a button and its name appears.

### Mouse

| Button | Does |
|---|---|
| left | choose, place, yes |
| right | back one step, no |
| middle | the third function *(read)* |

When the pointer is a pointing hand, it's asking for an object. Click near one, and it lights up with the question "Is it the indicated LINE ?". Left is yes. Right looks for the next one.

### Top fields

| Field | What it sets |
|---|---|
| sheet | A sizes and own sizes, lying or standing |
| unit | millimetres, centimetres, metres, kilometres, inches, feet, yards, miles, and how many |
| scale | the scale factor, and a new origin |
| grid | the distance across and up |
| text | size, font, direction |
| line | width and pattern |
| layer | state and name of the 32 layers |

Lines have ten widths, and each has its own colour on the screen:

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.25 | 0.35 | 0.50 | 0.70 | 1.00 | 1.40 | 2.00 | 2.50 | 3.00 mm |
| brown | red | orange | yellow | green | cyan | blue | pink | salmon | white |

Patterns: 1 solid, 2 dotted, 3 dashed, 4 long dashed, 5 and 6 mixed, and 7 to 16 special ones that place small shapes along the line.

![patterns](pictures/special-patterns.png)

Text sizes 1 to 10 are 1.8, 2.5, 3.5, 5, 7, 10, 14, 20, 25 and 30 mm. The fonts are Roman and Oblique. The direction is 0, 90, 180 or 270 degrees, or along two points.

A layer is active (new things go there), detectable, not detectable (seen, but can't be picked) or invisible.

### Aids, left column

From the top: pointed grid, lined grid, snap to the grid, long orthogonal lines, short orthogonal lines, hold the angle, show X and Y, show length and angle or dX and dY, line text attribute, symbol text attribute, dragged rectangle or curve, zoom, drawing format, undo, undo block, several cursors.

**Long ortho is on at every start.** Lines then only go level or upright. Click it off for slanted lines.

## Positions

The pointer must be over the sheet when you type. Anything typed while it's over a button is lost.

| To give | Type or do |
|---|---|
| any place | click |
| 100 across, 50 up from the origin | `100\50` or `x100y50`, then Return |
| a distance from the last point | `xr100yr-22` |
| a length and an angle | with `<` *(read)* |
| a snap | click its button, or type its letter, then click near the object |

| Snap | Letter |
|---|---|
| nearest place on an object | S |
| end point | P |
| intersection | I |
| midpoint | M |
| division point | D and a number |
| centre | C |
| quadrant, nearest quadrant | Q and a number, K |
| angle on a circle | `<` and the degrees |
| symbol handle | H |
| perpendicular, tangent, radial | L, T, O |

## Drawing

Every command goes on until you right-click or choose another.

| Button | What it offers |
|---|---|
| Lines | from point to point, joined up. Right-click ends the row |
| Special lines | broken, intersecting, tangent, multiple, and lines that divide an angle |
| Parametric items | rectangles, polygons, fillets, circles, ellipses, dimensions, curves, hatching |
| Symbols | places another drawing |
| Texts | writes |

### Parametric items

| Menu | Use |
|---|---|
| Rectangles | "2 Opposite vertices", "Centre + Vertex" and others |
| Regular polygons | choose the number of corners, 3 to 14 or your own, then centre and corner |
| Irregular polygons | crashed the program when we tried it |
| Construction | fillets, chamfers, bevels |
| Circle arcs | 13 ways to give the circle. Then choose Circle, Arc, Sector or Segment, the begin and end, and the direction |
| Ellipses | 8 ways, then the same questions |
| Dimensions | see below |
| Curves | see below |
| Hatching | see below |

### Curves

![curves](pictures/curves.png)

Choose Single or Multiple, open or closed, and how many straight pieces go between two points. More pieces make it smoother. 0 gives plain lines. Click the points. Click the last one again to end an open curve, or the first one to close it.

### Hatching

![hatching](pictures/hatching.png)

There are two ways.

- **Closed items:** click a rectangle, polygon, circle, ellipse or closed curve, and say yes. Then set the parameters.
- **Definition of areas:** click the lines round the area, one after the other in order. Click the first one again to close it, then an empty place to go on to the parameters.

Parameters: mode (single, crossed, double, double crossed, triple, triple crossed), angle, line width, distance and shift. The distance "Full" fills the shape solid.

Don't leave a half-defined area by clicking another button. The program stopped with an error. Right-click out of it instead.

### Dimensions

![dimensions](pictures/dimensions.png)

| Kind | What it measures |
|---|---|
| Linear, Linear+ | one distance. With + you place the number yourself |
| Chained linear | a row of distances |
| Coordinate, Referenced linear | several distances from one start |
| Diameter, Diameter+, Radius | circles |
| Arrow | an arrow with a text |
| Angle, Area | an angle, an area |

The steps for a linear one:

1. Choose the rounding. `XXXXX` is whole numbers, `XXX,X` has one decimal.
2. Click the point that the levels count from, then the two points.
3. If the points aren't level or upright, choose the direction.
4. Choose the place of the text, then the level: how many rows of text away from the object, -7 to +7.
5. Choose the extension lines.
6. Press Return to accept the measured number. Anything you type is added after it.

Its arrows, text size, gap and so on are set in Tasks, DESI-III parameters, Dimensions.

### Texts

![texts](pictures/texts.png)

Give the position. A star with numbers appears. Pick where the text goes from the point: 3 starts there, 5 is centred on it, 9 ends there. 11 to 19 leave a gap of 1 mm. Then type the text and press Return.

`_` underlines the text. `:4\` in front of it sets the size. F10 draws a box round it *(read)*.

### Symbols

![symbols](pictures/symbols.png)

Any drawing can be a symbol. Its 0,0 is the point that you hold it by.

1. Click Symbols. Pick a class from the list, or "Drawing projects" for your own drawings.
2. Pick the drawing.
3. Set the scale and rotation. The mirror boxes work only when the rotation is 0. Click the box itself and not its name.
4. Click the places. It goes on until you right-click.

## Changing

| Button | What it offers |
|---|---|
| Group | makes a group, or picks one item, more items, an area, more areas |
| Split / explode | cuts items, or breaks up symbols |
| Move, Copy, Mirror, Trim, Parallels | |
| Delete | one item, more items, an area, more areas, everything outside the area |
| Change | layer, line width and pattern, symbol, attributes |

*(These are being tried. This table will be filled in.)*

## Tasks and files

Tasks is the button at the bottom right. It closes the drawing first, and everything drawn is already stored.

| Task | What it does |
|---|---|
| Edit drawing | opens a drawing, or makes a new one in a project |
| Plot / print | to paper or a file |
| Import | binary drawings, text drawings, macros |
| Export | binary, with or without the symbols that it uses, text, macros, text attributes |
| Rename, Delete | drawings and projects. Delete asks for each drawing |
| Optimize database | tidies the database |
| DESI-III parameters | language, starting values for everything above, colours, mouse, layers for texts and so on |

Exports go to the folder `FILES`. `.DIN` is the binary form, and `.ASC` the text form.

Languages in 6.03: English, Dutch, French, German, British English and Polish.

## Traps

- Long ortho is on at every start.
- The list of line patterns is off by one. Every line below the dashed ones gives the pattern in front of it. The one at 7 gives nonsense. To get number 10, choose the line of 11, and look at the picture in the top field.
- Pattern 9, "2d+a", hangs the program when it's drawn, and again when the drawing is opened.
- Dimensions hung it several times. It never did with the rounding `XXXXX`, so use that one.
- An error ends the whole program. The drawing survives, but the states of the layers don't.
- A drawing with nothing in it isn't stored.
- Importing a text file failed each time, with a data error. Use the binary form to bring drawings back.
- The text export has the wrong layers. The dates after 1999 are stars.
- The binary export stops with a message for each symbol that it can't find.
- Project codes must be unique.
- Scraps of the yellow button names can stay on the screen. They aren't part of the drawing.
