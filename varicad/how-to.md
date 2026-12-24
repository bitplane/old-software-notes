# VariCAD 9.0-2.3 trial: how to work it

VariCAD is a program for machine parts, from the Czech Republic, for Windows and Linux. You build solids, and the program makes flat views of them. Its files are `.dwb`, and one file holds both sides.

- We tried everything here in the real program, except lines marked **[read only]**. Those come from its own help or menus.
- `features.md` has the table of commands, `size.md` the counts, times, film length and subjects. `drawings/list.md` says what our test parts hold.
- The parts themselves are not here, because of the trial's terms.

## 1. Version and terms

- The title says VariCAD Trial 9.0-2.3. The installer is from 2004. It's on DiscMaster, item 23325, on a disc of the Romanian magazine Chip of July 2004. 10,476,246 bytes, SHA-256 begins `863a6d2d86f1`.
- It runs 15 days with all its functions. The notice at the start says how many are left. We installed it on 24 December 2026.
- The notice says it's for evaluation only, not for commercial use, and that data made with it aren't to be given to others. VariCAD is still sold as far as we know. So our repos get no files and no plots from it. Whether a film may show it is for a person to decide.
- The date of the first start is kept on the disk. **Don't install it again, don't copy an older box back, don't change the date, and start it with the same working folder as before.** The settings are in a folder `cfg` below the working folder, so a new working folder could start a new count.
- The help menu has entries to extend the trial, to buy and to enter a licence. We left them alone.

## 2. The setup

Wine in a box without a network, on a hidden screen of 1440x960. `tools/go` starts it and answers the notice. `tools/m` moves the mouse and types. `tools/lib.sh` has a function for each kind of step.

What we changed in the program's own settings: OpenGL off (`ogl`), the drawings folder (`pth`, it counts from the next start), text height 7 and angle 0 (`txa`), dimension text 7 and tolerance text 0.6 of that (`dma`). The 3D Location panel is at the top left, and it remembers its place. All of this stays in the box.

### Trouble under Wine

- **A second Save As crashes the program.** Save As works while the file is still called NONAME. Once the file has a name, Save As ends the program, whatever the type. So write all exports first and save the `.dwb` last. Plain Save (`dsv`) works. Opening works again and again.
- New windows can stay black until they are raised. Raised at once, they are black for 1 or 2 frames of a recording.
- After a crash the next start offers to bring back the last work. We answered No.
- Convert Files (`fco`) shows no list of files.
- Quit with `ext`. It left no question open.

## 3. The screen

- One window, two sides. Alt-2 or `2d` shows the flat side, Alt-3 or `3d` the solids.
- Bottom left is a **command box**. Any command can be typed there, which is quicker than the menus. Below it is the question line. Read it before each step.
- Windows with values open near the pointer, and have a picture that explains each letter.
- Enter or the right button ends a selection. Esc leaves a command, sometimes twice.

## 4. Solids

X goes right, Y up, Z towards you.

1. Type the command, fill in the window, press OK.
2. The solid hangs at the pointer as wires, and a panel 3D Location opens. Press `k`, type X, Y and Z with Tab in between, press Enter.
3. Turn it with `u`, `v` or `w` and an angle: round its own X, Y or Z.
4. Enter puts it down.

- A box stands on the middle of its back face.
- Cylinders, cones, pipes and holes start at their point and run along their own X. To make one point at you, turn it `v` -90.
- **The program remembers the direction of the last solid.** The next one starts turned the same way. If you turn that one too, it ends up wrong. This caught us three times.

### From an outline

`eso`, `rso`, `rsop`, `prc` and `hlx` go to the flat side by themselves. Click the outline, press Enter, then click the insertion point.

- For `rso`, leave the outline open and put its two ends on the axis. Or close the outline and give two points of the axis, which makes a hole down the middle. `rsop` doesn't take 360 degrees.
- For `rsop` with a closed outline, give two points of the axis.
- For `prc`: base, Enter, point, top, Enter. Both points must be given.

### Joining and cutting

- `add`: click one, then the other.
- `cut`: first the solid that cuts, then the one that is cut. The question line says so. `cuts` keeps the cutter.
- `hol`, `mil`, `grv`: sizes, OK, click the solid, then place it. In `hol`, `l1` is how far the tool starts outside the surface.
- **Click lines, not faces.** A click in the middle of a face says "Object not found". The line under the pointer lights up before you click. Where two solids overlap, a hidden line of the other one can be taken instead. Unfolding (`sde`) is the exception. It takes round faces.
- In the window of `hol`, Chamfer and Recess exclude each other. Tick the one you want last.
- A cutter keeps its length when the part grows. Make it long from the start.
- `und` takes back steps with solids too.
- `rn3` rounds, `ch3` bevels: click edges, Enter, type the size. Three edges that meet did nothing in one go, and worked one after the other.

### Rounding

- The edges of one go must form one run. Otherwise: "Edge should be continuous, fillet (chamfer) more times".
- An inside and an outside edge don't go together: "Previous edges are different. Fillet more times".
- A straight edge that ends in a curve: click both parts. When we rounded only the straight part, most of the solid vanished.
- Where a rounded edge runs into a cylinder, a small notch stays.
- The straight inside edge between the arm and the hub was refused: "Cannot fillet or chamfer this edge". Draw that curve in the outline instead.

### Changing a solid later: `mso`

Pictures: `pictures/change-outline.png` and `change-done.png`.

It works on a piece of a solid that is already joined, cut and bored. Click a line of that piece.

- A ready solid shows its window again. The hub of the crank went from 50 to 60 that way.
- A solid from an outline goes to the flat side and shows the outline in white, with a small window Edit 2D Profile. Draw and delete as usual. Its button ends the change: Yes, height, OK. The old lines are chosen already. **Click each new line, then Enter.** If one is missing, it says "Profiles must be closed".
- Esc at that point throws the whole change away.
- The joins and holes are made again by themselves.
- **Rounded edges of that piece are gone** if the outline changes. We rounded an arm, joined it, then changed the outline, and all four edges were sharp. So round last.
- After rounding, the old edge isn't there any more. Click the line where the rounding ends.

### Copies

`stc`, click the solid, Enter. Press `*` for a linked copy, Enter to put the first one down, then place the copy. A click on one lights up both. That a change to one changes all is **[read only]**.

### Looking

Ctrl, Shift and the left button turn the view. About 1.5 pixels to the side are one degree. `vis` slanted, `vfr` front, `vto` top, `vle` left, `zall` everything, `zwi` a window. `srd` shades smoothly with perspective.

## 5. Section

1. Draw a box that covers the half to take away.
2. `sec`, Add section, type a name.
3. Sectioning tool, click the box. It vanishes.
4. Add / remove objects, click the part, Enter.
5. Section on/off.

A click on the name in the list switches it too, and complains if there is no tool yet.

## 6. Flat views

1. Turn the part with `vfr`, `vto` or `vle`.
2. `32e`. Choose what happens to hidden lines, press All objects, then Enter.
3. Place the view, press Insert.
4. The last window offers to add the view to a list. Tick it, and choose Finish, stay in 2D.

**After a change** the flat side stays as it was. On the solid side, `32en`, Remove old 2D objects, OK. It draws the outlines of all views on the list again and makes the section again by itself. Hatching and dimensions stay as they were, see `pictures/update-after.png`, where the old hatching stops short. Take the hatching off with `dob` and hatch again, and put on dimensions last.

A view is placed by the zero point of the solids, or by the point set with `vcni`. `vcn` puts that point in the middle for turning the view, so set it back with `vcni` and 0, 0, 0 before sending views. Otherwise they land somewhere else.

Hidden lines come out like all others unless you set their line type in the first window. `hse` hatches a cut face with one click.

## 7. Drawing flat

- `k` types a position. The window comes back for the next one. End keyboard input returns to the mouse.
- **Some things can't be put down with a typed position**: the gear section, the unfolded sheet. They need a click, then Enter.
- Splines need 4 points at least. An ellipse asks for a start and an end. Give the same point twice.
- Dimensions: two points and a place for the text. Diameter, radius and angle take the line itself. While the text hangs at the pointer, the small bar at the top has the text, a button for tolerances and one for signs. `%%c`, `%%p` and `%%d` type diameter, plus-minus and degree.
- `ahb` hatches: angle and distance, then click an edge, then a point inside, then Enter. Clicking a circle inside as well leaves it out.
- **The program chooses the layer** by what you draw, so a layer set by hand is ignored. `als` switches that off **[read only]**.

## 8. Ready parts and gears

`@din_scr`, `@scr_a`, `@skf` and others open a page of pictures. Click one, then the size, then the length, then place it like a solid. The bearing window lists the sizes and the loads. The shapes are the maker's.

`fdc` works out a pair of spur gears. Module 2, 20 and 40 teeth gave a distance of 60. Close the results with Enter, not with the X, which ends the whole tool. Draw makes a flat half section. There are no solid teeth.

## 9. Unfolding

`sde`, OK, click the round face, Enter, click a place, click the zero point. It adds arrows for zero and asks for numbered pointers. Esc ends that.

## 10. Files

| From | To |
|---|---|
| Solids | STEP, IGES 3D, both also with sections |
| Flat side | DXF, DWG, IGES 2D |

The side that is showing decides. DXF from the solid side is empty. There's no STL. Reading DXF, DWG and IGES 2D is **[read only]**. STEP can't be read, says the help.

We opened 13 of our files again. All were whole. The volumes of four blocks that were cut, joined or rounded came to within 0.1 per cent of our own sums, a turned part to 0.6 and the spring to 3.4. The program calculates with flat facets.

## 11. The film

`film-script.txt` has the words, `film-steps.md` every step with its time, `film-picture.png` the finished sheet, `film-solid.png` the crank. 6 minutes 36. `pictures/section-whole-pin.png` shows the section with the pin and the nut left whole.

### Traps

- The 15 days, and the terms above.
- Save once, at the end.
- Turn only the first of several round parts.
- Keep the 3D Location panel out of the way. We dragged it to the top left once, and it stayed there.
- The Save As window lists the folder, and after saving the title shows the path. Leave both out.
- The small bar with the tolerance button can lie behind the main window. Raise it.
- `rdi` didn't find the curve of radius 20 in a view made from solids. We wrote the radius as text.
- Everything is yellow on dark grey. Give parts colours with `cs3`.
- The text size stays from the last time.
- After `chu` the flat side shows a much too big piece of paper. Zoom before drawing.
