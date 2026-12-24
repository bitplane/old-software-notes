# CADKEY Light 7: how to work it

CADKEY Light 7 is the small edition of a CAD program for DOS that machine shops used in the 1980s and 90s. It draws flat and in space, as wires. The files are `.prt` parts and `.ptn` patterns.

- We tried everything here in the real program, except lines marked **[read only]**. Those come from its own help or menu files.
- Places on the screen are pixels in 1024x768.
- `features.md` has the table of commands, `size.md` the counts, times and film length, `drawings/` our drawings. `film-script.txt` and `film-steps.md` are the film's words and steps, and `tools/film/` drew and cut it.

## 1. Version and terms

- The About box says CADKEY Light 7, Version 7.0.2, 386 Production Release, 05/19/95. A German dealer distributed it.
- It's on DiscMaster, item 43408, as `Applications/CADKey 7.0 Lite.zip`.
- `readme.txt` says in German that it's neither a demo nor shareware but a full version, and that people may and should copy it freely in the German-speaking area. Registering was free and optional. In the USA it cost $99.
- It asks for no dongle, key or registration. We saw no sign of a crack and changed no program file.
- It saves. We drew a line and a circle, saved, left, started again and opened the part. Both were there.

## 2. What Light leaves out

The menu files list the whole of CADKEY. In Light these entries are gone or show as "-":

- **Files:** plotter output, CADL (the text form of a drawing), macros, CDE add-ons, IGES. Only parts, patterns, DXF and DWG are left.
- **Drawing:** meshes, helix and automatic splines, conics other than the ellipse.
- **Editing:** AUTOSEG, SPLINE, SECTION. X-FORM has no PROJECT, HLX-ROT or C-ARRAY.
- **Detailing:** ordinate, serial and chamfer dimensions, changing a hatch, LAYOUT (sheets of paper).
- **Views:** a new view only by typed angles or three points. No turning with arrows. Viewports only as one or four windows.

## 3. The setup we used

DOSBox-X at 1024x768 in 256 colours, on a hidden screen. `tools/boot.sh` starts it, `tools/p` runs a few lines of Python with mouse and keys and fetches pictures, `tools/ck.py` has a function for each step, `tools/prt.py` lists what's in a part. `mkfont.py` reads the shapes of the screen letters from the running program, so that the scripts can read prompts. We don't keep that file.

- The program catches the mouse, and it only sees movement. Steps of more than about 160 pixels at once get lost.
- `config.exe` sets the screen, the unit, the standard for dimensions and the language of the start. It writes `config.dat`.
- The archive came with 1280x1024 as its screen size.

### English

The program starts in German. CONTROL OPTIONS LANGUAGES changes to English, for that session only. It failed at first with "Unable to initialize break area". Whoever packed the archive took files out of the `english` folder that were the same as in `german`, and says so in `eric-inf.txt`. We copied `break.txt`, `intro.dat`, `paper.dat`, `monitor.dat`, `mousecap` and `grdev.dat` back. The line `lngcode 1  (null) (english)` in `config.dat` makes English permanent.

A part keeps the names of its views in the language that it was begun in.

## 4. The screen

- Left: the menu, F10 BACK-UP and Esc ESCAPE below it, then the status window. A click on a line of the status window changes that setting.
- Top: where you are in the menus. Bottom: the question. Read it before every step.
- Bottom left: the place of the pointer.
- The drawing is black with a big crosshair. White X marks show where points were given. Ctrl-R clears them.

A new part shows from 0,0 to about 219,172 millimetres.

## 5. How a command goes

F1 to F9 pick a menu line, so commands become numbers: F1 F3 F1 is CREATE CIRCLE CTR+RAD. Clicking the menu works too. F10 goes back one step and Esc goes to the main menu.

1. Pick the command.
2. Type values and press Return. The value in brackets is taken by Return alone.
3. Give positions. The menu shows nine ways: CURSOR, POINT, ENDENT, CENTER, INTRSC, ALONGL, POLAR, DELTA, KEY-IN. We used CURSOR and KEY-IN. KEY-IN asks for XV, YV and depth, one after the other.
4. The command starts over. Esc leaves.

Positions that you type are counted in the current view, as long as the status window says `COORD:VW`.

### Selecting

SINGLE, CHAIN, WINDOW, POLYGON, GROUP, PLANE, ALL DSP. We used three:

- **SINGLE:** click each, then Return.
- **WINDOW:** two corners. It finishes by itself. ALL IN is set, so only what's wholly inside counts.
- **ALL DSP**, then ALL: everything on the screen.

Hatching asks "Selection complete? (YES)" afterwards. The other commands don't. A Return too many there answers the next question, such as the number of copies.

### Keys

| Key | Does |
|---|---|
| Alt-T | line type: 1 solid, 2 dashed, 3 centre, 4 phantom |
| Alt-X | colour. 0 to 15 were tried. 0 is black |
| Alt-Y | width, 1, 3, 5 to 15 |
| Alt-Z | pen, 1 to 8 |
| Alt-V | view: 1 top, 2 front, 3 back, 4 bottom, 5 right, 6 left, 7 isometric, 8 axonometric |
| Alt-A | zoom to everything |
| Alt-I | undo, only before you leave the command |
| Alt-E | leave the program |
| Ctrl-L | level |
| Ctrl-R | redraw |
| Ctrl-T | shows the place of the pointer: off, in the view, in space |

## 6. Drawing

| To draw | Keys | Then |
|---|---|---|
| Line | 1 1 1 | start, end |
| Joined-up lines | 1 1 2 | points |
| Rectangle | 1 1 7 2 | width, height, corner |
| Arc | 1 2 1 | radius, start, end angle, centre |
| Arc through three points | 1 2 4 | points |
| Circle | 1 3 1 | radius, centre |
| Point | 1 4 1 | place |
| Polyline | 1 5 1 | points, Return |
| Rounded corner | 1 6 1 1 | radius, two lines |
| Chamfer | 1 6 2 | two distances, two lines |
| Ellipse | 1 7 1 | two half axes, turn, start, end, centre |
| Polygon with n corners | 1 8 1 | n, angle, radius, CORNER, OUTLINE or FILLED, centre |
| Filled shape | 1 8 4 2 | colour, corners, Return |
| Smooth curve, flat or in space | 1 9 1 or 1 9 2 | points, Return, how the ends go |

Every arc runs anticlockwise. RAD 2PT shows each answer and asks "Is this the correct solution?".

## 7. Changing

| To | Keys | Then |
|---|---|---|
| Trim | 2 1 1 | the line to cut, on the part to keep, then the one that cuts it |
| Group | 2 5 1 | name, objects |
| Copies in a straight line, joined | 4 1 3 | objects, number, dX, dY, dZ |
| Copies round a centre | 4 3 2 | objects, number, centre, angle |
| Mirror | 4 5 2 | objects, F2 for an upright mirror line or F1 for a level one, a place on it |
| Delete | 8 1 | objects |

JOIN draws a line from each corner to its copy. This is how a flat outline becomes a wire body. A circle gets only one such line.

## 8. Text, dimensions, hatching

- **Note:** 3 2 1, type the lines, F6 SAVE TX, place.
- **Label:** 3 3, text, F6, place of the text, side of the arrow, tip.
- **Dimensions:** 3 1, then 1 level, 2 upright, 3 parallel, 4 radius, 5 angle, 6 diameter. The first three take two points and the place of the figure.
- **Settings:** 3 9 opens a box with four pages: units and decimals, tolerances, text, arrows. Text has two fonts, BOX and BOLD, with height, slant, angle, filling, underlining and nine anchors.
- **Hatching:** 3 5 1 opens a box with 18 materials, angle and spacing. Then select the outline, with holes. A ring stays open in the middle.

## 9. Space

- Lines take a depth with every position, so they can go anywhere.
- Circles, arcs, ellipses, text and 2D curves are flat in the view that you draw them in. Go to the view first: Alt-V 2, then a circle, puts it on the front.
- DISPLAY VIEW NEW 3 PTS (6 4 3 2) looks straight at a slope: two points along X and a third. The status window says VIEW=-1 until VIEW SAVE (6 4 4) gives it a number, from 9 up. It isn't asked for a name.
- DISPLAY VWPORTS AUTO SET (6 5 1) splits the screen into top, isometric, front and right. Click the four-window picture at the top left, then the window to work in. All four update. Alt-A then asks which window, and Return means all.

## 10. Files

- At the start it asks for a part. A new name begins a new part.
- FILES PART SAVE (5 1 1), LOAD (5 1 2).
- PART LOAD can't begin a new part: "Cannot find file". Keep an empty part and load that, or leave and start again.
- Pattern: 5 2 1, objects, base point, name. Place it with 5 2 2, name, group or not, level, size, angle, place. It becomes ordinary objects in a group.
- DXF and DWG: 5 8, F1 DWG or F2 DXF, then F1 in or F2 out. A box offers the name of the part. DXF is of version R12.

What DXF does: circles in turned views come out right, ellipses and curves turn into polylines of many points, hatching, dimensions and labels into blocks. Read back in, our bearing cover looked nearly the same, but its dimensions had moved a little and changed colour.

## 11. Traps

- **Picking takes the oldest object within about 12 pixels of the crosshair, not the nearest.** A click on a hole took the centre line that was drawn before it. Draw holes and copy them before the centre lines.
- **Level 256 loses things.** A line on it vanished from the screen and from the DXF.
- "Entity not found... press RETURN to continue": everything typed is lost until Return.
- Alt-I is gone once you leave the command.
- The iron hatch as offered is 0.125 apart, which looks solid in millimetres. We used 3 or 4.
- After about 14 exports in one session, the program fell back to DOS while it changed to the next. The files were complete, and the same export worked after a restart. It happened once. Save first.
- With four windows, a saved part opens again in one.
- **A mirrored copy goes on the level that's set at the moment**, with the colour and line type of the original. Our first bearing stand had half its outline on the level for hidden lines. The window also caught small holes that were already copied round, so they were doubled without a sign of it on the screen.
- View 8, axonometric, shows a part upside down. Use 7.
- A window for hatching may only hold closed outlines. A loose line inside gives "Incomplete island in hatch".
- A tangent line (1 1 4 1) wants its other end at the depth of the circle. At another depth nothing came. Clicking the right side of a circle gave the lower tangent. We mirrored the left one.
- Tolerances: choose Limit, and turn off "Single Line +/-" to give two different values for plus and minus.
- There's no setting for a radius or diameter sign.
- The box for saving hides the arrow under the old crosshair until the mouse moves.

## 12. Not walked through

We didn't open every menu of DISPLAY, CONTROL and APPLIC. What we know of them is from the program's own help **[read only]**. The table in `features.md` marks each.
