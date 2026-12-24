# DESI-III: how to use it

A flat CAD program for DOS, written in Belgium. It draws lines, shapes, curves, hatching, texts and dimensions on 32 layers, and any drawing can be used as a symbol in another. It's driven by mouse, with typed positions.

These notes are from running version 6.03 of January 2011 in English. What differs in 5.72 is at the end. Things marked *(read)* are only from its manual. Things marked *(not tried)* are in the menus, and we didn't use them.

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

Lines have ten widths, and each has its own colour on the screen. There, every line is one pixel wide whatever its width. A plot uses the table in the first plot window, which gives each of the ten widths a plotter pen, the thickness of that pen and the width to plot. As it comes, several widths share a pen. The colours:

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.25 | 0.35 | 0.50 | 0.70 | 1.00 | 1.40 | 2.00 | 2.50 | 3.00 mm |
| brown | red | orange | yellow | green | cyan | blue | pink | salmon | white |

Patterns: 1 solid, 2 dotted, 3 dashed, 4 long dashed, 5 and 6 mixed, and 7 to 16 special ones that place small shapes along the line.

![patterns](pictures/special-patterns.png)

Text sizes 1 to 10 are 1.8, 2.5, 3.5, 5, 7, 10, 14, 20, 25 and 30 mm. The fonts are Roman and Oblique. The direction is 0, 90, 180 or 270 degrees, or along two points.

A layer is active (new things go there), detectable, not detectable (seen, but can't be picked) or invisible.

### Aids, left column

Each is switched on and off with a click. From the top:

| Aid | What it does |
|---|---|
| pointed grid | dots. It refused a grid of 1 mm with the whole sheet in view: "THE WINDOW IS TO LARGE FOR THIS GRID !" |
| lined grid | lines, every 10 mm with a grid of 1 |
| snap to the grid | on at the start |
| long ortho, short ortho | keep lines level or upright |
| hold the angle | *(not tried)* |
| show X and Y | shows the position |
| show length and angle, or dX and dY | shows the distance from the last point |
| line text attribute, symbol text attribute | open a menu: show or hide the attributes, and ask for them while drawing *(not tried)* |
| dragged rectangle or curve | *(not tried)* |
| zoom | opens the zoom menu |
| drawing | *(not tried)* |
| undo, undo all | undo takes back one step for each click. Undo all *(not tried)* |
| multicursor | *(not tried)* |

**Long ortho is on at every start.** Lines then only go level or upright. Click it off for slanted lines.

### Zoom

| Zoom | What it does |
|---|---|
| Window | click two corners |
| Drawing limits | fits the drawing to the screen |
| Refresh | draws the screen again |
| Pan, Zoom factor, Screen division | *(not tried)* |

## Positions

The pointer must be over the sheet when you type. Anything typed while it's over a button is lost. Esc clears the line and gives you the pointer back.

| To give | Type or do |
|---|---|
| any place | click |
| 100 across, 50 up from the origin | `100\50` or `x100y50`, then Return |
| a distance from the last point | `xr50yr20`, or `xr50` alone. Only in numerical mode |
| a length and an angle | `d80<45`. Only in numerical mode |
| a snap | click its button, or type its letter, then click near the object |

**Numerical mode:** type `n` and Return. The prompt then ends in a colon, and a yellow box with X and Y comes up at the bottom left. `m` and Return goes back to the mouse. With the mouse on, a relative position is ignored without a word, and the place of the pointer is used.

Positions are in the unit and scale of the drawing, from its origin.

**Areas:** when a command asks for an area, click both corners. With a typed second corner it picked only some of the objects inside. An area takes everything that it touches, and its corners go to the grid when the snap is on.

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
| Lines | one line at a time: its beginning, its end, then the beginning of the next. To join lines, give the end point again |
| Special lines | see below |
| Parametric items | rectangles, polygons, fillets, circles, ellipses, dimensions, curves, hatching |
| Symbols | places another drawing |
| Texts | writes |

### Parametric items

| Menu | Use |
|---|---|
| Rectangles | "2 Opposite vertices", "Centre + Vertex" and others |
| Regular polygons | choose the number of corners, 3 to 14 or your own, then centre and corner |
| Irregular polygons | crashed the program when we tried it |
| Fillets, chamfers and bevels | see below |
| Chained compound items | see below |
| Circle arcs | 13 ways to give the circle. Then choose Circle, Arc, Sector or Segment, the begin and end, and the direction |
| Ellipses | 8 ways, then the same questions |
| Dimensions | see below |
| Curves | see below |
| Hatching | see below |

### Special lines

| Line | How |
|---|---|
| Broken | *(not tried)* |
| Intersecting | through a point, across another line *(not tried)* |
| Tangent | touching a circle or two *(not tried)* |
| Multiple lines | several parallel lines in one stroke. Good for walls and pipes |
| Angle division | lines that split an angle *(not tried)* |

For multiple lines, type the distances of the lines from the one that you'll draw, with `\` between them and a colon in front of a line's width: `-5:2\-0.5`. Then choose Linear or Incremental, and click the two ends.

### Fillets

![A fillet, and chains](pictures/fillet-and-chains.png)

1. Choose Fillets, then Single.
2. Pick the type (arc up to 90 degrees, or more) and the radius.
3. Click the two lines, near the ends that meet.

The lines are cut back and an arc joins them.

**Chamfers and bevels end the program.** It stops with "run-time error F6311" as soon as you choose "the length" or "the distance to X". It did so every time.

### Chained compound items

These join lines and arcs into one object. Choose Open or Closed. "With deletion" removes the originals, and otherwise they stay under the chain. Click the parts in order. Click the last one again to end an open chain, or the first one again to close it.

### Curves

![curves](pictures/curves.png)

Choose Single or Multiple, open or closed, and how many straight pieces go between two points. More pieces make it smoother. 0 gives plain lines. Click the points. Click the last one again to end an open curve, or the first one to close it.

### Hatching

![hatching](pictures/hatching.png)

There are two ways.

- **Closed items:** click a rectangle, polygon, circle, ellipse or closed curve, and say yes. Then set the parameters.
- **Definition of areas:** click the lines round the area, one after the other in order. Click the first one again to close it, then an empty place to go on to the parameters.

Parameters: mode (single, crossed, double, double crossed, triple, triple crossed), angle, line width, distance and shift. The distance "Full" fills the shape solid. It puts the lines 0.05 mm closer than their width. With a wide pen that shows as stripes on the screen, where the lines are thin: with pen 7, choose a distance of 0.5 instead. Zoomed in, every fill shows its lines.

Don't leave a half-defined area by clicking another button. The program stopped with an error. Right-click out of it instead.

### Dimensions

![dimensions](pictures/dimensions.png)

| Kind | What it measures |
|---|---|
| Linear, Linear+ | one distance. With + you place the number yourself |
| Chained linear | a row of distances |
| Coordinate, Referenced linear | several distances from one start |
| Diameter, Radius | circles: rounding, click the circle, place of the text, then the text |
| Diameter+ | *(not tried)* |
| Arrow | an arrow with a text |
| Angle | rounding, both legs, a place for the arc, inside or outside angle, extension lines |
| Area | *(not tried)* |

The steps for a linear one:

1. Choose the rounding. `XXXXX` is whole numbers, `XXX,X` has one decimal.
2. Click the point that the levels count from, then the two points.
3. If the points aren't level or upright, choose the direction.
4. Choose the place of the text, then the level: how many rows of text away from the object, -7 to +7.
5. Choose the extension lines.
6. Press Return to accept the measured number. Anything you type is added after it. The prompt also takes tolerances, as `\+0.1\-0.2` *(read)*.

Level 1 is 10 mm from the object, plus the gap. Each further level is 7 mm more with small text, or 10 mm with text of 3.5.

While it asks for the place of the text, keep the pointer on the sheet. The program hung once when the pointer went off to a button there.

Its arrows, text size, gap and so on are set in Tasks, DESI-III parameters, Dimensions.

### Texts

![texts](pictures/texts.png)

Give the position. A target of rings and lines appears, and asks which side of the point the text goes. Click up and to the right of the middle, and it starts there. In the middle it's centred, and up and to the left it ends there. The outer ring leaves a gap of 1 mm. In the files these places are numbers: 3, 5 and 9, and 11 to 19 for the outer ring. Then type the text and press Return.

`_` underlines the text. `:4\` in front of it sets the size. F10 draws a box round it *(read)*.

### Symbols

![symbols](pictures/symbols.png)

Any drawing can be a symbol. Its 0,0 is the point that you hold it by.

1. Click Symbols. Pick a class from the list, or "Drawing projects" for your own drawings.
2. Pick the drawing.
3. Set the scale and rotation. The mirror boxes work only when the rotation is 0. Click the box itself and not its name.
4. Click the places. It goes on until you right-click.

## Changing

Most of these ask for an object with the pointing hand, then "Is it the indicated ... ?". After an area, a list lets you add or remove single objects before going on.

| Button | How |
|---|---|
| Move | click the item, then its new place |
| Copy | Single or Multiple, the item, the new place, then the number of copies. They make an evenly spaced row. Click the new place, or use Group: each time that the place was typed, a second copy came up somewhere else. A copy stays on the layer of its original |
| Mirror | set "Around a line" or "Around a point" and whether to erase the originals, Ok, click a line that's there as the mirror, then the items |
| Trim | to a point, to an item, or to each other |
| Parallels | through a point, or at a distance. Click the line, the side, then the two ends on the endless line that appears |
| Split / explode | a gap in a line, a gap between two points, break a line, or explode into parts |
| Delete | one item, or everything in an area, and others |
| Change | layer, line width and pattern, and others |
| Define | shows what's stored of an item: layer, centre, radius, length round it, surface |
| Group | see below |

- An item that's moved to another layer vanishes if that layer is switched off. At first, all layers but the active one are.

### Group: turned copies and wheels

![Turned copies](pictures/turned-copies.png)

Group copies, turns and scales many objects at once. To make a wheel with twelve spokes:

1. Draw one spoke.
2. Click Group, then Area, and click two corners round the spoke.
3. Give the origin: the middle of the wheel, such as `300\210`.
4. In the window, tick Translate, Copy, Rotate and Repeated. Set the number of copies to 11 (Other) and the angle to 30. Click Ok.
5. Type the new place, a hair beside the origin: `300.001\210`.

With exactly the same place as the origin, or without Translate, nothing is copied. The hair doesn't show, but it's in the file.

To turn copies round a point, choose One area even for a single object. One item doesn't ask for the origin, and turns the copies round the object's own point. To put one copy somewhere else, One item is the safer choice: click the object, tick Translate and Copy, and type the new place of the marked point. The copy goes to the active layer. An area sometimes missed the object inside it, or took the one beside it, and we don't know why.

While an area is being stretched, stay on the sheet. When its corner ran off to the edge, neither button ended it, and the program had to be started again.

When shapes with fills lie on top of each other, the copies can come out in the other order, with the top one below. Draw them side by side, or copy the lower one first.

Undo takes back one copied object at a time.

Draw the spoke first and the circles after it. A box round a spoke catches every circle that passes through it too, and those would be copied as well.

![Practice wheel](pictures/practice-wheel.png)

## Tasks and files

Tasks is the button at the bottom right. It closes the drawing first, and everything drawn is already stored.

| Task | What it does |
|---|---|
| Edit drawing | opens a drawing, or makes a new one in a project |
| Plot / print | to paper or a file, see below |
| Import | binary drawings, text drawings, macros |
| Export | binary, with or without the symbols that it uses, text, macros, text attributes |
| Rename | an old project and name, and the new ones *(not tried)* |
| Delete | drawings and projects. It asks for each drawing |
| Optimize database | makes a new database and moves the drawings into it *(not tried)* |
| DESI-III parameters | language, starting values for everything above, colours, mouse, layers for texts and so on |

Exports go to the folder `FILES`. `.DIN` is the binary form, and `.ASC` the text form.

An export doesn't write over a file that's there. Give a new name.

### Plotting to a file

The plot windows have a bar that moves with the mouse, and no pointer.

1. Choose Plot/print drawings. The table shows ten pens and the plotter, "HPGL-II ... to : FILE" at first. Move the bar down to "OK, no modifications any more" and click.
2. Click the empty first row. Choose the project and the drawing, then Ok.
3. The row shows the sheet and a letter for each layer: `P` is plotted, `I` isn't. Only the active layer had a `P` at first. To plot more, move the bar sideways to LAYERS and click, then click the layers in the list, and Cancel. Then move the bar to OK and click.
4. Type a file name such as `WHEEL.PLT`, press Return, and click Ok.

The file goes to `FILES`. It's HPGL, with 40 units to the millimetre. An upright sheet is turned on its side. Printing to paper is *(not tried)*.

The plot of the round window had the fills of its circles, but the closed curves came out empty. The right button doesn't close the plot windows. To get out, click OK twice without choosing a drawing.

### Macros

The Macro button places a macro object from a class, or writes one out as single items. Macros are written as text files, imported, and use the letters of the manual's small language, such as `l` for a line. *(not tried)*

### Languages

Languages in 6.03: English, Dutch, French, German, British English and Polish.

## Traps

- Long ortho is on at every start.
- The list of line patterns is off by one. Every line below the dashed ones gives the pattern in front of it. The one at 7 gives nonsense. To get number 10, choose the line of 11, and look at the picture in the top field.
- Pattern 9, "2d+a", hangs the program when it's drawn, and again when the drawing is opened.
- Dimensions hung it several times. It never did with the rounding `XXXXX` and the pointer kept on the sheet.
- Chamfers, bevels and irregular polygons end the program.
- After you break off a group or a list of multiple lines, an invisible window can stay. If nothing reacts, click where Cancel was. If circles stop drawing, leave the program and start it again.
- A relative position such as `xr50` does nothing useful until you're in numerical mode.
- An error ends the whole program. The drawing survives, but the states of the layers don't.
- A drawing with nothing in it isn't stored.
- Importing a text file failed each time, with a data error. Use the binary form to bring drawings back.
- The text export has the wrong layers. The dates after 1999 are stars.
- The binary export stops with a message for each symbol that it can't find.
- Project codes must be unique.
- Scraps of the yellow button names can stay on the screen. They aren't part of the drawing.

## Version 5.72

It starts and runs. On the first start of `DESI3.EXE` it asks for the picture size, shows a test picture, and makes its database. We drew two lines with typed positions, and exported them.

- There are no projects. A drawing has only a name, up to 16 characters.
- The right button doesn't close menus. Choose Cancel.
- The list of parametric items is shorter: polygons, circles, ellipses, dimensions, curves, hatching and chains.
- The export menu is the same. The files are an older kind: `DESI-III-BIN-V07` and `DESI-III-ASC-V06`. Version 6.03 writes V08 of both.

Whether 5.72 can read the files of 6.03 is not tried.
