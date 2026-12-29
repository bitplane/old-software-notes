# Stereo CAD-3D 2.02: what has been explored

## For the writer
Base: `programs/cad-3d/guide.md` (version 1.0). Names of dialogs and alerts below are from the program's own screens and
`CAD3D2.RSC` / `CAD3D2.PRG`. Screenshots were working shots in the work folder `run/shots` (not kept, except `testdata/*.png`).

Finish stage, tried (colour = Hatari RGB monitor, medium resolution; `CAD3D_MON=rgb CAD3D_RES=med` for start.sh):
- [x] Colour runs. Name dialog is `Object Name & Color`: white, 7 of colour #1, 7 of colour #2.
- [x] Set colors (7 shades): `Color #1:` / `Color #2:` Red Green Blue Yellow Violet Cyan White, OK.
- [x] 14 shades: alert `You are about to alter the Super View palette!` OK | Cancel; one ramp of 14 plus white.
- [x] Customized, then Set colors: `Object Rendering Color Palette`, 16 rows, R G B sliders 0-7; Set colors (click a row,
      arrows change it) | Color sets | Wire color | Edge color | Look | OK | Cancel. [~] Color sets, Wire, Edge, Look: effect not seen.
- [x] Recolor: `Recolor object`, shade rows, `Object name:`, Done | Next.
- [x] Super view in colour: 16 colours, black background. Right button held ~1 s returns. Save pic wrote .PI1.
      After it, EmuTOS redraws menus and dialogs garbled until restart (twice). C.O.L.R. and Neo are enabled in colour; not saved.
- [x] Lights: the ON/OFF buttons switch; the strength row and the bulbs belong to the source whose name is lit. Pair LIGHT/BASE14.
- [x] Keys on the main screen: Esc (Z/P <> ROTATE sliders), BackSpace (window full/small), 1-4 (window; 2 = Top seen),
      arrows (camera Z, P by 1; Shift more), s Spin, p ready-made solids, c Object Group Size, i object information,
      j Join, g lights, e Edges only, m and u (measurement alerts before a scale), w Establish scale, t/b/r/l/f/k views
      (t, b, k seen on the titles; r, l, f by the small change of the screen). In Spin: Alt+L load template, Alt+A abort.
      Nothing seen for Help, Undo, Home, Insert, Delete, Tab, F1, space, q, y.

Write stage: spin drawing VASE made, saved and reopened after a restart; dragging moves (hold before moving);
**Shift+drag copies** (asks `Object name:`; in group mode `You cannot copy objects when they are dragged as a group!`).

Open: Super view mode settings (stereo, background, Draft/Final), animation
playback (no player in the zip), CyberMate (no accessory), Connect, templates, Delete, Merge, Save group, Set drive,
Delete file, Save config, Print type.

Traps:
- Every start: `Cybermate buffers allocated but no CYBSMASH.ACC present!` Continue | Abort.
- Clicks and keys made while it computes are kept and run afterwards. A torus takes many seconds, longer in solid view.
- After the tape measure, clicks in the views only measure until the **right button** ends it.
- A view window is grey until clicked; clicking the Top title again (or Views > Top/Bottom) swaps Top and Bottom.
- Dragging is limited to one direction if the first button says so; a drag across it does nothing.

## Checklist  ([x] tried, [~] partly, [ ] open)

### Main screen
Four windows Camera, Top, Right, Front, each with four buttons on its left (wireframe, hidden, solid, outlined) and AUTO.
Camera shows `Z: 200  P: 350`, `H+000 V+000 B+000`. Panel top: with Camera active `Z/P` + `ROTATE`; with another view `SCALE H:100% V:100%` + `ROTATE`.
- [x] wireframe, solid  - [ ] hidden, outlined, AUTO, full-window box, panel sliders

### Panel (positions in how-to.md). Defaults after a start: free, single, universe centre.
- [x] drag direction: cycles four arrows (free) > horizontal > vertical
- [~] two squares: toggles dotted+solid and solid+solid; by the icon and alert, one object or the whole group. Effect not checked
- [x] centre for turn/scale, cycles: cross (universe) > two squares with dotted lines (group) > `?` (arbitrary). Meanings from the alert
      `You must be in 4-view mode to set the arbitrary rotation center!` and the icons; effect not checked
- [~] groups A B C D: Objects > Select is headed `Group A:`
- [x] Home: moved cube back to the middle
- [x] Object Group Size: slider, `100 Percent`, OK | Cancel. 67 percent scaled a cube from 12 to 8.04
- [x] Object Group Rotation: dial and slider, `000 Degrees`; used with the Top view active, turned about z
- [x] ready-made solids: Sphere 1, Torus, Sphere 2, Cube, Sphere 3, Wedge, Cancel; then `Object Name & Shade` (15 shade rows,
      name of 8, OK | Cancel). Sphere 2 and 3 not made
- [x] # information: `Object: 000  Name: CUBE1`, `00008 Vertices 00012 Faces`, Maximum 15000 / 30000 (4 MB), Used, Remaining; Done | Next
- [x] SUPERVIEW: full screen picture at once; hold the right button about 1 s to return
- [~] eye: showed the full screen picture again (seen once); probably the last Super view
- [x] box: Edges only on/off (diagonals of the cube's faces appear when off; on by default here)
- [~] lights: dialog SOURCE A/B/C, AMBIENT, ON/OFF, strength 0-7, bulbs dragged in TOP, FRONT, RIGHT SIDE; A on, 7. Not changed
- [x] establish scale (new in 2.0): `Establish scale`, `Master Object:`, Next object, `Value: __ Ft __ In`, Feet | Meters,
      LENGTH | WIDTH | HEIGHT, OK | Cancel. Cube as 1 Ft high accepted. Alert if measuring first:
      `Before taking a measurement, you must set the scale with a master object!` (from the program's strings)
- [x] object measurement: `Object name:`, Length, Width, Height in Ft/In (1 Ft 0 In each), Next object, Resize it, Exit
      - [ ] Resize it
- [x] tape measure: drag or click in a view; the view's title shows e.g. `0 Ft 11.64 In` (22 screen dots on the cube above). Right button ends
- [x] film + RECORD: film button > `Sequential Image` | CYBERMATE Mono | CYBERMATE Stereo | Cancel, then file selector (`*.*`).
      Film shows ON, menu bar shows `Last: 0 Free: ...`. RECORD adds a frame (counter 00001, `Last: 217`). Film again:
      `Are you sure you want to stop recording?` OK | Cancel (also a Chain button in one version of the alert, strings)
- [x] join: `Object Join Control`, click two names, Add | Subtract | And | Stamp, name of result, OK | Cancel; progress
      `Building face intersection list`, `Computing intersection points`, `Finding inside/outside faces`, ... Cube minus Sphere 1 took under a minute.
      - [ ] Add, And, Stamp

### Extrude (own screen and menus: Desk, File, Options, Edit)
Header `Number of segments: 01  Points Used: 04  Available: 95` (template can hold 99 points; 1.0 took 50). Starts with the last template.
Right slider steps through points (from 1.0 and its behaviour), bottom slider sets segments.
- [x] Options > Grid  - [ ] Snap, Measure (grey with no scale), Abort
- [x] Options > Do Extrude: name dialog, object made (L from 6 clockwise points)
- [~] Edit > Clear (worked here), Remove; Rubberband ticked
- [ ] File > Load Template, Save Template (`*.XTR`)

### Spin (Desk, File, Options, Edit)
Thick line = axis, mirrored outline. `Number of segments: 32`, `Points Used: 16` (left from the sphere/torus).
- [x] Alt+R clears (Points Used 00)  - [x] holding the bottom left arrow lowers segments (32 to 23)
- [~] Options: Grid, Snap, Measure, Do spin (opened the name dialog), Partial spin (dialog `From __ to __`, Degrees | Percent: from resources, not seen), Abort
- [ ] Edit > Connect, Remove, Rubberband; File > templates (`*.SPN`)

### Menus of the main screen
Desk: About CAD-3D. File: New, Load..., Save all, Save group, Merge..., Object list, Set drive, Delete file, Save config, Print type,
Print pic, Save pic, DEGAS, C.O.L.R., Neo, Quit. Colors: Set colors, 7 shades, 14 shades, Customized, White Bk., Black Bk., Recolor.
Views: Top, Bottom, Right, Left, Front, Back. Objects: Select, Delete.
- [x] New (`Warning! This operation will erase all objects in memory! ...` Cancel | OK), Load, Save all (type name.3d2)
- [x] Object list > `Print to which device?` Printer | Disk; Disk writes text
- [x] Save pic (grey until a Super view): wrote a DEGAS .PI3
- [x] Objects > Select: names by group, All, None, OK, Cancel  - [ ] Delete
- [x] Views > Top/Bottom  - [ ] others
- [ ] About seen in the save test (see ../try.md); Quit tried there; the rest open

## Differences from 1.0 found
Icon panel instead of menus; four view buttons per window; shade and name dialog with 15 rows; scale, measurement and tape tools
in feet/inches or metres; four object groups; arbitrary centre; 99-point outlines; up to 80 objects (alert in strings; 20 in 1.0);
`.3D2` files with coordinates in hundredths; object list to disk; sequential and CyberMate recording; stereo (not tried).
The join choices and the Spin and Extrude way of drawing are as in 1.0. 1.0's positions of +/-45 and other limits were not rechecked.
