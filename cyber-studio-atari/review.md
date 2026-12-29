# Review notes for guide.md (CAD-3D 2.02)

## Tried in the program
Start and CyberMate warning; four windows, full window; wireframe and solid buttons; ready-made Cube, Sphere 1, Torus,
Wedge; name/shade box; Spin (6 points, Options > Do spin), Extrude; save, restart, reopen; drag move; Shift+drag copy
(as far as the name box; the copy was not completed or saved); direction icon; group size and rotation; select; join
Subtract; information; establish scale, measurement, tape; Super view, Save pic (.PI3, .PI1); object list to disk;
colour screen: Set colors, 14 shades, Customized editor, Recolor; lights (on, strength, position); recording one frame;
loading a 1.0 `.3D` file; keys listed in explored.md.

## Only from the program's or manual-like texts (resource file, strings, CADTIPS)
Low-resolution message; what each Super view setting does; Partial spin box; Save/Load template; Connect, Remove, Rubberband;
Measure in Spin/Extrude; Join too-complex/overlap messages and group Add; 80 objects; CyberMate, 6-letter names,
Chain; Save group, Merge, Set drive, Delete file, Save config, Print type, Print pic; Delete; Resize it; reshade
warning; off-universe refusal. The font and primitive folders are from READ_ME. There is no manual in the zip.

## Not tried, or weak in the guide: retry these
- `E G J C I P S W T B K` keys were seen by their screen; `M`/`U` both gave the same no-scale message (which is which
  is unknown); `R L F` only by a small screen change.
- Key letters and BackSpace were tried in colour only.
- Alt+D (Do spin) opened the name box once and did nothing a second time (probably a lagging pointer). Undo did nothing
  here (maybe the emulator's key mapping); the guide doesn't mention it. Alt+A, Alt+L seen once, Alt+R twice.
- Spin "3 segments at least" is from the program's message; "12 units thick" rests on one extrusion.
- "Turn: in Top about the upright axis" rests on one rotation. Centre `?`, groups B-D, Stamp/And/Add: effect not seen.
- "Shift with arrows changes by more": only a larger screen change.
- The guide's "Save group saves the current group" and Colors "Black Bk." are from the menu names.
- The "what's new since 1.0" list compares with programs/cad-3d/guide.md, itself partly from a magazine.

## Reader
notes/tools/read3d2.py reads all testdata `.3D2` files with no bytes left over. It doesn't print the header
(lights, palette); format.md describes those. A face's shade byte counts from 1 into the palette.

## Proof pass (following the guide)
- Vase walkthrough followed from the desktop: draw, Do spin, save, File > Quit (OK at the reminder), restart, Load. All worked.
- Super view settings: double-click SUPERVIEW (found). Ctrl- and Shift-click render; right click and keys do nothing.
  No setting in the box was changed. In one double-click attempt the film strip's recording dialog came up instead
  (not explained).
- Only the walkthrough, Views/Desk/File menus, side windows and Super view were retried. The other tables (icons,
  joins, lights, colours, scale, animation, keys) were not gone through in this pass: retry these.
- Pictures made without being looked at (checked by pixel comparison with COLOR.png): ['BASE14', 'LIGHT'].
  COLOR.PI1, CUBE.PI3 and ANIM still have none; Background > Load in the settings box may open the .PI files.
- Garble test (pixels changed in the Views menu after a Super view): EmuTOS 1.4 = 9052, 1.3 = 11472
  (1.3 run valid: True). No Atari TOS in the workshop. Screens: work folder sheet69.png.

- BASE14 and LIGHT look the same reopened (solid, Camera window), though six header bytes differ. Not settled: whether the lights only show in a Super view.
