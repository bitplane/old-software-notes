# X-CAD 2000: how to work it

X-CAD 2000 release 3.1 (1995, Amiga) is two separate programs. `Xcad2000` is for flat drawings on a sheet of paper. `xcad20003D` is for wire models. Both are used unchanged, exactly as they came on the cover disk.

- Everything here was tried on the real program, except lines marked **[read only]**, which come from its help or data files.
- Positions on the screen are Amiga pixels, 640 wide by 512 high, with (0,0) at the top left.
- Pictures are in `shots/`. The feature table is `features.md`, and the sizes and running times are in `size.md`.

## 1. Setting up

On the emulator machine, in `~/tmp/xcad-learn`, on hidden display :151. From this folder here:

| Do this | What happens |
|---|---|
| `./up 2` | starts the emulator with the 2D part open on an empty A3 sheet |
| `./up 3` | starts it with the 3D part open and empty, 16 colours |
| `./p < script.py` | runs a script there with `s` = the 2D driver, then fetches pictures taken with `shot('name')` into `work/` |
| `./r 'kill -CONT $(cut -d" " -f2 pids); touch stop'` | stops the emulator and its display |

Between scripts `p` pauses the emulator, so it uses no processor time. In a running session the keys F11, Insert and Home save the memory to slot 1, 2 and 3; Page Down, End and Page Up bring slot 1, 2 and 3 back in about 2 seconds.

| Slot | Holds |
|---|---|
| 1 | 2D part just started |
| 2 | 2D part, A3 sheet, console pushed behind the drawing |
| 3 | 3D part just started, 16 colours |

To start the programs by hand from an Amiga shell:

    stack 60000
    cd SYS:X
    run >NIL: <NIL: SYS:X/Xcad2000 INTERLACE
    run >NIL: <NIL: SYS:X/xcad20003D colours 16

**Screen modes.** 2D with `INTERLACE` is 640x512 and is the one to film. Without it, it is 640x256 with coarse, tall pixels. The 2D part always has eight colours. The 3D part opens at 640x512 by itself. `LORES`, `MEDRES`, `NTSC`, `PAL` and `CUSTOM w h` also exist for 3D **[read only]**.

**A message to know about.** When the 3D part starts it prints "NO DONGLE found !" in its command window and then carries on. In the normal two-line window it has already scrolled out of sight; it only shows if that window is made taller. The 2D part shows no such message.

## 2. The 2D part

### The screen
- White sheet on black, with a red cross for the pointer.
- Title bar with the name of the drawing.
- Console at the bottom (y 413 to 497), where commands are typed and echoed.
- Red and blue status bar: layer, viewport, sheet size, units, memory.

**Best layout for film:** click the small gadget at the right of the console's title bar (632,418). The console goes behind the drawing, the whole A3 sheet shows, and the current command line stays visible underneath at y 484. Click there again to bring the console back. Error messages appear in the console's title bar, so they cannot be seen in this layout.

### How a command is built
    VERB NOUN options : positions   Return

Example: `draw circle radius 25:` then a click for the centre, then Return.

- Type only as much of a word as makes it clear. The program fills in the rest.
- `:` ends the options and starts the positions. On screen the same button is called **Action**.
- **Return** ends the command. The console says `command:` when it is ready.
- In the console, `x` means a position or shape was taken; `\` means nothing was found there.
- After picking shapes with no fixed number (move, copy, mirror, rotate, delete by window) type another `:` to go on. When a command needs exactly one shape it goes on by itself.
- **Getting out:** Ctrl-Q, or the Quit button at the top left. Ctrl-C does not work here.
- **Rub Last** at the top left takes back the last position given.
- **Undo** is `undo last`. It takes back one editing step (move, stretch, trim and so on). It does not take back drawing; delete the shape instead.

### By mouse
- Hold the **right** button for the menus: File, Draw, Text, Symbol, Dimension, Edit, Display, View, Layer, Plot, Verify. Their places are in `studio.py` as `MENU`.
- A menu pick opens a blue panel of options, with Return, Action, Rub Last and Quit at the top left. Numbers open a small keypad; press its `space` key to end the number. Choices open a list of buttons.
- During a command the right button gives other menus, for exact positions (Coor, Location) and for choosing shapes (Entity, Mask).
- `open menustrip name menus:tutorial` opens a strip of 23 buttons down the right side with the commonest commands. A beginner can draw with it without knowing any command words, and it films well.
- A circle with a radius took 12.2 seconds by mouse only and 4.8 seconds typed.

**Watch out:** the button box covers the top left corner (x 0 to 88, y 12 to 70) during a command. A click meant for the drawing there presses a button.

### Giving positions
| How | Example |
|---|---|
| Click | anywhere on the sheet |
| Typed, in millimetres from the bottom left | `x 100 50 ` (the program puts in the Y) |
| Relative to the last one | `ix 0 270 ` |
| On the grid | `select grid size 10`, then in a command `gridon ` before clicking |
| End, middle or centre of a shape | `end `, `mid `, `org ` before clicking near it |
| Where two shapes cross | `intof ` then click both |
| A whole outline | `chainent ` then click it |

On a whole A3 sheet, millimetres turn into pixels like this: across = 5 + 1.427 x, down = 457.9 - 1.427 y. In `studio.py` this is `mm(x,y)`.

A shape must be clicked within about 4 pixels. Where two shapes are close, click away from the crossing.

### Commands worth knowing (all tried)
    define sheet iso a3                        select grid size 10
    draw line: ...                             draw line rect: two corners
    draw line parallel 10: line, side          draw string: joined-up line
    draw polygon: ...   (filled solid)         draw spline: smooth curve
    draw circle radius 25: centre              draw circle radius 20 tangential: two lines
    draw arc radius 20 startang 0 endang 90:   draw ellipse major 40 minor 20: centre
    draw arrow arrowhead filled ext: ...       draw fillet radius 15: two separate lines
    draw line font style 7: ...                draw line font weight 3: ...
    draw line font width 5 filled: ...
    draw xhatch dist 4: chainent outline, chainent hole
    draw text text "WORDS" param height 12: place
    draw label arrow filled text Hole: point, corner, end
    draw dimension type horizontal: end, end, place for the figure
         (also vertical, linear, angular, diametric, radial; type them in full)
    move entity:   move entity copy:   rotate entity copy angle 45 ntimes 7:
    mirror entity copy: shapes : two points of the mirror line
    scale entity 1.6:   stretch window:   trim entity intersection:   trim entity against:
    delete entity: shape      delete entity: window corner corner :
    edit text: words      (opens a box at the bottom; OK is at 145,494)
    change font style 3 weight 3: shape        change layer layer 3: shape
    select layer layer 1                       select laycolour colour 2 layer 1
    echo layer layer 0   echo layer all        (show one layer, show all)
    define symbol name symbols:house : window corner corner : handle
    draw symbol name symbols:house param scale 0.5 angle 30 : places
    define viewport name plan scale 50 units metres : corner corner origin
    select viewport viewport plan              select viewport sheet
    zoom window: corners   zoom all   zoom up   zoom down
    measure distance / area / angle            verify entity: shape
    save drawing name drawings:test            open drawing name drawings:test
    plot iff to file    plot hpgl to file      output dxf name file.dxf    input dxf name file.dxf
    close drawing quit                         exit xcad

Layer colours: 0 black (layer 0), 2 red, 3 blue, 4 grey, 5 magenta, 6 pink, 7 green. Colour 1 is white and does not show on the sheet.

### Traps
- After a word and a space the option panel opens, and letters typed at that moment are lost. Leave about 0.2 seconds after each space. The library does this and checks the echo.
- Leave a space before the colon after a file name (`name symbols:house :`). Without it the colon becomes part of the name.
- `draw circle radius:` without a number is refused.
- A tangent circle or a fillet needs two separate lines. It cannot use two sides of one string, because the same shape cannot be picked twice.
- "Insufficient locations entered" after a rectangle or stretch is harmless. The program had already asked for the next one.
- Line spacing (`font spacing n`) is accepted but drew nothing visible. The seven line styles work.
- `input dxf` needs the whole file name with `.dxf`. Symbols read back from DXF came with a doubled outline.
- The first click can be lost when another window was active. Click an empty part of the drawing first.

## 3. The 3D part

### The screen
Black, with a red arrow. The command window at the bottom shows three rows of figures: on the left how far the view is turned about X, Y and Z, on the right where the pointer is. Below them are two lines for commands.

It draws **wire models only**. This version has no surfaces and no hidden-line removal; those belong to X-CAD 3000.

### How a command is built
    VERB NOUN options Return positions Return

This is not the same as in 2D:

- There is no `command:` prompt. A finished command shows a `:` and the next starts on a new line.
- Only letters that still fit a word are taken; others are ignored without a sound. A space completes the word.
- The first Return ends the options, the last carries the command out. A name needs a Return of its own.
- A space, not Return, ends a number at a question.
- **Ctrl-C** leaves a command.
- Asking for a `name` opens a file window. Type `norequesters` first to type the whole name on the line instead. In the window, click the File box near its top edge (y 292), or it does not take the click.
- **Undo:** `undelete all` brings back every deleted shape. There is no other undo.

### By mouse
The right button gives File, Draw, Edit, Display, Layer, Plot, Verify, Select. `select automenu all` and then the **Help** key opens a window with all the verbs. Click a verb, then a noun, then the options, and the command builds itself. It shows how a command is put together, and it films well.

### Giving positions
`xyz 0 0 60 ` is a place, `ixyz 0 0 110 ` is relative to the last one. `end ` before a click snaps to a corner. The middle of the window is 0,0,0 and one unit is one pixel at the starting zoom. X goes right, Y up the screen, Z towards you.

`Modeller.at(x,y,z,rx,rz)` in `studio.py` works out where a point of the model is on the screen, for clicking it.

### Commands worth knowing (all tried)
    echo cpl on                    shows the X, Y, Z axes
    select grid on
    select arc  then 60            smoother circles (the start value looks many-sided)
    draw line colour 5             then xyz ... ixyz ...
    draw string closed colour 7    joined-up outline
    draw circle radius 50 colour 3       draw circle radius 50 start 0 end 120
    project entity                 shapes, Return, from, to: pulls a flat shape into a solid frame
    rotate copy copies 7           then angle, two points of the axis, shapes, Return
    move copy                      shapes, Return, from, to
    scale copy                     shapes, Return, number, fixed point
    mirror copy                    two points of the axis, then shapes, Return
    change colour                  number, then shapes, Return
    delete entity / undelete all
    rotate display x 65 z 25       tilts and turns the view; good starting angles
    restore view name front        also plan, left, right, back, bottom
    set perspective on / off       set perspective pdepth -300 (nearer 0 is stronger)
    select cpl name front          draws on another plane
    zoom all    zoom window    reset display
    modify colours                 16 colours with sliders
    measure distance    verify entity    verify all count
    add xcad norequesters          brings in a 2D drawing (see below)
    draw symbol norequesters name  places a saved 3D drawing
    save drawing norequesters name    open drawing norequesters name
    save iff norequesters nowindows   the picture as an IFF file
    execute file norequesters      plays commands from a text file

### A smooth turn
**Wrong, corrected in film-problems.md: this draws only the last view unless the file starts with `select display immediate`.** A text file with one `rotate display x 72 z N ` for each degree, each followed by an empty line, turns the model round once in 3.6 seconds. A copy is `drawings/turn1`. Every 10 degrees is too quick to see (0.3 seconds).

### Bringing in a 2D drawing
Save it in 2D, start 3D, `add xcad norequesters`, name, Return, then a position for the sheet's corner. Give that position's Y with the sign turned round (for a drawing centred at 150,140 use `xyz -150 140 0`).

- A plain outline with circles on layer 0 came across complete, pulled up with `project entity` and turned. See `shots/link-1` to `link-4`.
- The practice flange, which uses layers and line styles, arrived with only 5 of its shapes. Placed symbols did not arrive.
- So draw the 2D shape for this step plainly, and test it before filming.

### Traps
- **Placed symbols vanish when perspective is on.** `explode symbol` turns them into ordinary shapes, which show.
- `verify entity` and `measure distance` give Y with the opposite sign to what was typed. Avoid showing these figures.
- Measuring prints five lines, which a two-line window hides. Make it taller with `position window graphics 0 0 0 -80 command 0 -126 0 0`. That also uncovers the start-up message.
- A pulled-up circle gets only one visible upright line, so it does not look like a cylinder.
- A saved drawing remembers the model but not the view.
- `plot hpgl` asked "Are you sure", then for an origin, and then did nothing I could see, with no file. Its module contains the message "NO DONGLE, Can't do this without one !". I ran it normally, wrote this down and left it.
- `save turbo` says "Finished" but the file is 146 bytes, so wire shapes are apparently not written.

## 4. What it draws well

**Good:** anything made of straight lines, circles and repeats. Machine parts, plates, brackets, wheels and gears, floor plans and simple buildings in 2D. In 3D, open frames and round, repeated structures: towers, bridges, bandstands, wheels, furniture.

**Poor:** faces, animals, plants, lettering as decoration, shading, anything with large areas of colour or solid-looking 3D bodies. There are only straight-edged solid fills and hatching.

Copying round a centre gives the most for one command in both parts. In the bandstand, one command drew seven of its eight sections.

## 5. The practice drawings

Both are my own subjects, drawn only with the program at normal hand speed. Nothing in them comes from the sample drawings. Pictures after each step are in `shots/practice-2d-*` and `shots/practice-3d-*`.

**2D, a pipe flange:** 36 steps, 208 seconds of work (232 with short rests). Saved as `drawings/flange.xdr`, with IFF, HP-GL and DXF copies beside it. No click or letter was lost.

| Seconds | Step |
|---|---|
| 3.0 | show a 10 mm grid |
| 14.5 | three layer colours (4.8, 4.9, 4.8) |
| 16.0 | disc, bore, raised face (6.1, 5.5, 4.4) |
| 26.9 | centre-line layer, two centre lines, bolt circle, back again |
| 4.8 | one bolt hole |
| **8.6** | **copy it round seven times** |
| 10.6 | half the side view, clicked on the grid |
| 12.7 | hatching layer, hatch it |
| **10.4** | **mirror the half** |
| 23.3 | outline layer, close the two ends, centre line of the side view |
| 36.6 | dimension layer, four dimensions (8.7, 9.2, 8.8, 6.9) |
| 26.8 | title, note and border |
| 4.4 | save |
| 9.4 | picture, plotter file and DXF (typed faster than the rest) |

**3D, a bandstand:** 15 steps, 104 seconds of work (115 with short rests). Saved as `drawings/bandstand.x3d`; it opened again correctly.

| Seconds | Step |
|---|---|
| 5.6 | show the axes, smoother circles |
| 7.8 | the floor, a circle |
| 4.5 | tilt the view |
| 9.4 | pull the floor down into a disc |
| 29.9 | one post, one rail, one piece of roof |
| **14.9** | **copy that eighth round seven times** |
| 8.2 | spike on the roof |
| 13.2 | look from the front, from above, and tilt again |
| 3.1 | perspective |
| 7.4 | save |
