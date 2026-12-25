# CADRE: raw notes

Version 1.02 for Windows 3.1, by CADRE Analytic, May 1996. First run in Wine 11 and then in Wine 9.0, on a hidden desktop of 1024 x 768. Everything here was seen in the program unless it is marked *(read)* or *(not tried)*.

It works out how frames of straight beams bend under loads, and how they vibrate. Nothing is drawn with the mouse at first: a frame is typed as numbers, form by form, and then the program draws it as thin lines.

## Terms

Shareware for evaluation, $62 to register in 1996. It may be passed on whole and unchanged. The package says that business users must register within 30 days. Without registering there is no DXF, no unit converter and no tool that works out sections. Nothing else is missing: it solves, saves and prints.

**The start counter.** Every start shows "You have evaluated CADRE n times before". It went from 0 to 20 here, one for each start, and nothing changed. No limit was seen or read about.

## Which Wine to use

**Start with a 32-bit Wine 9.0.** Two long sessions in it had no crash: ten models typed or changed, about 40 file windows, the rehearsals and the recording of the film. `tools/sand` runs it.

Don't use a Wine that has no 32-bit side of its own, as Wine 11 was here. In that one, CADRE stopped in most sessions, usually when a file window opened, and unsaved work was lost.

If the program has to move to another Wine, copy its whole folder with `CADRE.INI` as it is. The start counter is in there, and it goes on counting.

## Starting

`SETUP` asks about the licence, a folder (`C:\CADRE`) and whether `.FEM` files belong to it. Then:

1. "Do you accept this agreement?" Yes.
2. The title picture stays until New or Open. The first New, Open or model brings a notice about registering. OK.
3. `CADRE.EXE C:\WORK\NAME.FEM` opens a model at once, without the file window. The same model is then at the bottom of the File menu, and opens from there without it too.

## Units

None anywhere. It only multiplies, so use a set that belongs together. We used N, mm and tonnes: E is 210000 for steel, moments come in Nmm and frequencies in cycles per second. The help uses pounds, inches and lb·s²/in.

There is no list of materials or sections. Work these out first, by hand:

- AE: area x E
- EIy, EIz: second moment of area x E, about the beam's own y and z axes
- JG: torsion constant x G

For a bar b wide and h high, with the third node straight above it: EIz = E b h³ / 12 is the one that carries the weight.

## A new model

File, New goes through the forms in order. OK at the end of each one asks once more.

1. **Title and file name.** No commas or quotes in the title. Return in the title box makes a second line.
2. **Nodes.** Number, X, Y, Z, each followed by Return. Return after Z adds the next page. Finish with the last Z and OK, without a Return. Decimals such as 1.5 are fine as numbers. Add at least one node that isn't part of the frame, far above it: the third node.
3. **Elements** (beams). Origin node, axis node, reference node, the type, and the four numbers. Return goes from box to box. Next adds a page.
4. **Bounds** (supports). A node, and Free, Fixed or a number for six movements. Fixed in all six is a wall. Fixed in X, Y, Z only is a hinge.
5. **Operation.** Static or Dynamic.
6. **Loads,** for Static: a node, three forces and three moments. **Masses,** for Dynamic: see below.

Then the frame appears. Save it with Ctrl+S.

**Sections by name.** After typing the four numbers once, press Define and give the section a name. On the next beam, type the three nodes, press Assign and click the name. That is much faster than typing the numbers, and it lets you change all beams of a kind at once.

**What the third node does.** It turns the beam round its own length. The beam's y axis points towards it, and z lies across. How far away it is doesn't matter. One node far above will do for all level beams. Upright posts need another one, to the side.

**Types.** Straight; tapered, with a second set of four numbers for the other end; pinned, with four more numbers for the ends: YPINo, ZPINo, YPINa, ZPINa. 0 turns freely and 1 is stiff. Anything between is a spring of K = 2 EI / L x f / (1 - f). With 0 0 0 0 a bar only pushes and pulls, as in a truss. The joints of such a truss turn freely, so fix all three turning movements of these nodes, or the sums may fail.

## Solving

- **Solve, Displacements.** Asks once, takes no time, and shows the frame bent.
- The Displacement scroll bar at the top left makes the bend look larger or smaller. It starts at 10. This is a part of the picture's size, not a multiple of the real movement, so a stiff frame looks as bent as a weak one. Read the numbers.
- **View, Displacements:** six numbers for every node. **Internal Loads:** the forces at both ends of every beam, first along the main axes, then along the beam's own. **Reactions:** the forces at the supports.
- There are **no stresses.** Divide the moment by the section modulus, and the force along the beam by the area.
- A load along a beam has to be shared out over nodes: cut the beam into 8 and give each node its part. **The frame's own weight isn't counted.** Add it as loads.

## Vibration

Choose Dynamic at the start, or later with Edit, Operation. The loads form becomes a mass form: a node, ticks for the directions that count, the mass, three moments of inertia, and the place of its centre. The program puts the centre at the node, which is usually right.

Then Solve, Vibrations. It asks how many modes to keep. The panel at the top left has the number of the mode, the frequency, a scroll bar for the next ones and a button that sets the frame swinging. Ctrl+A does the same. *(not tried: turning it while it swings)*

Free Vibrations does the same for a frame that isn't held anywhere, and asks which ways it may drift.

A mode can go sideways, towards you, and then nothing seems to happen. Turn the frame first.

## Looking

- Persp or Iso. Num shows the node numbers: held ones in red, loaded ones in light blue.
- Xrot, Yrot and Zrot turn the picture. Xd and Yd move it, Zd brings it closer. The small box at the top right, without a name, makes them five times as fast.
- ReSet brings back the first view, ReDraw draws it again.
- Ctrl+T gives the picture the whole window and back again.
- Dragging a rectangle in the picture asks whether to copy it or save it as a bitmap.

## Changing a frame

Edit, Nodes, Elements, Bounds, Loads or Mass brings the forms back. New Page adds one at the end, Insert one before this one, Delete removes it. Cancel forgets the changes.

**A stiffer beam in one go:** Edit, Elements, then Library, Edit Library. Click the section, change its numbers, OK. Then Library, Update All. Every beam with that name gets the new numbers. Without Update All the beams keep the old ones.

**Screen Edit** (under Edit) works on the picture. Drag a rectangle round the frame, and its nodes get white squares, also the third nodes.

- Click one node with the left button and another with the right. If there is a beam between them it turns red, and can be split or deleted. The scroll bar sets where to split, in per cent.
- If there isn't, a green line appears, and Add makes a beam. **It has no stiffness yet**: give it a section with Edit, Elements.
- Nodes... changes to moving nodes, flat on, in one of three planes. Mark them again with a rectangle, then drag one. Ctrl+Alt and a click adds one.
- The panel lies over the picture. Drag it away by its title.

**Tools:** Sort, Re-Identify (number the nodes again), Re-Order (shorter sums for big frames, and it renumbers too). Merge joins a second file at three nodes *(not tried: Wine 11 stopped at that point, and it wasn't tried again in Wine 9)*.

## Files and printing

| To | Do |
|---|---|
| Save the model | Ctrl+S. The second time it only asks whether to replace |
| Save it under another name | File, Save As |
| Save the results | Ctrl+V. Ctrl+R reads them back *(not tried)* |
| Print the model as text | Ctrl+I, or into a file with "Print to file". Commas, tabs or nothing between the numbers |
| Print the results | Ctrl+P. **Tick Select All twice**, for nodes and for beams: "Select None" is what it starts with |
| Save the picture | drag a rectangle, Save. A bitmap as large as the rectangle |

Printing the picture on paper didn't work here. That is Wine's printer, not the program.

## Traps

- **The swinging picture is drawn as fast as the computer can.** On a modern one, that's faster than the screen shows, so the eight positions of the swing come up in no clear order. For the film, those pictures were put back in order and slowed to about one swing a second. Options, Defaults has an "Animate Frequency" *(not tried)*.
- When the Open window is already in the right folder, typing the folder and `*.FEM` again closes it, and nothing is opened.
- **The mass form ticks only one direction if the model had a load before**, the one of the load. The other swings are then left out without a word. That's how we first missed the slowest one. Tick X, Y and Z.
- The centre of a new mass can be at 0, 0, 0. Press Locate at Node.
- After Ctrl+T and back, the picture is squashed.
- Solving again without a change asks whether to save the first results.
- **Home and End jump to the first and last page of a form**, and forget what was just typed on this one. Next and Back keep it. Use Backspace in a box, not Home.
- F5, F8 and F9 did nothing in Wine. The menus work.
- File, 1 (the last model) opened it **without asking about an unsaved new model**. That was lost.
- A form can't be left while its node number is wrong, not even backwards: "Unidentified Node".
- A beam without stiffness stops the sums with "Division by zero in solver".
- The Save window doesn't take a path. Double-click the folder first. The Open window does take one: `C:\WORK\*.FEM`.
- After File, New the folder is `C:\CADRE` again.
- The centre of a mass typed in the first round went back to the node. Typed again with Edit, Mass, it stayed. Look at it once more before solving.
- The last beam's numbers stay in the boxes for the next one. That helps, or it doesn't.
