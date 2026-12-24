# PC-Draft-CAD 3.06g: how to work it

PC-Draft-CAD is a flat, 2D drawing program for DOS by Natural Software. The version here calls itself **3.06g** on its first screen; its files are dated 1 to 6 March 1993.

- Everything here was tried on the real program, except lines marked **[read only]**, which come from its manual, help or read-me files.
- Positions on the screen are pixels of the 640x480 screen, (0,0) at the top left.
- Pictures are in `pictures/`, the scripts in `tools/`, our own drawings in `drawings/`. The feature table is `features.md`; sizes and times are in `size.md`.

## 1. Where it came from, and on what terms

`PCD306G1.ZIP` from [archive.org](https://archive.org/details/PCD306G1_ZIP), 357,764 bytes. Two older ones are on DiscMaster: 3.03 (1990) and 2.05 (1989).

It is **shareware**, copyright 1988-1993 Natural Software. The manual lets anyone copy the disk as it is, and give it to others for trial use. Whoever keeps using it after the trial must pay $65. No length is given for the trial, and there is no counter. The first screen says UNREGISTERED VERSION and waits for a key. Nothing seemed to be switched off.

The registered version came with more programs, which the shareware one doesn't have **[read only]**: a DXF reader, a WPG reader, the GEM Draw writer, a report of the drawing's contents, and more libraries.

## 2. Setting up

DOSBox-X with a plain VGA PC does it: `machine=svga_s3`, 486, `cycles=fixed 25000`, picture doubled to 1280x960. The settings are in `tools/pc.conf`.

**Installing:** put all the files in one folder, run `BBSINST`, and press a key. It takes a few seconds. It makes the folders `DWG`, `FON`, `LIB` and `MAC`, tests the screen and writes `START.BAT`. That runs `VGADRV` (the screen driver), `DRAFT3`, and `VGADRV /U`.

**Starting:** `START`, then any key at the first screen.

A drawing can be named on the command line: `DRAFT3 DWG\HOUSE.DWG` **[read only]**.

## 3. The screen

Grey drawing area, blue menu line at the top, blue panel at the right (`pictures/screen.png`).

- **Menu line** (y 8): F1 Help, F2 Draw, F3 Object, F4 File, F5 View, F6 Option, F7 Element, F8 Print, F10 Quit. The text grid is 80 x 30 letters of 8x16 pixels.
- **Panel** (x 560 to 640, y 16 to 384), from the top: drawing's name, layer's name, object's name, `C:` (how far an arrow key moves), Grid, Snap, Autodraw, Text, Fill, X and Y of the cursor in drawing units with the distance from the base point below each, width and height of the view, view number, free memory.
- **Colours:** black is the current object, blue the other objects, yellow the last or chosen element. They say nothing about how it prints. Elements have no colours of their own.
- Small dots stay behind at old end points until a redraw (F5 R).

The first view is 2560 x 1920 units from (14720, 13024), so 1 pixel is 4 units.

## 4. Giving commands

Three ways:

- **One key**, for example `L` for a line. By far the quickest.
- **Function key and letter**, for example `F2` `L`. The letter works at once, without Enter. Some commands are only here.
- **Mouse.** The left button opens the Draw menu at any time, or the menu under the pointer at the top of the screen. The right button is Enter. Both together are Esc.

Most drawing goes: put the cursor at the start, press the key, move to the end, press Enter.

| Key | Does | | Key | Does |
|---|---|---|---|---|
| A | arc below half a turn | | Alt-A | arc above half a turn |
| B | box | | Alt-B | set the base point here |
| C | circle | | Alt-C | next mouse pointer shape (arrow, corners, cross) |
| D | dimension | | Alt-D | set the drawing's extents |
| E | ellipse | | Alt-E | jump to the end of the element |
| F | flash the element | | Alt-F | fill with a pattern |
| G | next element | | Alt-G | element before **[read only]** |
| H | cursor to the middle | | Alt-H | cursor to the object's origin |
| I | circle through 3 points | | Alt-J | nearest object |
| J | move the element here | | Alt-L | double line |
| K | full-screen cross | | Alt-M | jump to the middle of the element |
| L | line | | Alt-N | new layer |
| M | joined-up lines | | Alt-O | next object |
| N | new object | | Alt-P | panel on or off |
| O | move one end | | Alt-U | bring back a deleted element |
| P | pan | | Alt-X | measure areas |
| Q | quick move (type a position) | | Alt-Y | next layer |
| R | find the nearest element | | Alt-Z | cursor to the base point |
| S | arrow keys move 1 pixel | | Ctrl-V | smooth curve |
| T | text | | Shift-F1 to F10 | view 1 to 10 |
| U | delete the element | | Alt-F1 | menu line on or off |
| V | cut the element in two here | | digits | set how far an arrow key moves |
| W | zoom to a box | | Enter | repeat the last command |
| X | make two lines meet | | F9 | clear the drawing |
| Y | bent curve | | F10 | quit |
| Z | zoom by a number | | F1 | help |

## 5. Positions

- The panel shows drawing units. X goes right, **Y goes down**. The whole space is 32768 units each way. One unit is 1/16 inch until the scale is changed (F6 E).
- **`Q` types an exact position**, as a distance from the base point, X first and then Y. It works while a line is being pulled out.
  - The fields start with the present distance, and typing goes over the old figures. **Press Ctrl-End first** to clear a field, or old digits stay behind.
  - **Each field counts only after Enter.** Esc then goes on to Y.
  - In feet and inches there are three fields. The last, for 16ths, holds two characters, so -13 becomes -1. Decimal inches (F6 U D, precision 4) has one field and no such trouble, and is quicker.
- A new program start has the base point at (16000, 13300). It is saved with each view. `Alt-B` moves it.
- **Opening a menu moves the cursor to the nearest pixel.** At the first view, that is up to 2 units off. For exact places use the single keys, a closer view, or multiples of 4 units.
- **Snap** (F6 S) puts each point on the nearest grid dot. The dots are at whole multiples of the spacing from 0,0, not from the base point. With a grid of 12 pixels, a whole plan was drawn by mouse with nothing typed. The cursor itself still moves freely. **Snap doesn't work for everything:** the origins of new objects and copies, and the points of dimensions, stayed where the mouse was, so a wall of 120 was measured as 119.5. Press **Alt-S** first: it puts the cursor on the grid once, also while a dimension is being pulled. With it at both ends the figures came out exact. Or type the place with `Q`.
- **Shift**, held down while a line is pulled, keeps it level or upright.

## 6. Drawing

| What | Steps | Notes |
|---|---|---|
| Line | start, `L`, end, Enter | Enter again starts another from where the cursor is |
| Joined-up lines | start, `M`, point, Enter ... Esc | one element, up to 64 lines **[limit read only]** |
| Smooth curve | start, `Ctrl-V`, point, Enter ... Esc | goes through the points, but stops a little short of the last one, on paper too. **With only three points nothing shows.** Use four or more. The small square at the first point isn't printed |
| Box, ellipse | corner, `B` or `E`, corner, Enter | an ellipse shows as a box while it is pulled |
| Circle | centre, `C`, any point on it, Enter | |
| Circle through 3 points | point, `I`, point, Enter, point, Enter | kept as an ordinary circle |
| Arc | centre, `A`, first end, Enter, other end, Enter | the first end sets the size. `Alt-A` for more than half a turn |
| Bent curve | end, `Y`, other end, Enter, the point that pulls it, Enter | the curve doesn't reach the third point |
| Double line | start, `Alt-L`, end, Enter, then two numbers 0 to 3 for the ends | set the gap first with F6 D |
| Parallel line | put the cursor where it should start, F2 P | copies the last line at once |
| Text | place, `T`, words, Enter, angle, Enter, size, Enter | size 1 is about 5 inches at the first scale. Turns go anticlockwise |
| Dimension from two places | first place, `D`, `H` or `V`, `C`, second place, Enter, place for the line, Enter, size, Enter | the figure writes itself |
| Dimension of a line | choose the line, put the cursor **where the dimension goes**, `D` `H` `E`, size, Enter | the manual has this in another order |
| Pattern | corner, `Alt-F`, corner, Enter, choose the pattern, Enter | needs a library or an object. `LIB\PATTERN1.LIB` has 14 patterns. The names run down two rows and then on to the right: Right goes to the next column, Down to the other row |

**Double line ends** (`pictures/double-line-ends.png`): 0 both lines stop at the end, 1 the first line runs on and the second stops short, 2 the other way round, 3 both stop short. "Over" and "short" are half the gap. With them, corners of walls meet neatly. The first line is the one on the left as you look from the first end to the second. For an exactly upright line, 1 and 2 change places. The program keeps every double line from left to right, and doesn't swap the two numbers if you drew it the other way.

**Line style and width** are set beforehand (F6 L, F6 W), and stay until changed. Styles 1 to 7: solid, long dashes, dots, dash and dot, medium dashes, dash and two dots, short dashes. On the screen, only straight lines and boxes showed them. Circles and arcs stayed solid. Widths show on everything.

## 7. Elements: changing one line

The commands work on the current element, the yellow one. Choose it with `R` (nearest to the cursor, only in the current object) or `G` (next).

| To | Do |
|---|---|
| Delete, bring back | `U`, `Alt-U` |
| Move the whole line | cursor to the new place, `J`: the nearest end goes there |
| Move one end | cursor near it, `O`, new place, Enter |
| Make two lines meet | choose one, `X`, choose the other with `G` or `R`, Enter. Lines grow or shrink to the crossing |
| Cut in two | cursor on the line, `V` |
| Start exactly at an end or middle | `Alt-E`, `Alt-M` |

Deleted elements are gone once the drawing is saved and loaded again.

## 8. Objects

A drawing is made of objects, which are groups of elements. This is the main idea of the program. One object can be placed many times, each time with its own turn and size, and a change to one changes all of them.

| To | Do |
|---|---|
| Start a new object | cursor at its origin, `N`, name (up to 8 letters), Enter |
| Choose one | F3 P and its name, `Alt-O` (next), `Alt-J` (nearest) |
| Place another copy | cursor to the place, F3 C |
| Copy that can be changed by itself | cursor to the place, F3 L, new name |
| Move | cursor to the new place of the origin, F3 M |
| Turn, size | F3 R and degrees (anticlockwise), F3 S and a factor. Only this copy |
| Stretch | F3 T, pull the lower right corner, Enter. All copies |
| Mirror | F3 X left to right, F3 Y top to bottom. All copies |
| Move the origin | cursor, F3 O |
| Remove a copy | F3 E, Y. The object stays in the file, and F3 P puts it back |
| Make an object of loose elements | corner, F3 G, other corner, Enter, name. The origin is the second corner |
| Save all objects as a library | F4 O S |
| Use a library | F4 O L, then F3 A. Only one at a time: the next F4 O L asks whether to erase it |

F3 commands leave the cursor on a whole pixel, see section 5.

**The database window**, F3 D (`pictures/database.png`), shows and changes every figure: name and scale of the drawing, layer, object with its place, size and turn, and the element with its coordinates. Tab goes to the next part, Enter to the next field, PgUp and PgDn to the one before and after. It opens only after something has been drawn. Up and Down change the element's kind, among point, line, double line, box, circle, arc and ellipse. That is the only way to draw a single point.

## 9. Layers

- `Alt-N` makes a layer. It asks for the layer's name and then for the name of its first object. `Alt-Y` goes to the next layer.
- To hide one: F3 D, Tab to the layer, PgUp or PgDn to the right one, Enter to the Status field, **Up for OFF, Down for ON**.
- A layer has a name and is shown or not. It has no colour, and drawing goes to the layer in the panel.

## 10. Views

| To | Do |
|---|---|
| See everything | F5 A. It uses the extents, so it can show too much. Part of the drawing can lie under the panel; Alt-P takes the panel away |
| Zoom to a box | corner, `W`, corner, Enter |
| Zoom by a number | `Z`, number. **Below 1 comes closer, above 1 goes away.** 2 doubles the width shown |
| Move the view | `P`, pull, Enter |
| Centre on the cursor | F5 C |
| Go to another view | Shift-F1 to Shift-F10. Each remembers its place and size, and all ten are saved in the drawing |
| Redraw | F5 R |

F5 V asks for a view's number, but counts from 0: 3 gave view 4.

## 11. Options (F6)

| Letter | Sets |
|---|---|
| A, T, F | drawing again after each change; texts; patterns: on or off |
| R | the screen's proportions. 1 is right for VGA |
| S, G | snap; grid. G asks for the spacing and turns the grid on, and off the next time |
| W, L | line width, line style |
| D | gap of the double line |
| U | units: feet and inches, metric, decimal inches, decimal feet, then how fine. In the last three, give 2 to 4 for the decimals. With the 16 left over from the fractions, Enter does nothing |
| C | twelve colours of the screen; left and right change them. **Alt-R puts back the program's own colours, a dark blue sheet with a grey panel**, not the ones it started with |
| E | the drawing's scale: inches in one unit. **Clear the field first**: .125 typed over 0.0625 became .12525, and every dimension was wrong |

In metric, one scale unit is **10 cm**: at scale 0.125, 200 units are 2.50 m.

The windows for the grid, line width and gap have a field each for feet, inches and parts. They stay open after the last one, until Escape.

The settings are kept in `DRAFT3.CFG`, not in the drawing. So the same drawing can show its dimensions in feet or in metres. The file is written on leaving the program, and holds the colours, and whether snap is on. The next F6 S then turns snap **off**. Keep a copy of the first `DRAFT3.CFG` to get back to the start.

## 12. Files (F4)

| Letter | File |
|---|---|
| D | drawing, `.DWG` (not AutoCAD's) |
| F | letters, `.FON`. S is there too, but wasn't tried. All text in the drawing changes, after a redraw |
| O | library, `.LIB` |
| M | recorded keys, `.MAC` |
| C | CAVE, `.CAV`: the drawing as text |

Then S or L, and the name. Press Home and Ctrl-End first to clear the old name. Down puts `*.LIB` (or the like) after a folder name, and Down again shows the files in it.

- **Type the ending.** Saving as `T1` made a file called `T1`.
- Saving over a file asks "overwrite old file [Y/N]" after the name.
- Loading asks "Erase current drawing [Y/N]" before the name, even when all is saved.
- **Check a font's name before Enter.** After a name that doesn't exist, some letters were damaged, and after a second try the program stopped answering. The five fonts load well: SIMPLEX (thin), DUPLEX, SANS, TRIPLEX (heavy), SCRIPT.
- **CAVE loses things:** joined-up lines and smooth curves lose their points, and then spoil the extents. Hidden layers come back shown, and the views are gone. A text with a semicolon in it breaks off there, and what comes after it is lost. In a mirrored object, two lines came back wrong. A drawing whose smooth curve was in a placed object hung the program when it was read back, both times. Reading a CAVE file **adds** it to the drawing that is open, so clear first.
- **Don't save an empty drawing that you've just opened.** The program hangs, and the file grows without end. Draw something first.
- **A library file holds only the objects of the current layer** (checked with three layers). Saving over an older, longer library leaves the end of the old one in the file.

## 13. Printing and other formats (F8)

F8 O sets it up, F8 P prints. A separate small program does the work:

| Type device (F8 O T) | Writes |
|---|---|
| `HPGL-DRV.EXE` | HPGL for plotters. Set a paper with F8 O C, such as `HPSF-A.CFG` |
| `WPG--DRV.EXE` | WordPerfect Graphics, real shapes and not a picture |
| `HPLJ-DRV.EXE` | LaserJet, a picture in dots |
| `DOT--DRV.EXE` | dot matrix printers. `EPSON120.CFG` and others set the kind |

- F8 O D is where it goes: `LPT1`, or a file name. If the file is there, it asks before writing over it.
- **It prints only what the current view shows** (the manual says so too). The first try left out a whole layer that was outside the view.
- F8 O S is the size on paper: 4 was used for the WPG files.
- F8 O P draws the edge of the paper over the drawing.
- F8 O O chooses upright or sideways. **[seen, not used]**
- Layers that are off aren't printed.
- GEM Draw needs `GEM--DRV.EXE`, which only came with the registered version, so it couldn't be tried. The DXF reader is the same.

**Cost report,** F8 C: put names and prices in `OBJCOST.DAT`, a text file with an object's name on one line and its price on the next. It counts how often each object was placed, and writes a list with totals to F8 O D. At the DOS prompt, `OBJCOST DWG\NAME.DWG` shows the same list on the screen. Copies that only decorate the sheet are counted too. It worked at once, and is a nice surprise in such a small program.

## 14. Recorded keys (macros)

F4 M S and a name starts recording, `%` ends it. F4 M L plays it from where the cursor is. Moves by arrow keys are recorded, so the size depends on `C:` when it is played, unless the recording sets it.

The file is plain text and can be written in an editor: letters are themselves, `^H ^P ^K ^M` are the arrows up, down, left, right, a new line is Enter, `%` is the end. This one draws a triangle:

```
25l^M^M^M
l^P^P
l^K^K^K^H^H
%
```

There is more, for showing messages and waiting for a key **[read only]**.

## 15. Help

F1 lists the keys. With a menu open, F1 explains the line under the bar.

## 16. By mouse

The left button opens the Draw menu, move to the command, right button chooses it and also sets each point. The pointer stands in the menu while it is open, and **jumps back** to its place in the drawing afterwards. At the top of the screen, the right button opens the menu under the pointer. The mouse's way across the screen is squeezed: the 640 pixels it can move become the 560 beside the panel. For speed, keep one hand on the keys: point with the mouse, press the letter, set the points with the right button.

## 17. Traps

- Every field that opens with a value in it is typed **over**, not replaced. Home, then Ctrl-End, then type.
- After F9 on an empty drawing no question comes, so the Y for "yes" starts a bent curve.
- The pattern list starts with an empty name, which is the first, nameless object. The one you want may be a line lower than you think. Choosing the wrong one fills the area with it.
- F3 C (copy) and the other menus put the cursor on a whole pixel.
- A new object begins with an invisible point at its origin.
- The panel hides the right eighth of the view.
