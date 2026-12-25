# FloorPlan 3D v7: how to work it

FloorPlan 3D is a Windows program for designing houses, sold by IMSI. You click a plan, choose doors, stairs, roofs and furniture from a list, and see the house in 3D. We used version 7.0.289 from 2002.

- We tried everything here on the real program, except lines marked **[read only]**. Those come from its help, or from a window that we only opened.
- Places on the screen are pixels in a window that fills 1440 x 960, with 0,0 at the top left.
- Pictures are in `pictures/`, the feature table is `features.md`, sizes and times are in `size.md`, and our plans are in `drawings/`.

## 1. Terms

- **A 15-day trial from the maker.** The notice at each start says "This evaluation version is set to expire after 15 days. You will not be able to unlock this version as it is intended for evaluation purposes only." The way on is to buy the full version.
- The notice has three buttons: Try, Information, Quit. A bar shows the days left. No key or name is asked for.
- We first started it on 24 December 2026. It said "15 days remaining" then, and still on 25 December at 01:26. So ours ends about 8 January 2027. The count wasn't touched, and mustn't be. Don't install it a second time.
- The licence is `FPlic.txt` in the program's folder. One computer at a time, one backup copy, passing on only with all copies and the licence. No changing it and no taking it apart. **It says nothing about evaluation, and nothing about the drawings that you make.**
- Saving works in the trial.

Where it came from: [DiscMaster item 42121](https://discmaster.textfiles.com/browse/42121), a magazine's DVD, file `Full/FPlan3D/Trial/FloorPlan3Dv7.exe`, 65,794,736 bytes.

## 2. The setup we used

- Wine 11, boxed in without a network, in a Wine desktop on a hidden screen of 1440 x 960. The setup program had to be unpacked by hand and told that Microsoft's data components were there.
- **The plan view needs help under Wine.** The program draws with Windows' own drawing calls and with OpenGL into the same picture in memory. Wine 11 keeps two copies of it, so the plan went black, and clicks picked nothing. `tools/glfix` is a small `opengl32.dll` of our own that passes every call on and keeps the two copies the same. With it the plan, picking and the previews work. The program's own files aren't changed. `sand` lays it over the program's folder only while it runs.
- `UseEGL=N` in Wine's X11 settings for `FP3D7.exe` was needed too.
- `tools/emulator`: `go` starts the program, keeps a picture of the notice and presses Try. `m` works the mouse and keys. `lib.sh` turns plan millimetres into clicks and has a function for each kind of object. `quit` leaves, `nap` and `wake` freeze it between jobs.
- Wait about half a second between clicks. Faster ones were lost.
- After a stop by force it opens recovered copies at the next start.

## 3. The screen

| Where | What |
|---|---|
| Left, top | the list of types for the tool in use, sorted in groups. Click the box above it for the groups |
| Left, bottom | a 3D preview of the type. The green arrow puts in things that need no place, such as a roof |
| Tabs at 35, 98 and 155, y 897 | Plan View, 3D View, Internet |
| Bottom bar, y 923 | length and angle while drawing |
| 160,92 | the storey |

The tools are icons at y 92:

| Tool | x | Tool | x | Tool | x |
|---|---|---|---|---|---|
| Select | 199 | Column | 353 | Accessories | 507 |
| Wall | 222 | Cabinet | 375 | Slab | 529 |
| Door | 247 | Site | 397 | Balcony | 551 |
| Window | 265 | Appliance | 419 | Deck | 573 |
| Roof | 287 | Furniture | 441 | Landscape | 595 |
| Stairs | 309 | Plumbing | 463 | Fence | 617 |
| Balustrade | 331 | Electrical | 485 | Gate | 639 |
| | | | | Driveway | 661 |

In a new plan a dot is 24.91 mm, and 0,0 is at 875,508.

At y 61: locations 447, dimensions 469, text 497.

## 4. Units and the grid

Tools > Options > Environment. We used MM, a grid of 500 x 500 and snap. The angle snaps too, by 15 degrees. "Save As Default" keeps the settings for new plans. The list also has other units **[read only]**.

The library is in inches. A `30x80 Door` is 762 x 2032 mm.

## 5. Drawing

| Object | How |
|---|---|
| Walls in a row | click corner after corner, back on the first. Then right click > Finish |
| Wall of exact size | after the first click, type the length, Tab, the angle, Return |
| Door, window | choose a type, click on a wall |
| Roof | choose a type, click the green arrow. It covers the walls of the storey |
| Dormer, skylight | in the roof tool's groups. Click on one face of the roof |
| Stairs | start, end, or a corner and another end for an L. Return |
| Round stairs | middle, then the direction |
| Cabinets | start and end of the run, then Finish |
| Slab, balcony, deck | the corners, and the first one again |
| Fence, balustrade, driveway | start, end, Finish |
| Gate | on a fence |
| Furniture, lamps, plumbing, lot, terrain | one click |
| Text | the text icon, words and font, OK, then a click |

Escape twice puts the tool away.

**A typed length** runs from the middle of the first wall to the outside of the next one. With 4 inch walls, 4000 typed gave a line of 3949.2. So for 4 inch walls that close, type the inside size and 152.4 more: 4052.4 by 2352.4 gives 3900 by 2200 inside.

**The program doesn't let things overlap.** A thing from the library doesn't go down where another one is, or where a door swings, and there's no message. While you move the mouse there, the thing stays at the last free place, and that is where a click puts it. A basin for a counter needs a closed cabinet under it. On a bare counter it was refused.

**The list changes its order.** Types that were used go to the top, in yellow. A tool goes back to its first group after another tool was used.

**A door's side is picked when the door first touches the wall.** Come to the wall from the side that it should open to, with a quick last step. In our runs a slow slide put the frame about 100 mm beside the wall.

**A room makes itself** when walls close. The plan shows its name and area.

**Properties** are at Ctrl+F for the thing picked, or in the right-click menu. In a thing from the library, name and main sizes are grey: choose another type instead. What can be changed is the place, height above the floor, colours, percentage open and so on.

- Wall: height, base level, baseboard, materials.
- Door: percentage open. 15 at first.
- Window: Distance Off Floor. The tops line up with the doors at first.
- Lamp: watts, colour, the kind of light.
- Furniture: the angle is in the bar at the bottom.

**Drag a door across its wall** and it opens to the other side.

A wall or door that's picked shows its distance to the neighbours, and while you drag it, the bar at the bottom shows how far.

## 5a. Types of your own

The size fields are grey for the maker's types. The yellow folder with a plus under the list, Add New, makes a copy that you can change: name, sizes, materials, leaf of a door. **Click the new type in the list before you draw.** A slab came out in the old thickness without that.

- A round column 1525 across and 5 high makes a circle on the floor, such as a turning circle. Take the tick off Auto Adjust first.
- Custom Furniture takes a shape of your own from a `.3ds` file. The import window asks for the unit, which axis is up, the edge that snaps to walls, and the distance off the floor. Our box of 600 x 400 x 450, written by `tools/box3ds.py`, came in with the right size in millimetres.
- Tools > Style Manager deletes types, and that changes the list for all plans. We did it in a copy of the folder `DataBase`, which was put over the real one only while the program ran.
- Without the entry doors in the list, a plan with a hinged door holds no shape of the maker's.

## 6. Roofs

Eighteen types, by material and slope: clay, cedar, and asphalt from 4 to 12 in 12. Click one edge of the roof and press Ctrl+F. The Size page is a table for that edge alone:

| Column | What |
|---|---|
| Angle | the slope, as x in 12 |
| Overhang | in the plan's units |
| Height | where the slope ends. "Auto" goes up to the ridge |
| Type | hip or gable |

A second row gives the edge an upper slope, for a roof with a break. Type a height in the first row first. `pictures/roof-two-slopes.png` shows it.

**In the table, click a cell once, type, and press Return.** A double click changed nothing: our first plan with another overhang was the same as before, though the window looked right.

## 7. Storeys

A new plan has Ground floor and Second floor. Choose one at 160,92. The first time on an empty one, the program asks whether to copy the storey below, trace over it, or start from scratch. "From scratch" hides the storey below. View > Display Filter > Show All brings it back, in grey.

Tools > Locations is a table with a name and four heights: floor level, head height, ceiling height, wall height. Add makes another storey. Its level starts at 0, so type it. The storeys don't stack by themselves.

Stairs go up to the next floor only if that storey has walls. They stop there, and the extra steps are blue. Without a storey above, the stairs went on as far as we dragged.

## 8. The house in 3D

The 3D View tab. The big button changes between two states, and the program keeps the last one:

| State | Picture on the button | Arrows |
|---|---|---|
| View | binoculars | from eight sides and from above, always the whole house |
| Walk | feet | step forward, back, sideways, and turn |

- In the small plan, press where you want to stand and drag to where you look.
- The three buttons with a picture set the height: bird's eye, standing (1829), ground.
- Lens angle, tilt and height can be typed. A tilt of 90 is level, and less looks down. A height of 1200 is about where a seated person's eyes are.
- A thing picked in the 3D view has its properties at Ctrl+F too. We lowered a mirror that way. Ctrl+A in the camera's fields picks the whole house.
- Three looks: shaded, rendered with textures and a sky, wire frame.
- You walk through walls.
- View > Save View keeps the camera in the plan by a name.

## 9. Files

| To | Do | Result |
|---|---|---|
| Save | File > Save As | `.bmf` |
| Save the 3D view | View > Save View As | BMP or JPG |
| List what's needed | Tools > Material List > Save As | CSV, by storey and room |
| DXF | File > Export | **failed**, see below |
| VRML | File > Export | **failed** |
| VRML with light | File > Radiosity VRML | **crash** |
| Photorealistic picture | View > Photorealistic Image > Generate, in the walk state | **crash** |
| Read a DXF | File > Import | works, as layers to trace |
| Read a plan of version 3 | File > Import | **[read only]** |

**The exports.** The DXF of an empty plan is right. With a wall, a column, a slab, a fence, stairs or a night table in the plan, the file was empty and the program said nothing. It was the same with and without our `glfix`. VRML made no file. Radiosity VRML and the photorealistic picture ended the program with an error. Our setup was put in by hand, and this is Wine, so we don't know if it's the program, the setup or Wine. There is no DWG.

**Import DXF** asks for inches, millimetres or a factor. Each layer becomes a storey to look at, and it's saved in the plan with the path of the file.

## 10. Traps

- Leave the wall tool with right click > Finish. Escape after typed lengths left the last wall short by half its thickness.
- Undo doesn't take back a change in a properties window. It took away the last object instead.
- A dormer has to fit on one face of the roof. If it doesn't, nothing happens and nothing is said.
- A type that you only looked at in a list goes into the plan, shape and all.
- "Display Dimensions" works only for closed walls.
- The backup folder's path is saved in the plan. It's in the program's folder unless you change it.
- The price of everything in the library is 0, so the material list has amounts and no costs.

## 11. How it differs from the other two house programs

ArCon+ has windows and roofs with any typed size, raytraced pictures and exports that work. FloorPlan 3D has fixed sizes from a list, but it sets the camera by a drag in the plan and writes a material list room by room. Both let each side of a roof have its own slope. Home Plan Pro is flat, with lines and symbols and no walls that know each other.

## 12. Not tried

Printing, new groups in the Style Manager, textures of our own, shaping the terrain, aligning and grouping, Find File, and the Internet tab, which needs a network. "Prepared Site" took the dimensions and room names away until we chose something else, and we didn't find out more.
