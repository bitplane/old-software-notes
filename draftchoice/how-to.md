# DraftChoice 2.15: how to work it

DraftChoice (the program writes it DRAFT Choice) is a flat, 2D drawing program for DOS by Trius, Inc. The version here calls itself **2.15a** in its Get Info window; the archive is dated December 1994.

- Everything here was tried on the real program, except lines marked **[read only]**, which come from its manual or help.
- Positions on the screen are pixels of the 640x480 screen, (0,0) at the top left.
- Pictures are in `pictures/`, the scripts in `tools/`. The feature table is `features.md`, the sizes and running times are in `size.md`.

## 1. Where it came from, and on what terms

`DC215.ZIP`, from the folder `GRAPHIC` of the shareware disc [CDA no. 3](https://archive.org/details/cda-no3) (inside the disc image `CDA3.bin`). SHA-256 starts `c600e2ab` and ends `c79f0d`.

It is **shareware**, copyright 1988-1994 Trius. `LICENSE.DOC` allows use for a trial of up to 30 days. After that the user must buy a registered copy or stop, but may keep copies and pass them on. The papers allow handing out the evaluation copy in the US and Canada only. The licence forbids taking the program apart. The manual may not be handed out in print.

The unregistered program is complete as far as I could see. It reminds you in one way: at every start a window says "UNREGISTERED COPY!" and how many times this copy has been used. `READ.ME` says printed output carries an "Unregistered" watermark. The plotter (HPGL) and PostScript files I made had none. The Epson printer output could not be judged: see the traps.

## 2. Setting up

DOSBox-X with a plain VGA PC does it: `machine=svga_s3`, 486, `cycles=fixed 25000`, picture doubled to 1280x960. The settings are in `tools/dc.conf`.

**Installing** takes 25 to 40 seconds. Put the unpacked archive on A:, then:

1. `A:` and `INSTALL`, then F10 to go on, and Esc at the choices that follow.
2. A name, then the number 99723 (the installer itself gives this number to shareware users), a key, and Y.

It lands in `C:\DC215`. Start it with `cd \dc215` and `dc`.

**Starting.** Press **C** (Continue) at the reminder window. Enter chooses Register instead and opens an order form. On the very first start the File menu then opened by itself, and came back until File, New was used. Later starts go straight to an empty sheet.

**First settings worth making**, once:

| Do | Why |
|---|---|
| File, Config, Default: ASPECT to 1, then Image, All | It starts at 1.10, for the screens of the time. On square pixels circles look squashed |
| File, New: A4, unit mm, **SI = Paper 1** | Choosing SI sets Paper to 10 mm; put 1 for a sheet at full size |
| Units: FIX 2 | With FIX 0 the windows show rounded sizes |
| File, Config, Save | Keeps the sheet, scale, aspect and decimals. Tested by starting again |

`DC /ES=NN` gives 800x600 screens on some cards **[read only]**, as are the other start switches.

## 3. The screen

Grey drawing area on black. From top to bottom (`pictures/practice-shed.png`):

- **Menu line** (y 6): File 38, Draw 86, Edit 134, Alter 186, Image 243, Option 302, Symbol 366, Measure 434, Leader 502, and the drawing's name at the right. During a command the prompt stands here instead.
- **Button strip** (y 31): LAYER 20, layer name 85, layer colour 148, then I 178, O 197, S 216, A 235, coordinates 262, calculator 287, grid 311, Pk 341, Wn 364, + 387, − 410, undo 441, perpendicular 463, arc direction 486, buffer 509, zoom in 533, zoom out 555, ALL 579, last view 602, help 624.
- **Icons down the right** (x 622): line 58, box 83, circle 108, arc 133, polygon 158, Bezier 183, complex line 208, spline 233, text 258, dimension 283, coordinate label 308, radius 333, diameter 358, leader 383, arrow 408, boundary 433.
- **Bottom line** (y 462): position (F2 switches between absolute and relative), scale, number of objects found.

## 4. Giving commands

Three ways, and they mix freely:

- **Red letters.** `D`, `L` is Draw, Line. This is by far the quickest.
- **Mouse** on the menus. The program moves the pointer to the first item by itself when a menu opens.
- **Icons** on the right for the 16 commonest drawing commands.

| Key | Does |
|---|---|
| Left button or Enter | yes, take this point |
| Right button or Esc | finished, or back one step. First to the menu the command came from, then to the main line |
| F1 | help on the present command |
| F2 F3 | coordinates, calculator |
| **F4** | switches choosing between Pick (Pk) and Window (Wn) |
| F5 | switches between adding (+) and taking away (−) while choosing |
| F6 F7 F8 F9 F10 | grid, isometric, straight lines only (ortho), snap, attach |
| Shift-F1 | undo, one step at a time, several times |
| Shift-F2 Shift-F3 | perpendicular, direction of arcs |
| Alt-A to Alt-E | play macro 1 to 5 |

**Positions** can be clicked or typed:

| Typed | Means |
|---|---|
| `20,20` | that place, from the lower left corner |
| `r50,0` | 50 to the right of the last point |
| `p` `b` `t` | polar, bearing, traverse |
| `c` | close the shape |

**Choosing objects.** Edit and Alter commands ask for objects. Click each one (the little box must touch the line), or F4 and two corners for a window. **Esc ends the choosing** and the command goes on.

**On the A4 sheet at full size** (1:1, aspect 1) millimetres turn into pixels like this: across = 4.4 + 2.086 x, down = 444.6 − 2.086 y.

Answers come fast. Nearly everything I tried took under 0.3 seconds.

**Drawing to scale.** File, New asks how many drawing units go on how much paper. With Dwg Units 20 and Paper 1, everything is typed and measured in real millimetres and the sheet is 1:20. The practice shed was drawn this way, and its dimensions read 2000 MM and 1700 MM by themselves. A4 then holds 5400 x 3800 mm. Text and arrows are in real sizes too: 100 mm high letters come out 5 mm on paper.

**Grid and snap** (Option, Grid) make mouse clicks exact. X and Y are the dots, H and V the snap. With snap at 50 mm every click in the shed landed on a round number.

## 5. The commands

There are 86 items in nine menus, plus sub-menus and set-up windows. Pictures: `pictures/menu-*.png`, and `pictures/window-*.png` for the windows. **[R]** marks what was only read or only opened.

### File
New, Load, Save, Xtract (export), Import, Plot, Erase (deletes a file), Config, Get Info, OShell **[R]**, Quit.

- **Saving:** F, S, F, type the name, Enter, O. If the name exists it asks "Replace File?", answer Y.
- **Xtract:** DCH (part of a drawing: choose objects and a reference point), PIC, BSAVE, SYMBOLS, PCX, FONT, WPG, VALUE. **There is no DXF.** PIC, WPG, VALUE and SYMBOLS ask nothing; PCX asks whether to reverse black and white; BSAVE asks for a window.
- **Import:** DCH, PIC, ASCII, VALUE, HPGL, SYMBOL, PCX, SPCX, FONTS, WPG.
- **Plot** to a file: choose the device in the list (HP7470 for HPGL, or Postscript), Output Port File, **click the name field**, type the name, OK, Go. Both gave good files.
- **Config:** Printer (53 kinds), Colors **[R]**, Output, Serial **[R]**, Default, Save.

### Draw
| Command | How |
|---|---|
| Line | points one after another; Esc ends |
| Box | two corners |
| Circle | set-up: Radius, Diameter, 3 Points or Ellipse; then place |
| Arc | C,P1,P2 (centre, start, end, going clockwise); Calc (radius and two angles, from the east, clockwise); Tan (four points on two lines) |
| Text | set-up (height, width, angle, line space, left/centre/right/fitted, font 1 or 2), then place and type. Enter starts a new line, Esc ends |
| Polygon | set-up: number of sides, up to a rosette; centre and corner |
| Bezier | start, end, then the control point |
| Complex | set-up: Line, Spline, Freehand or Tape. Tape asks for its width first. `c` closes |
| Param | formulas in t. `9*COS(2*t)*COS(t)` and `9*COS(2*t)*SIN(t)` with 72 steps draw a four-petal flower |

### Edit
Copy (repeats until Esc), Move, Erase (asks; Y), Scale, Rotate (angle, then the centre; + turns counter-clockwise), Xtend, Array (Linear, Circular, Volume, Path), Mirror (flip or make a second one), Trim, Break (line and circle), Offset.

### Alter
Text, Style, Fill, Hatch, Units (gives a dimension another unit: 50.80 MM became 2.00 IN), Corner (fillet, chamfer, meet), Explode, Rubber, Warp, Complex (Modify, Double, Join, Control), Tween, Align, Layer.

**The order is not the same everywhere:** Fill and Hatch ask for the pattern first and the objects second. Style and Layer ask for the objects first.

### Image
Update (redraw), Window, Last, Pan (shows only a line while you drag), Double, Half, Zoom, All, View and Set (named views; a view called SHED was kept and came back).

### Option
Grid, Toggle, Attach, Fill, Hatch, Style, Units, Macro, Refs, Layer.

- **Toggle, MARK off** takes the small crosses off the drawing. Do this for a clean picture.
- **Toggle, BWON** makes the screen black and white. Animation needs it.
- **Attach** snaps to corners; middle, tangent, reference point and closest also exist **[R]**.
- **Fill:** about 45 patterns, opaque or see-through. **Hatch:** 13 kinds. **Style:** 14 line kinds, and thickness None, Slim, Thick, Fat.
- **Layer:** 256 layers (the manual says 128), each with a name, a colour out of 16, visible or not, protected or not.
- **Macro:** records up to five. A macro that draws a box plays in an instant.
- **Refs:** six kinds of reference mark.

### Symbol
Use, Make, Delete **[R, only opened]**, Explode, Reset **[R, only opened: it asks "Discard symbol library?"]**, Font **[R]**, Animate.

- **Make:** choose the objects, end with Esc, give the reference point and a name of up to 8 letters.
- A symbol takes the layer and the colour of the place where it is used, not of its parts. Alter, Layer moves it to another.
- **Use:** shows a list with small pictures; choose one, set scale and angle, place it. Repeats.
- Symbols are saved in the drawing. A library is a `.SYM` file, written by Xtract, SYMBOLS.
- **Animate** plays symbols one after another as frames.

### Measure
Dimension (ends Notch, Delta, Wire, Half, Slash or Msg; laid Parallel, Ordinate or Horizontal), Coordinate, Radius, Diameter, Angle, Arrow, Mark, Boundary, Query (Length, Angle, Area, Object).

- **Boundary** puts the width and height dimensions on whatever is in the window. The best trick in this menu.
- **Query, Object** lists layer, style, fill, width, points, length and area. A box is reported as COMPLX with 4 points.
- Dimension text takes the present text size.

### Leader
Line, Slant, Horizontal, Vertical, Balloon, Flexlead: click the tip, then the end. Balloon asks for the radius first, then the tip and the centre.

## 6. Things that lose work

1. **Load and New throw away an unsaved drawing without a word.** Tested.
2. **Quit** only asks "Exit to DOS". It does not say that the drawing is not saved.
3. **Measure, Angle can leave a broken helper line in the drawing**, with ends far beyond any sheet. It did so all three times I could check, with different points and after loading the drawing afresh. Image, All then shows an empty screen at a scale like x 195301199320000000, and the drawing looks lost. It is still there: Image, Window with typed corners (`0,0` and `270,190`) shows it again.
   - **To get rid of it:** Edit, Erase, window, with a typed window that covers only the stray line, then Y, then Image, All. Windows of `1E20,-900` to `1E35,900`, and once `-1,0.0001` to `1,0.0004`, caught it.
   - Save before using Angle. Check with Image, All afterwards.
4. **Balloons are not saved.** They show on the screen, but are gone after Save and Load.
5. **Thick and Fat outlines can hang File, Xtract, PIC and the HPGL plot**, for good. The status line stops (31% and 44% in my drawings), no key helps, and only restarting the PC does.
   - A Thick box did it at both sizes I tried (40x20 and 17x13 mm), the first alone on an empty sheet. A Fat box did it at 17x13 and not at 40x20. With both small boxes erased, everything exported.
   - PostScript stopped with a Thick box, and with a box of width None. Without all three it wrote its file in 27 seconds.
   - Circles and complex lines can do it too. PIC stopped on a Fat circle of radius 15 mm, on Thick and Fat ones of 40 mm, and on an open Fat polyline. A Thick circle of 15 mm, a Thick open polyline, and single lines of any thickness were fine.
   - The covered wagon, with its Fat and Thick wheels, stopped PIC, and stopped PostScript at 15%.
   - WPG, VALUE and SYMBOLS were fine with all of these in the drawing.
   - Xtract, PCX finished too, but saved the wrong part of the screen, with noise in it. This was in DOSBox-X.
   - Draw such a frame as four Thick lines, and save before exporting.
6. **New** keeps the layer names but resets their colours, and clears the symbols.

## 7. Other traps

**Pointer and keys**
- Clicking Wn on the strip during a command, or leaving the pointer on the strip, makes typed positions dead until the mouse is back in the drawing. Use F4.
- In a list of patterns or styles, letters jump and may choose at once. In the Fill window the letter S picks SOLID and closes it. Set See-Thru and Opaque with the mouse.
- Windows with a YES button want `Y`. In the Radius and Diameter set-up `O` means Outside, not OK.

**Commands that go on when you press Esc**
- Esc in Mirror's window still flips the object.
- Esc at Array, Path "Identify Reference point" still makes the copies, in the wrong places.
- Esc at Plot's Clip question still writes the file.

**Editing**
- Align: the letter O chooses "vertical: none" (the red o). Click OK.
- Rubber and Warp take one window and no Esc. Rubber does not stretch boxes or complex lines until they are taken apart with Alter, Explode.
- Complex, Double spoils the first corner of a closed box, and gives a spike on joined shapes.
- Tween from a circle to a square gives twisted shapes.
- Break on a circle takes away the part clockwise from the first point.
- Trim of a line that ends exactly on the boundary leaves a stub without length.
- Freehand: lift the pen (Enter) before Esc, or a long tail is drawn to the pointer.

**Files**
- Plot, Output Port: F only sets the button. Click the name field at (330,246) before typing, or it says "Creation Error". Enter in this window can switch on Clip Window.
- **Epson printing on a metric sheet gives nothing.** The Plot window says "190.00 = 7.48 MM", which looks like a mix-up of inches and millimetres. Four files for the Epson FX80, portrait, landscape and both sizes, held 15 dots each. So the watermark could not be seen. HPGL and PostScript came out full size.
- The device list starts in the middle. HP7470 is the first of 53, Postscript the last.
- Exports write over an old file without asking. (WPG was seen to do it.)
- VALUE writes only lines and corner points, in metres. Circles, arcs and text are left out. PIC and WPG keep text as text. HPGL uses one pen for everything.
- Import DCH keeps real sizes, takes the present sheet's layer colours, and **Undo does not take it back**.
- Import ASCII only lists `*.PRN` and a few others.
- Import SPCX of a 16-colour screen picture gives garbage. A two-colour PCX works, and becomes an object that can be scaled.
- Import PCX is only a picture behind the drawing. The next redraw removes it.
- Import WPG comes in tiny, at the lower left corner.

**Looks**
- Esc during a redraw stops it, and the objects not yet drawn are missing from the screen. They are not lost: Image, Update brings them back.
- **Text in font 2 is not shown when you open a drawing after starting the program afresh**, until the font is brought in again: File, Import, FONTS, Secondary, `NFONT.FOT`. After File, New and then Load, the letters came out as scribble instead. A Load alone, in a session where the font is already in, keeps them. The text is always still in the file. A plot made without the font leaves it out.
- **Fills and lines mix with the colours under them.** Solid dark grey on solid white stays white. A bitmapped fill such as BW75% does show there.
- After a zoom, a point typed outside the view can leave the cross on the button strip, where the program takes no keys, not even Esc. A right click gets you out.
- Line width None is meant to be invisible in print. On the screen the box is drawn with very fat sides after loading.
- An imported SPCX picture changed colour from one redraw to the next (yellow, red, magenta, green), whatever its own layer was.
- Query, Object names hatches wrongly: a box with Horiz hatching is called Cross.
- A see-through or solid fill over a hatch shows the hatch in mixed colours. The shed's door looks like boards because of this.
- After choosing or exporting, dotted bits stay on the screen until Image, Update.
- After the Symbol window the layer's colour box turns white. The drawing is not harmed.
- The Snap and Grid buttons do not light up when set in the Grid window.
- Small circles look eight-sided on the screen.

## 8. Good on film

Warp (a shape bent into an envelope), Array Volume and Circular, Rubber, the symbol list with its small pictures, Boundary dimensions, fills, macros, Query Object, a big zoom, and the isometric cross. Slow or dull: the set-up windows, layer names and colours, export and plotting.

## 9. Driving it by script

`tools/studio.py` moves the pointer and types like a person, and reads the program's letters from the screen to know where it is. `tools/testsheet.py` draws one of every kind of object with it, and `tools/shed.py` the practice drawing. `python3 studio.py test` checks the driver from a cold start. `tools/dchlist.py` lists what is in a saved drawing. The other files start the emulator on a hidden display (`boot.sh`, `up`), run a script (`p`, `pp`) and fetch pictures (`get`).

- Function keys must be sent as raw key codes. `xdotool` sent F-keys as Alt plus the key.
- Let the screen settle before reading a button's state. Read too early, F4 was pressed the wrong way.
- Freeze the emulator with SIGSTOP between scripts. It carries on after SIGCONT.
- `studio.py` needs a file `font.b85` with the shapes of the PC's screen letters. It is not in this repo. To make one, show all 256 characters in the emulator, photograph them and pack the 8x16 bitmaps with zlib and base85.
