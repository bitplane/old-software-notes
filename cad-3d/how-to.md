# CAD-3D 1.0: how to work it

CAD-3D makes solid shapes on the Atari ST: spun or stretched outlines, joined to each other or cut out of each other, shown with lights and shading. Version 1.0 is from 1986. The magazine START gave it away in March 1990.

- We tried everything here on the real program, except lines marked **[read only]**. Those come from the magazine's article.
- Places on the screen are pixels in the black and white screen of 640x400, with 0,0 at the top left. In colour the screen has 640x200, and our tools use it at double height, so the places are nearly the same.
- Pictures are in `pictures/`, the feature table in `features.md`, sizes and times in `size.md`, our drawings in `drawings/`.

## 1. Source and terms

- From an archive's image of START's disk, volume 4 number 8, March 1990: https://archive.org/details/start_magazine_heidi_cover_disks , file `start_vol4_num8_1990-03.st`, 737280 bytes, sha256 `10304ada22ab6d5fb3216c865dd921730f5e1319ed16eac9cba6a9bb3ef0b8e9`.
- That image holds two single-sided disks. `CAD_3D.ARC` (105116 bytes, sha256 `113c7b034bc6e577b20667993945386304ac42f39f7fd71a1d18f1e1c15a651b`) is on the first, with `ANIM_3D.ARC`, the player for animations.
- `CAD3D.PRG`: 153216 bytes, sha256 `8c1a7c3708f600f72c097bff0e48158d136d8ae21a1ef6ebb413e26d5896095d`. `CAD3D.RSC`: 14592 bytes, sha256 `0122fb66fc1d89b17e4e322529dc0b7eb031796de1438fed0fd04f4a5f13025d`.
- The About window says: CAD-3D Solid Modeling System, Copyright 1986, Produced for Exclusive Distribution, Version 1.0. The read-me says it's copyright 1986 and distributed by the magazine's publisher. It offers version 2.0 as an upgrade for $65. We found no terms about passing it on.
- No key and no copy protection. We didn't change the program.
- The article, which is the manual: https://www.atarimagazines.com/startv4n8/cad_3d.html

## 2. The setup we used

- Hatari 2.6.1 as an ST with 4 MB, with the free EmuTOS 1.4 (US, 512 KB). No Atari ROM. Its drive C: was a folder with nothing else in it.
- 32 MHz for most work, 8 MHz to see the real speed. Black and white for most of it, colour in medium resolution for the pictures.
- **Black and white works without help.**
- **In colour, EmuTOS needs a small helper after a full-screen picture.** The program goes to low resolution through the system, and comes back by writing to the video chip. EmuTOS then still counts on 16 colours, so windows and menus come out wrong and the pointer stops short. Our `tools/medfix.s` stays in memory and tells EmuTOS the right resolution. It doesn't touch the program.
- The file box didn't add the ending `.3D`, though the article says that the program does. We don't know if that's EmuTOS.

`tools/` has the scripts. `boot.sh` starts the emulator, `do` runs a few lines of Python with mouse and keys and fetches pictures, `bg` and `w` do the same for long jobs, `cad.py` has a function for most commands, `c3d.py` lists what's in a drawing, `ani.py` does it for an animation, `unarc.py` and `heidi.py` unpack the disk.

The program loses keys and clicks while it calculates. The scripts wait until the pointer is an arrow again.

## 3. The screen

Four windows: Camera at the top left, then Top, Right and Front. The three flat ones can show Bottom, Left and Back instead (Views menu).

- Only the Camera window follows changes at the start. Views > Updates switches on the others.
- The line under a title shows Zoom and Perspective, or H-Size and V-Size.
- Escape, or the box at the left of the title, changes what the sliders do. In the Camera window: zoom and perspective, or walking round and up. In the others: size, or turning the objects.
- Arrow keys move the sliders by 1, Shift and arrows by 10.
- A click on an empty place in the window applies them. A click on an object starts a drag.
- Backspace makes the window in front fill the screen, and back again. Keys 1 to 4 pick a window.

Keys that we tried: `W` wires, `S` solid, `Esc`, Backspace, 1 to 4, arrows, `Alt N` New, `Alt P` Spin, `Alt X` Extrude, `Alt E` Select, `Alt Z` Reshade. **[read only]:** `H` hidden, `O` outlined, `C` set colours, `T B R L F K` for the six views, `I` Info, `?` About, `Alt L` Load, `Alt S` Save, `Alt M` Merge, `Alt Q` Quit, `Alt D` Delete, `Alt H` Home, `Alt O` Rotate, `Alt C` Scale, `Alt R` Record.

## 4. Drawing an outline

Generate > Spin or Extrude opens a drawing page.

1. `Alt G` for the grid (0.8 units), `Alt S` to keep to it. Each of the two tools has its own. In colour the rows are 0.88 units apart, so draw to size in black and white.
2. Set the segments with the slider at the bottom.
3. Click the points, **clockwise**. A line follows the pointer (Rubberband).
4. `Alt D` makes the solid. A box asks for a shade from 1 to 7, colour 1 or 2, and a name of up to 8 characters.

| | Extrude | Spin |
|---|---|---|
| Points | up to 50 | up to 32 |
| Segments at the start | 1 | 32 |
| Result | 12 units thick, from -6 to 6 | round the thick line in the middle |
| Outline | closes by itself | closes with Connect on (`Alt C`) |

- The solid's outline is in X and Y for Extrude. Spin turns it round Z, and up on the page is Z.
- Undo takes out the current point. The slider at the right walks back through the points.
- `Alt R` starts again, `Alt A` or Escape leaves.
- An outline that crosses itself, or that goes anticlockwise: "CAD-3D can not extrude objects that self-intersect or are drawn counter-clockwise."
- The ready-made solids come from the same two tools. After Sphere, Torus, Cube or Wedge their outline is still in the tool **[read only]**.

Ready-made: Sphere 1, 2, 3 with 48, 224 and 960 faces, radius 9. Torus with 1024 faces, 50 across. Cube 12. Wedge 12 x 8 x 12.

## 5. Joining and cutting

Join > Do Join shows the names. Click the first object, the second, one of the four ways, and type a name for the result.

- **Add**: one solid of both. **Subtract**: the first without the second. **And**: what both have in common. **Stamp**: the second's shape printed on the first in its colour.
- The originals are gone afterwards, and the result is first in the list. There's no undo.
- Each face keeps the colour of the object it came from. Holes take the colour of what cut them.
- If the two don't touch, it asks whether you want an "object" that's really a group.
- The second object is moved by 0.005 before the join. So two ends in the same plane leave a skin 0.01 thick. **Let the cutting solid stick out.**
- Results are rounded to hundredths. After several cuts some triangles no longer fit exactly. Usually nothing of it shows, but now and then a triangle is missing from a cut face, and a dark line shows there. That happened when a corner of the hole and a corner of the outline were nearly level. Moving the cutter or a point of the outline helps.
- **"This join is too complex for CAD-3D to execute"** came up when the cut ran exactly through corners, such as through the middle of a spun solid. 0.8 to 1 unit beside it worked. A few cuts in another order worked as well.

## 6. Changing objects

- **Objects > Select** picks the objects that show and that the other commands work on. **All** and **None** are in the box.
- **Drag one / Drag all**, with Omni, Vertical or Horizontal. In the Top, Right or Front window only.
- **Home** puts the middle of the selected objects at 0,0,0.
- **Rotate** (-180 to 180 degrees) and **Scale** (50 to 200 percent) act in the window in front. Universe or Group says what they go round. Positive degrees go clockwise as seen in the window.
- **Reshade**: shade and colour. It shows the name, but you can't change it. Next goes to the next object.
- **Delete**: click the names, OK, and OK again in the warning.

The space goes from -45 to 45. Rotate and Scale refuse to go past it. Drag goes past it, and it's saved like that.

## 7. Looking

- Modes > Wireframe, Hidden, Solid, Outlined, for all windows.
- All lines shows each triangle, Edges only leaves out the lines inside flat faces.
- Set colors: seven colours for each of the two. 7 shades gives two colours with 7 shades each. 14 shades gives one colour from dark to white. Both only in colour.
- Black Bk. is for black and white **[read only]**. We only saw that it's grey in colour.
- **Views > Super view** fills the screen. A click goes back. **Look** shows the last one again.
- Lights: A, B and C each have a strength 0 to 7 and one of 27 places. Shift-click in the menu switches one on or off. Ambient lights everything the same.
- At the start light A is on, from the top right.
- Camera: at first it looks from the right side (from +X). Zoom 200, perspective 350. Load sets it back to that.

Solids are painted from back to front. Two that cut into each other come out wrong until they are joined. A screw inside a hole can be painted over by the back of the hole when seen from above. With the camera at 0 up, it came out right.

## 8. Files

- Save all, Save group (selected objects), Load, Merge. Merge asks for a new name if there are two of the same.
- Printout lists every point with three decimals and every triangle, and sends it to the printer.
- Save pic saves the last Super view: DEGAS, NEOchrome or C.O.L.R. in colour, DEGAS in black and white.
- Animation: Start ANI and a name, then Record for each picture, then Stop ANI. `ANIMATE.PRG` plays it, once or in a loop. It can show edges only or all lines. Any key stops it.

`.3d` has the objects and the three lights. It doesn't have the camera, the ambient light, the colours or the way of drawing. The whole layout is in the README of oldcad's `tests/data/cad-3d`.

## 9. Traps

- **With 20 objects, Generate > Wedge crashes the program** (a bus error). The other entries are grey then. Wedge isn't.
- Return in the warnings of New, Load and Delete means Cancel.
- The boxes for Rotate and Scale keep their last number, even after New.
- Keep Shift down until the tick at the light changes. A quick press opened nothing and switched nothing now and then.
- A name in the file box needs its ending.
- Joining is slow. See `size.md`.
