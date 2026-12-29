# Anim8or 0.9: what the guide rests on

## Tried in the program
- Walkthrough in guide.md: run end to end from a fresh start, as written (file name without extension gets .an8), including exit, restart and reopen.
- Earlier rounds: primitives, splines, fill, extrude, lathe, group, convert to mesh / subdivided, materials and a BMP texture, 3DS/OBJ/VTX/C export, 3DS/OBJ/LWO (LWOB) import, bones, attaching objects, joint limits, joint rotation by mouse, play/stop, sequence attached to a scene figure, scene position keys, adding light/camera/target, camera view, render to BMP, JPG and AVI.
- Dialogs opened and fields read, values not changed: light, camera, target, scene, environment, movie spec.
- Point editor on a whole cube: extrude, extrude connected, rotate, scale, peak, inset, cut faces, slide; Cut Edges and Connect Edges. Keys Shift+P, g, Shift+A, Shift+I, Ctrl+A, Ctrl+Z, 4, 1, Ctrl+L.
- Modifiers: all five editors opened; twist and bend set to 90; Bind and Effect by menu.

## From the manual or the program's own texts only
Marked (manual) in the guide. Menu names, shortcuts shown in menus and dialog field names come from the program's menus and resources. Most other keyboard shortcuts, mouse-button meanings, the viewpoint controls, skinning and weights, morph targets, environment maps, texture modes, light and shadow settings, graph editor, ghosts, alpha channel.

## Not tried
Bevel and bump on a partial selection (both did nothing with all faces selected), shell, extrude edges, add points; Merge Points, Fill Holes, Detach, Bridge, Flatten, Merge Faces, Loop Cut and the Select commands; Mirror, Join Solids, Ungroup, Join Splines, Convert to Spline, Reference Image, Subdivide Faces (object); Edit > Rotate/Scale/Locate other than Stand on Ground; Unbind Modifier; Skinning, weights, morph targets; Insert/Delete frames, key editing in the graph editor, ghosts; Attach to Path, Face Target; shadows, fog, background images; printing, Render Preview from the File menu, AA Filter; Configure and Configure GUI changes; Browser beyond opening it; single-item import/export of figures, sequences, scenes and .an8 objects.

## Seen only once
- Inset, peak, extrude point/face counts; "bevel does nothing with everything selected".
- LWOB import (our own file; LWO2 not tried).
- "Adding a light makes the views much darker".
- Subdivide Faces (U) in edge mode changed nothing (not put in the guide; retry in face mode).
- One crash of Wine with an X error after maximising an already running window from the driving script.

## A reviewer should retry
1. The point-edit key table (from the manual; only I checked), especially X Y R K P b u B C S E.
2. Which mouse button turns which joint axis (only the left button on a Z joint tried).
3. Light dialog > Advanced > Casts Shadows, then a render.
4. Delete/Cut in the three point-edit modes.

## Corrections to earlier notes
- A modifier box does NOT bind by being drawn; Select All + Bind Modifier is needed.
- cylinder-modifier.an8 was bound that way (its amount is 0).
