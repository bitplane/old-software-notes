# MiniCAD 7 demo guide: what was tried (29 December 2026)


## Done in the finishing and writing stages
- Followed the guide's small house from an empty drawing: scale, grid, layer ±Z, wall preferences, four walls,
  door and window from the libraries (Import, then **<<**, then the 2D Symbol tool), floor, send to back, dimension,
  Right Isometric, Front, Shaded Solid. Done with scripted clicks and fixed up as it went: the walls took several
  goes to end (double-click), and the door was placed more than once. The guide text was corrected from this, but
  not replayed a second time from start to end.
- Door and window seen in walls and in 3D. Set 3D View (dialog, OK, view changed).
- Sun Position OK creates a Light object; flat shading looked unchanged. Light Preferences opens on a click with
  the light tool (the light's effect was not compared).
- Roof made (Angle 30, Axis Z 8', 6") and seen in 3D as a slab; its axis was not where intended, shape not studied.
- Extruded Rectangle **works** (the "Set Z Height" box comes late): a Mesh. Earlier notes said it made nothing.
- Walkthrough: prompt, Yes, tool with 5 mode buttons; the model went out of view after one drag.
- Working Planes palette opened (only "Ground Plane"); nothing added.

## From the help or the program's texts only
Everything marked "(help)" in the guide, the keyboard shortcuts, worksheet formulas/functions/criteria, the macro
editor and command palettes, routine names and signatures.

## Not tried
Worksheet formula and criteria row (program hung twice before, no third try); MiniPascal editor;
working plane set/add/move/rotate; 3D Reshape, 3D Mirror, 3D Rotate, Align Plane, 3D Locus, 3D symbol insertion,
Extruded Polygon to completion; flyover/translate view as separate tools; terrain, Wall Framer, Cut sections,
Rotate to Zero; Stair, Shutter, parking, property bounds, number stamp, revision cloud; Symbol Paint placing;
Resize, Shear, Eyedropper, Duplicate Along Path; recalling a saved sheet; Metafile/PICT/EPSF/Worksheet import;
opening a `.mcd` from an older version.

## Seen once: a reviewer should retry
Crashes (Fancy Door; Extend without selection; double-click after an ended wall chain); palette drag hang;
Duplicate Array's unexplained extra outlines; Offset by distance; Set Sun Position making a light.

## Files
`testdata/` holds only import inputs and screenshots (the demo writes nothing); its README matches. There is no
drawing reader (`notes/format.md`), so none was run.

## Proof stage (29 December 2026): the guide followed in a fresh program

Pictures in `W/p/` (work folder), not copied.

**Replayed and corrected:** steps 1-7. Layer ±Z needs a double-click (a single click gave `0"8'`). Wall chain ended
with X: four clean walls in 4 of 4 runs with the Obj Info palette closed (the double-click failed, and clicking on
afterwards ended in a Runtime Error). Default control mode: 16'x12' inside, 17'x13' outside (pixels; Obj Info shows
16'6" x 12'6", the centre lines). Door: import and `<<` as written; from inside the room with grid snap on it did not
break the wall; with grid snap off, clicked between the lines, it did (2 of 2, bottom and top wall). MiniPascal
command dialogs and editor seen; three lines typed and accepted with OK.

**Not replayed, so still as the earlier stage left them:** step 8 (window), 9 (floor), 10 (dimension: the guide's
reading was replaced by the measured wall width, the command itself was not run), 11-12 (views, shading).

**Open:** running a stored MiniPascal command from its palette (no line was drawn from the editor); layer link with two
layers; worksheet formula and criteria; placed light against sun in one shaded view. The guide marks the help-only
parts as before. The demo writes no file, so save/restart and new test data do not apply.

The stage's limit of 65 tool calls ended it.

## Second proof stage (29 December 2026)

Scripts and pictures in `W/q/`. Steps 1-7 replayed by script, then 8-12 as written.

- 8, 9, 10, 12 worked as written (17'-0" dimension; shaded, front and plan as described).
- 11 failed: with the dimension tool still active the "empty spot" click started a new dimension, and Escape and X were
  not taken until it was finished. Guide now says press X first (that exact wording not replayed).
- Layer link done with two layers: the dialog has OK/Cancel (the guide said Link). Corrected.
- Not done, call limit reached (not failures): worksheet formula and criteria cell, running a stored MiniPascal command,
  one shaded view with the light on and off. The Window menu showed no "Commands" item in a drawing without a command
  palette: check this when running a stored command.
