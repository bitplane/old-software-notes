# NorthCAD-3D 4.2: how to work it

NorthCAD-3D is a DOS program for wire models in three dimensions, from 1987 to 1991. This is the shareware version, 4.2, of April 1991. It has one drawing tool, the straight line, and it's worked wholly by keyboard.

- Everything here was tried on the real program, except lines marked **[read only]**, which come from its manual or its help screens.
- Pictures are in `pictures/`, our drawings and their list in `drawings/`, the scripts in `tools/`. The feature table is `features.md`, sizes and running times are in `size.md`, and the file layout is in `file-format.md`.

## 1. Where it came from, and on what terms

`ncad3d42.zip`, 134 KB, from the disc [Best of PC Windows Shareware 1.0](https://discmaster.textfiles.com/browse/6087), in `pc/zipped/dos/cad_cam`. Two other copies were compared, `northc42.zip` and `ncad3dj.lzh`. All three hold the same 15 files with the same program, SHA-256 `3094b8fb`...`7425ae4`. `ncad3dj.lzh` isn't newer.

The program's own words, under Shareware and Registration: it "is a Shareware program that you may copy and distribute freely to your friends and associates". Clubs, bulletin boards and shareware sellers may pass it on too. It asks for no payment to go on using it, has no trial period, and never nags. Registering cost $79.95 and brought a different, much larger program, **version 8**. That one wasn't shareware, and wasn't looked for or used.

What version 8 added **[read only]**: circles, arcs, polygons, curves, surfaces, pulling flat shapes up into solids, hidden lines, shading, perspective, text, copy and mirror, objects and groups, a mouse, plotters and printers, and DXF, HPGL and PCX files. **None of it is in 4.2.**

## 2. Setting up

DOSBox-X with a plain VGA PC does it: `machine=svga_s3`, 486, `cycles=fixed 25000`. The settings are in `tools/nc.conf`. There's no installer.

1. Copy the files to a folder, for example `C:\NC`, and make a folder in it for drawings.
2. Copy the `.N3D` files into the drawings folder. **NORTHCAD.N3D must be there**, as new drawings start as a copy of it.
3. Start `NORTHCAD` from its own folder.
4. **File Directory Configuration**, and type the drawings folder, 2 to 40 letters. It comes set to `B:`.
5. **Graphics Mode Configuration**, and VGA.
6. **Save Current Configuration**, Yes. This goes into NORTHCAD.CFG.

| Mode | Screen | Colours |
|---|---|---|
| CGA/MCGA | 640x200 | white on black |
| EGA | 640x350 | 16 of the 64 EGA colours |
| VGA | 640x480 | 16 of the program's own 64 colours |

All three work. VGA is the one to film.

The list shows this century's years wrongly (`12/24/<6`), which does no harm. "0 Bytes Free" after a save means that DOSBox-X's disk looks too big. `-freesize 100` on the mount cures it.

## 3. The screen

`pictures/main-menu.png`: six lines, chosen with Up, Down and Return.

**3D Modeling** opens the list of drawings (`file-list.png`), 21 on the screen at once. Pick one with Up, Down and Return, or press **F1** to type a name. A name that exists opens that drawing. A new name starts a new one. Escape goes back.

The drawing screen (`model-menu.png`) has:

- a line for messages at the top
- the drawing at the left, about 550 by 460 pixels
- the menu at the right, with two small arrows on the chosen line
- X, Y and Z of the cursor, the number of the next line, the unit and the drawing plane below that

The Model Menu can be left with Main Menu only. It asks "Return To Main Menu...", with Cancel chosen first. **It doesn't say if the drawing hasn't been saved.**

## 4. Every command

### Model Menu

| Line | Does |
|---|---|
| XYZ VP | turns the view |
| MOVE | opens the Move Menu, for the whole drawing |
| SCALE | opens the Scale Menu, for the whole drawing |
| LINES | draws |
| SNAP-PT | takes the cursor to the nearest end of a line |
| COLORS | opens the Colors Menu |
| PICK LN | chooses one line, to change its colour |
| ERASE LN | erases one line |
| ERASE ALL | erases everything, after asking. The settings stay as they are |
| SAVE FILE | saves, then waits for a key |
| VIEW MENU | opens the View Menu |
| MAIN MENU | leaves the drawing, after asking |

With no lines yet, Move and the full screen views say "Need drawing data for this command".

### View Menu

XYZ VP again, **FULL SCRN** (without the menu), **PLAN VIEW** (top, front, right and the 3D view at once), **DP B&W** (black lines on light grey, full screen), **PAN-ZOOM**, and Model to go back. Any key ends the full screen ones.

### Colors Menu

| Line | Does |
|---|---|
| COLR-BACK | background, 0 to 15. The drawing area only |
| COLR-FORE | gives one of the 15 colours another of the 64 palette numbers. Left and Right go through them, and the drawing changes as you go. Return keeps it, Escape puts the old one back |
| NEW COLOR | colour for the lines you draw next, then back to the Model Menu |
| CHG LINE | changes the colour of the line that was last chosen with Pick Ln |
| COLR BARS | shows all 16 as bars |

Colour 0 is always black. The program uses 13 for its frame, 14 for headings and 15 for menus, so changing those changes them too.

### Move Menu

Left, Right, Forward (towards you), Backward, Up, Down. 200, 500, 1000 or Specify (1 to 3000) set how far. Scale and Model leave.

### Scale Menu

Smaller and Larger do it. .99, .95, .75, .50 or Specify (.1 to .99) set how much. All Sides, Height, Width or Length set which way. Everything shrinks and grows from 0,0,0.

**Larger isn't the opposite of Smaller.** With .50, Smaller makes 1000 into 500, and Larger makes 1000 into 1500. Seen in the saved numbers.

## 5. Keys

| Key | Does | Where |
|---|---|---|
| F1 | two pages of help. Return turns the page, Escape leaves | everywhere |
| F2 | back to your own 3D view. The plane went back to Front-Back each time, whatever it was before | everywhere |
| F3, F4 | left view, right view | everywhere |
| F5, F6 | top view, front view | everywhere |
| F7 | nothing. It's for perspective in version 8 | |
| F8 | axes on or off | everywhere |
| F9 | types the drawing unit, 1 to 500, or the degrees for a turn, 1 to 45 | while drawing or turning |
| F10 | draws the screen again | everywhere |
| F11 or O | distances from the last point, or real positions. R after the numbers means distances | while drawing |
| F12 or T | small cross, or lines across the whole space | while drawing |
| D | next drawing plane: Front-Back, Top-Bottom, Left-Right | while drawing |
| . | snaps to the nearest end of a line | while drawing or picking |
| P or Z | pan and zoom | everywhere |
| Escape | leaves the command | everywhere |

O, T, D and . were tried. F11 and F12 were only read.

The menus don't go round from the last line to the first, and letters don't choose lines.

## 6. Drawing

**LINES**, then move the cursor and press **Return** at each point. Lines are joined up until **Escape**. Start Lines again for a separate one.

The eight cursor keys move the cursor by one unit. Home, PgUp, End and PgDn go slantwise. **A position can't be typed**, so the unit is everything: F9, a number, Return, then count the steps. Watch X, Y and Z.

The cursor moves on one plane at a time:

| Plane | Left, Right | Up, Down |
|---|---|---|
| Front-Back | X | Z |
| Top-Bottom | X | Y |
| Left-Right | Y | Z |

X goes right, Y goes away from you and Z goes up. 0,0,0 is the middle. Space ends at 7000 each way, and the screen shows 3000 each way when not zoomed.

**The keys follow the view.** With the view turned past 90 degrees, Right can mean -X. What was measured, with a tip of 20:

| Rotation | Right, Front-Back or Top-Bottom | Up, Top-Bottom | Right, Left-Right |
|---|---|---|---|
| 30, 60 | +X | +Y | +Y |
| 120 | -X | -Y | +Y |
| 210 | -X | -Y | -Y |
| 300 | +X | +Y | -Y |

In the left view, Right is -Y. **For counting steps, stay between 0 and 90 degrees.**

F3 to F6 work in the middle of a line, and choose the plane that suits the view. So do F2, pan and zoom, D and the snap.

**The snap looks at the screen, not at space.** It takes the end that looks nearest, however deep it is. In the top view of the mast, it took the cursor from Z 2800 to an end at Z 1200. When two ends look the same, check X, Y and Z afterwards.

### Changing and erasing

**Pick Ln** or **Erase Ln**: put the cursor on a line and press Return. The first line that's near gets dashed. Return takes it, any other key goes on to the next one, and Escape leaves. The full stop key takes the cursor to an end first, which helps.

Pick a line, then Colors, Chg Line and a number.

There's no undo, no copy, no mirror, and no way to move one line.

## 7. Looking at it

**XYZ VP** shows three axes with F (front), T (top) and R (right). Left and Right turn, Up and Down tip, 10 degrees at a time or as set with F9. Only the axes turn, and the drawing comes back after Return. You move yourself and not the drawing: Right takes you round to the right. Rotation goes 0 to 359. Tip can go past 90, and then you look at it upside down.

**P** or **Z**: 1 to 8, + and -, the cursor keys to pan by a third of the screen, R for normal, Escape to leave. 8 is the closest, 8 times. The levels aren't even: level 2 is only a seventh larger than 1.

There's **no perspective and no hiding of lines**. You see through everything, and parallel lines stay parallel.

## 8. Files

- `.N3D` is the only format. There's no import or export, and no printing or plotting. Screen pictures are the only way out.
- Save File always uses the name you opened. There's no Save As. Copy the file in DOS to keep a version.
- Names are cut to 8 letters. A bad name, such as `A*B`, is taken without a word, and **Save File then says "Bad file name"**. The drawing can't be saved.
- The view, zoom, palette, background, unit, plane, cursor and factors are saved with it. If you save in a view from F3 to F6, then that's the view it opens in, and F2 has nothing better to go back to.
- To change what new drawings start with, open NORTHCAD, change the settings and save. Tried with the unit.
- Without NORTHCAD.N3D, a new drawing gives "Incompatible File. See Manual."

## 9. What goes wrong

| Trap | Way round |
|---|---|
| Moving or scaling a drawing past 7000 flattens it against the edge, for good. A cube moved up 8000 became a flat square | save first. Zoom in instead of scaling up |
| Leaving without saving isn't questioned | Save File first |
| Long lines at a small unit take ages | set a large unit first, or snap |
| Going back to the bottom for each leg of a tower | go up one leg and down the next. It cut 67 seconds to 42 |
| The new line can't be seen under the cursor's long lines | T for the small cross |
| The cursor's long lines look like part of the drawing | the same |
| A unit over 500 is refused without a message | the most is 500 |
| Snap goes to the wrong depth | check X, Y and Z |

## 10. The practice drawings

Both were drawn in the 3D view, 30 degrees round and 20 up, by cursor keys alone at a person's speed, with no mistakes in either.

| Drawing | Lines | Points | Keys | Seconds | A line |
|---|---|---|---|---|---|
| Shed | 26 | 37 | 339 | 114 | 4.4 |
| Mast | 33 | 45 | 559 | 167 | 5.1 |

The program is never slow: a redraw of drawings this size is instant at the speed of a 486. All the time goes into moving the cursor. 9 to 12 keys go into each point.

## 11. The scripts

`up nc.bat` starts the PC, `p < script.py` runs Python with `s` as the keyboard, and `fetch NAME` brings a drawing back and lists it. `studio.py` reads the letters on the screen, so it knows the position of the cursor and the line of the menu. `plain.py` holds the test drawings and `practice.py` the two practice ones. `n3dlist.py` lists a drawing, and `n3dcheck.py` compares one with a picture of the screen.
