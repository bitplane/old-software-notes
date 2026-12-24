# ProtoCAD 3D 2.0: how to work it

ProtoCAD 3D 2.0 (Trius, DOS, 1994) draws wire models of solid things and shades them. It uses the mouse and keyboard, with menus, buttons and a panel of views.

- Everything here was tried on the real program, unless it says **[read only]**, which means it comes from the program's manual, help or windows.
- Positions on the screen are pixels of the 640x480 screen, with 0,0 at the top left.
- `pictures/` has the program's own screens, `drawings/` our test drawings and a list of what is in them, `features.md` a table of every command, `size.md` the counts and film length.

## 1. Where it came from, and the terms

`proto3d2.zip`, from [a CD on DiscMaster](https://discmaster.textfiles.com/view/236/CYBER.XPO.95%20(Arsenal%20Computer).ISO/techar2/cad_cam/proto3d2.zip). It is the shareware version, used unchanged.

- `LICENSE.DOC` allows a free trial of up to 30 days. After that the program had to be bought, for $59 and shipping. People may pass the shareware copy on to friends. Disk vendors need permission. Taking it apart and copying the manual are forbidden.
- The notice that opens with the program adds a limit that `LICENSE.DOC` doesn't have: unchanged copies may be given out for evaluation only in the US and Canada.
- The unregistered copy did everything we tried. It never counted days or refused to start. The differences seen are the notice at the start and the letters UNREGISTERED COPY down the right edge of the drawing, which cover a column of 16 buttons. The buttons still work.

## 2. Installing and starting

1. Put the files in drive A: and run `INSTALL`. F10 installs to `C:\PROTOCAD`.
2. Esc goes on to a window that asks for a name and a number. The window itself says to enter 99723 for a shareware copy.
3. In `C:\PROTOCAD`, type `PC3D /EV` and press Return at the notice.

`/EV` matters. Without it the program chose EGA, 640x350, on our VGA screen. Other switches, all **[read only]**: `/E` EGA, `/EM`, `/EMV`, `/BM` and `/MONO` for one-colour screens, `/MIN` for less memory, `/NE` without expanded memory, `/NT` without the fast cursor, `/DEL=` a delay for slow plotters.

It holds 10,000 objects and 32,512 points (File, Get Info).

**In our emulator:** DOSBox-X at a fixed 25,000 cycles, about a 486DX2, with the DOS date set to 15 June 1994. `tools/` has the scripts.

**Do this once.** File, Config, Default: set ASPECT to 1 if the pixels are square (LCD screens, emulators). It comes as 1.10, which draws circles as ovals. Then File, Config, Save Config. It saves without a word.

## 3. The screen

![the main screen](pictures/screen.png)

![all ten menus](pictures/menus.png)

- **Top line:** the menus File, Draw, 3D, Edit, Surf, Image, View, Option, Plot, Render, and the drawing's name. During a command it shows what the program wants.
- **Button strip,** from the left: LAYER, the layer's name and its colour (click the colour to change it), I O S A, XYZ, calculator, grid, Pk and Wn, SYNC, the colour bars, two magnifiers, ALL, arrows, `?`.
- **Right panel:** Iso and Persp, a ball, the six flat views, and five number fields.
- **Bottom line:** the position. After the first point of a command it shows the distance from that point as dX, dY, dz.

| Key | Button | What it does |
|---|---|---|
| F1 | ? | help, 86 topics |
| F2 | XYZ | position on the bottom line on or off |
| F3 | calculator | works out a formula |
| F4 | Pk, Wn | choose objects by picking or by a window |
| F6 | grid | grid on or off |
| F7 | I | iso toggle |
| F8 | O | ortho: lines only level or upright |
| F9 | S | snap to the snap distance |
| F10 | A | attach to a nearby corner |
| Shift-F1, F2, F3 | Front, Right, Top | flat views |
| Alt-F1, F2, F3 | Back, Left, Und | flat views |
| Shift-F4, Alt-F4 | Iso, Persp | iso and perspective |

**Menus.** The red letter of a word opens or picks it. So `D` then `L` starts a line. Return or the left button picks. Esc or the right button goes back. After most drawing commands the menu opens again by itself, ready for the next one, so press Esc before typing the letters of a different menu.

**Windows with settings.** Press a red letter to go to a field, type, Return. `O` is OK and `C` is Cancel. In "are you sure" windows Cancel is the default, so Return means no. Press `O`.

## 4. Positions

X goes right, Y goes up and Z goes **away from you** in the front view. All commands take positions by mouse or by typing. Start typing and a small window opens; Return enters the position.

| Type | Meaning |
|---|---|
| `100,50,0` | a place |
| `r10,0,0` | distance from the last point |
| `b50,45` | length 50 at 45 degrees from the last point |
| `p100,45` | length 100 at 45 degrees from 0,0 |

- **Attach** (F10) takes the nearest corner within the pick distance. It worked on corners of boxes and missed once on a circle. Option, Attach changes it to the middle of a line **[read only]**.
- **Snap** (F9) and **grid** (F6): distances are set in Option, Grid. They start at 5 and 10.
- **Ortho** (F8) keeps lines level or upright.
- **Which plane the mouse draws on.** In the front view the mouse gives X and Y, and Z stays what it was in the last point used. In the top view the mouse gives X and Z (Z goes up the screen), and Y stays. In the right view it gives Z (to the right) and Y. Type one full position first when it matters.
- You can draw in Iso, which also keeps the last Z. In Perspective the program says "Drawing Not Allowed in Perspective Mode".
- The calculator (F3) takes formulas such as `SQRT(36)+LOG(100)`, which gave 8. Angles are in degrees **[read only]**. The help says formulas work in the number fields too **[read only]**.
- SYNC should take X, Y or Z from a corner you pick. It opened, but we didn't get it to do anything.

**Trap: a dead keyboard.** If you type a position outside the visible part of the drawing, the program ignores the keyboard, even Esc, until the mouse moves. It looks like a crash. Move the mouse.

## 5. Drawing flat shapes (Draw)

| Command | Letters | What to give |
|---|---|---|
| Line | D L | points, Esc. Each stretch is a line of its own |
| Box | D B | two corners |
| Circle | D C | centre, a point on the edge. It is really 36 straight sides |
| Text, Place | D T P | a place, the words, Return |
| Text, Setup | D T S | height (20), width (15), angle |
| Text, Alter | D T A | choose text, change its words or size |
| Arc | D A | centre, start, end. It goes **clockwise** from start to end |
| Polygon | D P | a window asks for 3 to 9 sides, or a number. Then centre, corner |
| Bezier | D E | end, end, then the point that pulls the curve |
| Complex | D O | points, Esc. One joined line. End on the first point to close it |
| Spline | D S | points, Esc. The curve starts and ends on the points, and passes near the others |

- **Trap: the arc's end.** Typing the end gives an arc of nothing. Give the end with the mouse. With snap on, the angle is still exact.
- A closed outline (box, circle, polygon, closed complex line) is a face. It is filled when the drawing is shaded. Open lines, lines from Line, curves and text vanish in a shaded picture.
- Text is drawn with thin strokes in one font. Capitals, small letters, digits and signs all came out.

## 6. Solids (3D)

| Command | Letters | Settings | What to give |
|---|---|---|---|
| Mesh | 3 M | none first | four corners. Then a window asks for the divisions, 10 by 10 |
| Sphere | 3 S | stretch in x, y, z; 16 by 12 sides | centre, a point on it |
| HemiSphere | 3 H | same; base open or closed | centre, a point on it. The dome points away from you in the front view |
| Cone | 3 C | stretch, Taper, Sides 23, base open or closed | centre, edge, then a point with the length in Z |
| Prism | 3 P | stretch, Thick, Sides 6, open, closed or Walled Tube | centre, corner, then a point with the length in Z |
| Block | 3 B | none | a corner, the opposite corner with its Z |
| Polyhedron | 3 O, then T O I D | none | centre, a point. 4, 8, 20 or 12 faces |

- **Cone taper:** 0 is a point, 0.5 has half the width at the far end, 1 is a cylinder.
- **Walled tube:** set Thick to the wall, choose `W`. It makes a real tube with a hole.
- **Length:** at the third point type the centre again with another Z, for example `200,70,80`. A click in the front view can't give a length.
- The mesh is worked out from its four corners, which don't have to be flat.

![solids drawn as wires](pictures/solids-wire.png) ![the same solids shaded](pictures/solids-shaded.png)

## 7. Choosing objects

Edit and Surf commands first ask which objects you mean.

- **Window:** two corners. It takes an object if any of its corner points is inside, even if the rest is outside.
- **Pick:** a small box. Put it on a line and click. It must touch the line to within 2 or 3 screen dots. Wait until the top line says "Found 1 object(s)" before you press Esc. A big piece fades first, and that takes a second or two.
- **F4** switches between them. The prompt says which is on: "Place WINDOW around object(s)" or "Put PICK box on top of object".
- A window also takes big objects behind the one you want, if one of their corners is in it. We turned a whole wheel into a ball that way, with a window meant for a knob. Draw new outlines in an empty place and Move the result, or use Pick. A finished piece in front of the outline is caught in the same way.
- Repeat as often as needed, then Esc or the right button. The chosen objects disappear or go dim until the command is done.

**Traps.** Don't click the Pk/Wn button while choosing, as the click counts as a corner. After File, New the button can show the wrong one; believe the prompt. Clicking the middle of an object does nothing. It needs a corner point in the window or a line under the box.

## 8. Changing (Edit)

| Command | Letters | What to do after choosing |
|---|---|---|
| Copy | E C | from, to, to, to, Esc |
| Move | E M | from, to |
| Point Move | E P | click corner points with the arrow, Esc, from, to. Can move in Z |
| Erase | E E | press O |
| Scale | E S | factors for x, y, z, or HALF, UNITY, DBLE, then a fixed point |
| Rotate | E R | degrees round x, y, z, then the centre |
| Array | E A | linear: number, start, spacing. Circular: number, angle, centre, then a second point |
| Trim | E T | pick the cutting line, Esc, then touch the part to cut off |
| Flip | E F | the place of an upright mirror line, then FLIP or MIRROR |
| Layer Move | E L | click the layer in the list, and that does it. **Trap:** the program cuts that layer's name to its first letter. Type the name again under LAYER |

- **There is no undo.** Save before you erase or scale, under a new name each time. File, Load doesn't ask about the drawing on the screen. It just goes.
- **Array:** press L or C for linear or circular. Total is the number of **new** copies. For a circle the angle fills itself in, so Total 5 gives 60 degrees and six places in all. The distance from the centre to the second point is added for every copy. Give `r0,0,0` for a flat ring and `r0,0,20` for a rising spiral.
- **Trim** cuts lines only, and only when all of them are flat in the front view with the same Z. Joined lines have to go through Explode first **[read only]**.
- **Mirror** makes a mirrored copy, Flip turns the original over.
- **Scale remembers** its last factors. Look at them before pressing O.

## 9. Making surfaces (Surf)

This is the best part of the program.

| Command | Letters | What it does |
|---|---|---|
| Revolve | S R | choose an outline, set the window, give two points of an upright axis. Turns a profile into a vase |
| Xtrude | S X | choose an outline, set the window, give from and to. Pulls it into a solid |
| Sweep | S S | choose the **path first**, then the outline. Pulls the outline along the path |
| Skin | S K | pick two or more lines or curves in order. Stretches a surface over them |
| Patch | S P | pick four joined edges in order. A surface between them |
| Explode | S E | turns outlines into single lines |
| Intersect | S I | pick a line and a face. Moves the line's near end onto the face |
| Objects, Bind | S O B | an outline and others inside it become a face with holes |
| Objects, Group | S O G | makes one object of several. Groups can hold groups |
| Objects, Join | S O J | joins lines that meet into one outline |
| Objects, Fragment | S O F | takes a group or solid apart |
| Normal | S N | turns a face to look the other way |

**Settings worth knowing**

- **Revolve:** Divide 23 and Total 360. Total 90 or 180 gives a part turn **[read only, we used 360]**. Scale and Rotate change the profile on the way round.
- **Xtrude:** Division 1 is enough for a straight solid. Total twists it: 12 divisions and 90 degrees gave a twisted bar. Normal and Parallel set how big the far end is. Begin and End close the ends.
- **Sweep:** raise Division, or it goes straight from one end of the path to the other. 12 followed a bent path well. Set Total to 0, as Xtrude and Sweep share their settings and remember the last twist.
- **Skin** replaces the lines with the surface. It remembers 10 by 10 divisions between each pair.

**A plate with real holes.** Draw a box and circles inside it. Surf, Objects, Bind around all of it. Then Xtrude it. The holes go right through and show in the shaded picture. This works very well.

**Trap: too many holes.** Xtrude makes one group of many small faces, and every round hole adds 36. A wheel with seven holes made a group of 290. Shading a drawing with that group lost the other objects, drew garbage, or stopped the program for good. Groups up to 270 were fine. The cure: Surf, Objects, Fragment on the group, then shade. It worked at once. Holes from polygons with fewer sides help too. Fragment doesn't help with exports, see section 13.

**Trap: several shapes in one Xtrude.** Six touching squares on two layers, extruded together, came out as one group with a single top and a single bottom. Both lids were on the current layer, so all six squares were shaded in one colour. The sides kept their own layers. Extrude the shapes of each colour separately, with that layer current.

![the practice wheel, fragmented and shaded](pictures/practice-wheel-shaded.png)

![revolve, plate with holes, twist, sweep and skin](pictures/surfaces-wire.png) ![the same, shaded](pictures/surfaces-shaded.png)

**Trap: Patch spoils shading.** A drawing with a Patch in it shades as one flat colour over the whole picture, or with part of the drawing hidden. Skin gives a good surface instead. Patch with only three edges gave a tangle.

## 10. Layers and colours

There are 32 layers, each with a name of up to 12 letters, a colour, Visible and Protect. An object has the colour of its layer. There are no line styles or widths.

- **To draw on a layer:** LAYER button, click its row in the list, O. Typing the number under ID only scrolls the list to it, so click the row as well. The list opens at the current layer, and Page Up goes back towards the first.
- **Name:** N, type, Return. It turns into capitals.
- **Visible** hides the layer. **Trap:** Edit commands still change and erase objects on a hidden layer. Turn on Protect as well.
- **Colour:** click the colour box in the button strip and drag the three sliders. LOCK moves them together.
- File, New brings back the colours and names, but hidden and protected layers **stay** hidden and protected in the new drawing.

## 11. Looking at it (View, Image)

- **Flat views** are the buttons or Shift/Alt with F1 to F3.
- **Iso** and **Persp** look along the angles in the number fields: Y turns round the upright axis (45), R is how far up you look from (30), T tilts the picture, V is the lens angle and D the distance, as a multiple of the drawing's size. Click a field, type, Return. **Trap:** with V 60 and D 1.5 the program stopped while drawing five solid pieces, and only a restart helped. V 45 and D 2 were fine.
- **The ball:** drag on it to turn the view.
- **View, Observer** sets the place you look from as X, Y and Z, and works out Y, R and D.
- **View, Center View** puts a point you click in the middle.
- **Image:** All shows everything. Window zooms into a box. Half, Double and Last change the zoom. Pan moves by two points. Update redraws, and clears bits left on the screen.
- The wire picture always shows the lines at the back too. To leave them out, see the recipe under Render.

## 12. Shading (Render)

R S opens Shade Drawing. Choose a mode, press O. Any key ends the picture. Our drawings took one to three seconds each. The colour bars in the button strip shade it at once with the last settings.

| Mode | Letter | Picture |
|---|---|---|
| EGA/VGA 16 | E | inside the drawing area, 16 colours, dithered |
| VGA 256 | V | full screen, 320x200 |
| SVGA 16 | S | full screen, 800x600, 16 colours. Set SVGA to 106 in File, Config, Default first |
| VESA 256 | A | full screen, 800x600, 256 colours. The best |

- **Gray** gives shades of grey. In mode A the background came out blue-green.
- **Facets:** Uni-Side lights both sides of a face and looks best. Dithered is the standard setting. Half Tone is darker. Solid and Black fill without shading. Wire Only fills nothing, so it needs edges, and it still shows the lines at the back.
- **Edge:** Color, White, Black or None. Edges showed only in the 16-colour E mode. In the 256-colour modes nothing came of them.
- **A picture without hidden lines:** Facets Black, Edge White, Shade Drawing in mode E. In the 256-colour modes the same settings give a black screen.
- **Lighting:** a direction as X, Y, Z (starts at 1000, 1000, -1000, from over your right shoulder), Invert, and Ambient, 20%.
- **File, New sets Facets, the printer and the unit back** to what the config file holds. If shading suddenly looks dark, set Uni-Side again.
- **Save before you shade.** Two kinds of drawing broke the program or the picture: one with a Patch, and one with a group of nearly 300 faces (see Surf).

![dithered, half tone, uni-side, solid, black edges, white edges](pictures/facets.png) ![hidden lines left out](pictures/hidden-lines.png)

## 13. Files

The file window: F, type the name, Return, O. Saving over an old file asks first, and Return means no.

| Command | Letters | Notes |
|---|---|---|
| New | F N | asks to save. Then a window with units |
| Load, Save | F L, F S | `.PCF` |
| Erase | F E | deletes a drawing from the disk |
| Import PCF | F I P | adds a drawing to this one at a place **[opened only]** |
| Import DXF | F I D | asks for a place. Z is taken as up |
| Import HPGL | F I H | plotter file, comes in as flat outlines |
| Import VALUE | F I V | lines of `x,y,z` in a `.PRN` file, becomes one joined line |
| Import 3DV | F I 3 | a simple list of points and lines |
| Import WAVE | F I W | Wavefront `.OBJ`. Comes in 10 times too big |
| Xtract PCF | F X P | chosen objects to a file **[opened only]** |
| Xtract DXF | F X D | see below |
| Xtract POV | F X O | POV-Ray scene |
| Xtract PCX | F X C | the picture on the screen, or part of it |
| Xtract TGA | F X T | the shaded picture, 320x200, 24-bit |
| Config | F C | printer, output, colours, defaults |
| Get Info | F G | counts, memory, last drawing time |

- **DXF** numbers are a tenth of what the program shows. Lines go out as 3DLINE, faces with holes as 3DFACE triangles and the rest as POLYLINE. Text, Bezier curves and splines are **left out** without a word. Everything is on layer 0 with the layer's number as its colour number, except the triangles, which have no layer or colour at all. In our chess drawing the seven flat rings, on the top of the rook and at the collars of the others, were left out of the DXF, but not of the POV file. In other drawings such faces came through. We don't know why. Objects on hidden layers go out too. A DXF that goes out and comes back lies on its side, as import takes Z as up.
- **HPGL file:** File, Config, Printer: click HP7470, which also closes the window. Then Config, Save Config, or the next File, New goes back to the old printer. Config, Output: 5, type a file name, O. Then Plot, Go, O, O. It draws the view on the screen, text included.
- **Printers:** 16 kinds are listed. We printed to a file with the Epson FX80 choice and it wrote graphics for that printer. We had no paper to check it on.
- **Trap: the wheel can't be exported.** Xtract stopped the program for good, as DXF and as POV, with `drawings/WHEEL.PCF` and also with `drawings/WHEELF.PCF`, where the big group had been taken apart. A plate with two holes was fine.
- **Trap:** after Xtract, the drawing has the export's name.
- **Trap: units.** The units are mm, m, inch and feet, with up to 3 decimals (Fix). File, New with OK always goes back to the saved unit, whatever you choose there. Cancel keeps the choice and the drawing. To make it stick: File, New, choose the unit, Cancel, then Config, Save Config. The unit is only a label. No number changes with it.

## 14. A practice piece

A wheel with seven holes, a hub and a turned knob took 16 steps and two and a half minutes at normal hand speed. `drawings/WHEEL.PCF` is as drawn, and stops the program when shaded. `drawings/WHEELF.PCF` is the same after Fragment, and shades well. Steps: circle, hole, outer hole, circular array (5), Bind, Xtrude 25 deep, walled tube for the hub, joined line for the knob, Revolve, Iso, shade.

## 15. A good order of work

1. ASPECT to 1, `/EV`, the unit and the printer saved in the config.
2. Name the layers and choose their colours.
3. Draw outlines in the front view with typed positions.
4. Bind the holes, then Xtrude or Revolve. Both use up the outline, so save or copy it first if you need it again.
5. Copy, Array and Mirror the parts.
6. Save under a new name after each part, as there is no undo, and always before shading.
7. Iso, Image All, Facets Uni-Side, shade in VESA 256.
