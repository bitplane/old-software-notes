# 3D Editor 2.16: feature table

- Film is how good it looks, from 1 (skip) to 5 (a highlight). This is my judgement.
- Seconds are at the speed of a normal hand, from the practice piece. "~" is worked out from the number of clicks and keys.
- Works: yes = did its job each time; care = works, with the trap named; no = doesn't work; ? = not tried.

| Feature | Where | Seconds | Film | Works | Remark |
|---|---|---|---|---|---|
| Plane, four typed corners | Plane tool | ~35 | 2 | yes | exact, but slow. Show one, then go faster |
| Bent plane, triangle | Plane tool | ~35 | 1 | yes | two corners in one place |
| Matrix | Matrix tool | ~8 | 3 | yes | a grid of faces, then pull single points |
| Extrude | Extrude tool | ~40 | 5 | care | closing the outline, see below |
| Circle, centre, delete a point | Extrude, Sweep | ~2 | 4 | yes | seven clicks and Circle make a hexagon |
| Lids | Extrude, Top and Bottom | ~2 | 3 | care | stay on for the next extrusion |
| Extrude angle | Extrude | ~4 | 4 | yes | a cone or a hopper |
| Sweep | Sweep tool | ~35 | 5 | yes | the shape appears all at once on Go |
| Sweep with a y shift | Sweep | ~4 | 5 | yes | a spiral |
| Two sides | Sweep, third button | ~10 | 3 | care | leaves two fields grey for the next sweep. Press it twice |
| Change a sweep or extrusion | the same tool again | ~10 | 4 | care | the outline is kept, the other numbers aren't |
| Name an object and go into it | Object tool | ~8 | 3 | care | the first face drawn in it with Plane looks far too big, see `how-to.md` |
| Place an object | Object tool | 18 | 4 | yes | 4 in 72 seconds |
| Change an object, all copies follow | Object tool, Edit | ~10 | 5 | yes | the best thing it does |
| Turn or scale a placed object | Rotate, Scale | ~8 | 2 | care | each item turns about its own middle |
| Move, turn, scale by number | Select, Rotate, Scale | ~8 | 3 | care | X in Rotate means sideways |
| Move by the compass | info box | ~1 a step | 3 | yes | |
| Fit to a box | Fit tool | | 1 | care | jumps as soon as it's picked |
| Twist | Twist tool | ~8 | 4 | care | moves points by a few units too |
| Taper | Taper tool | ~8 | 3 | care | the same |
| Apply | Items | ~5 | 1 | yes | |
| Mirror | Items | ~6 | 3 | yes | |
| Join, and edit a mesh | Items, Mesh tool | ~5 | 3 | care | lowers numbers above 0 by 1 |
| Split a mesh | Items, Ctrl-L | ~2 | 1 | yes | gives separate planes, 1 or 2 units off |
| Convert to matrix | Items | ~3 | 1 | yes | |
| Convert to mesh | Items | | | no | always grey |
| Cut, copy, paste | Select | ~2 | 1 | no | they work and can be saved, but closing the scene then hangs the whole Acorn, every time |
| New colour, paint | Colour tool | ~40, 8 | 3 | yes | many small boxes |
| Change a colour | Colour tool | ~25 | 3 | care | OK copies specular into transmission |
| Delete a colour | Colour tool | ~5 | 1 | care | things stay painted with it |
| Lamp | Light tool | ~30 | 3 | yes | a small crossed box on the screen |
| Barndoors | Lamp data | ~15 | 2 | care | no numbers below 0 |
| Five views | View, or Shift-F1 to F5 | 2 each | 4 | yes | isometric is the good one |
| Turn the viewer | Viewer tool | ~8 | 4 | yes | typed, or by the compass |
| A second window | F4 | ~2 | 4 | yes | front and perspective together |
| Zoom | Zoom tool | ~5 | 3 | yes | the picture is small at 100 % |
| Grid | info box | ~2 | 2 | yes | small crosses |
| Lines in colour | F6 | ~1 | 4 | yes | |
| Show all points | F5 | ~1 | 2 | yes | |
| Depth fade | View | | | ? | only its line in the menu seen |
| Preview | View | ~5 | 5 | care | filled faces, on a black screen of its own with 256 colours. Any key goes back. Can't be saved |
| Save | F3 | ~8 | 2 | yes | dragging the icon is the Acorn way, and looks odd today |
| Draw, QRT, BAU export | File, Export | ~10 | 2 | care | see the guide. Acorn's Draw loses the first face. "QRT directory" makes one file, "BAU directories" four folders |
| Merge a scene | drop it on the window | ~3 | 1 | care | can't be saved, and closing hangs the Acorn, three times out of three |
| Choices | icon bar menu | | 1 | ? | the window opens. Nothing changed in it |
| Make root | Object | ~2 | 1 | yes | shows a stray "1" in a box |
| Delete an object | Object tool, arrow | | | no | quits the program |

It doesn't have: hidden lines while drawing, undo, dimensions, text, curves, layers, hatching, units.
