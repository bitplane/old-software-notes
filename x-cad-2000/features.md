# X-CAD 2000: feature table

- Seconds is film time at normal hand speed, from the first letter to the result. The program itself answers in 0.03 to 0.25 seconds, so nearly all of it is typing and clicking. A plain number was measured. "~" means worked out from the length of the command, at the pace measured in the practice drawings.
- Film is how good it looks, from 1 (skip) to 5 (a highlight).
- Reliable: yes = worked every time; care = works, with the trap named; no = did not do its job here.
- Mouse is the menu and item (right button). In 2D "strip" means it is also on the tutorial button strip; in 3D every command is also in the word menus (Help key).
- Most features were tried two or three times, a few only once, so "yes" means it never failed here. It is not a long test.
- Pictures are in `shots/`.

## 2D part: tried

| Feature | Mouse | Typed | Seconds | Film | Reliable | Picture or remark |
|---|---|---|---|---|---|---|
| Sheet size | strip SHEET | `define sheet iso a3` | ~3 | 2 | yes | |
| Grid | strip GRID | `select grid size 10` | 3.0 | 3 | yes | practice-2d-01 |
| Line | Draw, strip LINE | `draw line:` | 5 to 7 | 3 | yes | 2d-all-objects |
| Parallel, tangent, upright lines | strip PARA, TANTO | `draw line parallel 10:` | ~6 | 3 | yes | |
| Joined-up line | Draw | `draw string:` | 10.6 for 7 points | 3 | yes | practice-2d-15 |
| Rectangle | strip RECT | `draw line rect:` | 5.5 | 3 | yes | harmless complaint afterwards |
| Solid shape | Draw | `draw polygon:` | ~6 | 3 | yes | straight edges only |
| Smooth curve | Draw | `draw spline:` | ~7 | 3 | yes | 2d-all-objects |
| Circle | Draw, strip CIRCLE | `draw circle radius 25:` | 4.8 typed, 12.2 by mouse | 4 | yes | 2d-option-panel, 2d-number-pad |
| Circle touching two lines | Draw | `draw circle radius 20 tangential:` | ~7 | 4 | care | needs two separate lines |
| Arc, ellipse | Draw, strip ELLIP | `draw ellipse major 40 minor 20:` | ~6 | 3 | yes | |
| Arrow | Draw | `draw arrow arrowhead filled ext:` | ~7 | 2 | yes | |
| Rounded corner | Draw, strip FILLET | `draw fillet radius 15:` | ~6 | 4 | care | refused once for no clear reason; needs two separate lines |
| Line styles, thickness, width | option FONT | `draw line font style 7:` | 7.0 | 3 | yes | 2d-line-styles |
| Soft line fonts (spacing) | option FONT | `draw line font spacing 8:` | ~6 | 1 | no | accepted, nothing visible |
| Hatching from corners | Draw, strip HATCH | `draw xhatch dist 4:` | 9.8 | 4 | yes | practice-2d-17 |
| Hatching an outline round a hole | same, Location CHAINENT | `... chainent ` click, `chainent ` click | ~8 | 5 | yes | 2d-hatch-before, -after |
| Text | Text | `draw text text "A" param height 12:` | 8 to 10 | 3 | yes | weight, slant, angle, centring, fitting in a box: 2d-text-options |
| Edit text | Text | `edit text:` | ~8 | 4 | yes | 2d-edit-text-window |
| Label with arrow | Text | `draw label arrow filled text Hole:` | ~8 | 3 | yes | |
| Dimensions, six kinds | Dimension | `draw dimension type horizontal:` | 7 to 9 | 5 | yes | 2d-dimensions; the figure appears by itself |
| Layers and their colours | Layer | `select laycolour colour 2 layer 1` | 3.0 to choose, 4.8 to colour | 3 | yes | 2d-colours |
| Show one layer or all | Layer | `echo layer layer 0` | ~3 | 4 | yes | |
| Move a shape to a layer, change its style | Edit, Layer | `change layer layer 3:` | ~5 | 3 | yes | 2d-change-before, -after |
| Move, copy | Edit, strip MOVE, MO-COPY | `move entity copy:` | ~7 | 3 | yes | |
| Copy round a centre | Edit, strip RO-COPY | `rotate entity copy angle 45 ntimes 7:` | 8.6 | 5 | yes | 2d-rotate-copy-before, -after |
| Mirror | Edit, strip MI-COPY | `mirror entity copy:` | 10.4 | 5 | yes | practice-2d-17, -18 |
| Scale | Edit | `scale entity 1.6:` | ~7 | 3 | yes | |
| Stretch | Edit, strip STRETCH | `stretch window:` | ~8 | 4 | care | gave a database error once with a circle in the window; clean on lines. 2d-stretch-before, -after |
| Trim, break | Edit, strip TRIM | `trim entity intersection:` | ~6 | 4 | yes | |
| Delete | Edit, strip DELETE | `delete entity:` | ~4 | 2 | yes | |
| Undo | Edit | `undo last` | ~2 | 2 | care | editing steps only, one back |
| Symbols: make and place | Symbol | `define symbol name symbols:house :` | ~12 and ~9 | 4 | care | space needed before the colon. 2d-symbol-before, -after |
| Scaled viewport | View | `define viewport name plan scale 50 units metres :` | ~12 | 3 | yes | draws in metres inside a frame |
| Zoom, scroll | Display, strip ZOOM | `zoom window:` | ~4 | 4 | yes | 2d-zoom-after |
| Measure distance, area, angle | Verify | `measure area:` | ~6 | 2 | yes | answer is small text in the console |
| Details of a shape | Verify | `verify entity:` | ~4 | 1 | yes | |
| Save, open, close | File | `save drawing name drawings:test` | 4.4 | 2 | yes | the file window looks good |
| Picture file (IFF) | Plot | `plot iff to file` | ~4 | 2 | yes | 640x510 |
| Plotter file (HP-GL) | Plot | `plot hpgl to file` | ~4 | 2 | yes | worked with no message about a dongle |
| DXF out and in | File | `output dxf name file.dxf` | ~4 | 2 | care | read back correctly, but symbols came with doubled outlines |
| Button strip | (type it) | `open menustrip name menus:tutorial` | ~5 | 4 | yes | 2d-button-strip |

## 3D part: tried

| Feature | Mouse | Typed | Seconds | Film | Reliable | Picture or remark |
|---|---|---|---|---|---|---|
| Axes, grid | SELECT | `echo cpl on`, `select grid on` | 2.6 | 3 | yes | 3d-screen |
| Smoother circles | SELECT, ARC POINTS | `select arc`, then 60 | 3.0 | 2 | yes | |
| Line, joined-up line | DRAW | `draw line colour 5` | 9 to 12 | 3 | yes | typed positions are long |
| Circle, arc | DRAW | `draw circle radius 150 colour 9` | 7.8 | 3 | yes | |
| Pull a flat shape up | EDIT, PROJECT ENTITY | `project entity` | 9.4 | 5 | yes | 3d-project-before, -after. A circle gets one upright only |
| Copy round an axis | EDIT, ROTATE COPY | `rotate copy copies 7` | 14.9 | 5 | yes | 3d-rotate-copy-*, practice-3d-08, -09 |
| Move copy, scale copy, mirror copy | EDIT | `move copy` | ~9 | 4 | yes | |
| Change colour | EDIT | `change colour` | ~5 | 3 | yes | |
| Delete and undelete | EDIT, DELETE ENTITY | `delete entity`, `undelete all` | ~6, ~3 | 3 | yes | brings back everything deleted |
| Tilt and turn the view | DISPLAY, ROTATE DISPLAY | `rotate display x 65 z 25` | 4.4 | 5 | yes | 3d-turn-00 to -45 |
| Smooth full turn | none | `execute file norequesters` | 3.6 for the turn | 5 | yes | needs a small text file, supplied |
| Views from front, side, above | (type it) | `restore view name front` | 4.5 | 4 | yes | practice-3d-11, -12 |
| Perspective | (type it) | `set perspective on` | 3.1 | 5 | care | placed symbols vanish. 3d-perspective-before, -after |
| Zoom all, zoom window | DISPLAY | `zoom all` | ~2 | 3 | yes | |
| Drawing on another plane | SELECT, CPL | `select cpl name front` | ~5 | 4 | yes | |
| Snap to a corner | (type it) | `end ` then click | ~3 | 3 | yes | |
| Layers | LAYER | `select layer`, then 2 | ~3 | 2 | yes | showing single layers not tried |
| Mixing colours | DISPLAY, MODIFY COLOURS | `modify colours` | ~3 | 3 | yes | 3d-colours |
| Measure, details, count | VERIFY | `verify all count` | ~4 | 1 | care | Y comes out with the wrong sign |
| Bring in a 2D drawing | FILE, ADD XCAD | `add xcad norequesters` | ~10 | 5 | care | complete for a plain outline; 5 shapes only from the flange. link-1 to link-4 |
| Place a saved 3D drawing | DRAW, DRAW SYMBOL | `draw symbol norequesters name` | ~10 | 3 | care | vanishes in perspective until exploded |
| Save, open | FILE | `save drawing norequesters name` | 7.4 | 2 | yes | opens again, without the view |
| Picture file (IFF) | FILE, SAVE IFF | `save iff norequesters nowindows` | ~6 | 2 | yes | 640x512 |
| Word menus | Help key | `select automenu all` | ~2 a click | 4 | yes | 3d-verb-menu, 3d-noun-menu, 3d-modifier-menu |
| For other programs: Turbo Silver | (type it) | `save turbo` | ~8 | 1 | no | says "Finished", file has 146 bytes |
| Plotter file (HP-GL) | PLOT | `plot hpgl` | ~5 | 1 | no | no file; module carries a "NO DONGLE" message. Not pursued |

This version has no hidden-line removal and no surfaces of any kind.

## Not tried [read only]

**2D:** change colours (screen), change dimension, change text, change symbol, change hatching, explode symbol, update symbol, define layer, list layer, list text, list dimension, list grid, list viewport, select text, select dimension, select environment, move viewport, delete viewport, plot to an Epson or Preferences printer, close menustrip, XLOCK and YLOCK beyond a glance, REF, LOC and GENERATE positions.

**3D:** draw point, freehand circle, move entity, rotate entity, scale entity and mirror entity (their copying forms were tried), explode entity and break (opened, not finished), change arc, change layer, change symbol, define view (it asks for a number; not finished), modify view, delete view, set depth (it asks for a new depth; not finished), scroll display, zoom up, down, scale and extents, list symbols, select colour, select units, purge, reorder, rebuild, loading, saving and restoring colours, print display, journals, ARexx, type file, delay, time, display list.
