# Draw4D-Pro 1.0: what the guide rests on

**Followed as written** in a freshly started program: the whole worked example (model, colour, extrude, light, render,
Save IFF, Save As, Quit, restart, Load, path, assign, animation). Also: Save 24 Bit, textures, hide/show, box select.

**Tried:** menus opened and read; right button on every icon; requesters listed in explored.md plus Fill Defaults, Change
Space, Quick Move, Clipping Planes (Canon), Auto Group, Information, 24 Bit Save Size.

**Seen only once, retry these:**
- Fill Mode On with Light Mode Off gives grey-white faces; Phong hardly differs on a box.
- Save 24 Bit: small size wrote 320x200, not 160x100; the default size never finished in earlier sessions.
- 9R right hides the unselected. 9L right showed everything once; another time, with nothing hidden and a selection, it
  made the selection vanish (the guide says only "show").
- 5R right click marked a lone rectangle as selected.
- Text, View Angle, Rotate, Scale, Clone, Delete, Lathe, Manual Entry moves: from the earlier explore notes.

**Icon pass (scene `two-polys.4d`; compared saved files):**
- A drag with no tool moves the corner last clicked to select (4 times). A click on a second corner of an already
  selected polygon did not move the current point in 4 runs, each with an icon chosen; no clean control.
- 7R deletes the current point, no question (once; the file shows it).
- 13R mirrors: Select All (path + rectangle), icon, right click (once; `mirror.4d`, reopened). Drawn at the icon click.
- 4L, 4R, 8L, 8R: with one polygon selected the click deselects, file unchanged apart from the later drag. 4L then 4R
  with everything selected: file identical to before. Meld through the menu was not compared.
- 2L, 6R: with everything selected the lines turn white; drag + right click changed no point (flat front view, Y or X
  chosen). Z axis, 3D shapes and one corner-selected polygon not settled (6R once drew a corner at the origin until the
  next click).
- 1R: no visible change, no change in the file.

**Use still not established:** left button of 1R, 2L, 4L, 4R, 6R, 8L, 8R, 12R, 13L. 12R and 13L: earlier stages got
"No polys selected" after Select All; with a corner-selected triangle there was no message with 12R and the drag only
moved the corner. 13L was not retried. Next idea: read the icon dispatch in the program (`m68k-linux-gnu-objdump` is
on the host).

**Not completed:** eye path (no run got as far as making one); deform (Shift+k on a polygon: *Selected is not a path*;
not retried on a path); extrude along a path (click on the path's end did not select it in the 3D view of `anim.4d`;
a path selected by Select All or in a front view is the thing to try).

**Loader trap:** `tools/load.py` sometimes clicks LOAD before the name is typed and leaves "Untitled.4d"; check the
title bar.

**Only from the program's texts (not tried):** Make An Arc; Join, Cleanup, Match Points, Triangles, Meld, Move to
First/Last, Record/Restore View, Set Quick, Trace Mode; other path entries; Eye Path; Deform levels; light assign/alter/unmake;
texture Attributes, Set Shading; font making; Append Spaces; most render Preferences (only 24 Bit Size opened); Save Anim,
Save PDraw Clip (tried in an earlier session); most Preferences menu entries.

**Format:** `tools/read4d.py` read walk.4d, walkpath.4d and follow.4d correctly (points match what was typed).
