# Animasia 3-D 1.1b1 (splash still says 1.0): what has been explored

## For the writer
Coordinates are pixels of the 704x528 screenshot (tool columns x 48 and 80). Tried = done in the emulator on 29-30 Dec 2026.

### Tried
**Basics:** boot, New (Command-N), Open, Save, Save As, reopen after restart, Undo (Command-Z, also undid a rotate and a cone), Select All then BackSpace, Delete, Object Info, palette colour, Export Image (29th, not reopened).

**Tools** (Command-click a tool opens its settings; defaults shown):
| Tool (x,y) | Tried | Settings dialog |
|---|---|---|
| Move, four arrows (48,106) | dialog only | "Move Options...": Left/Right and Up/Down; Away/Towards (Control); On Ground (Caps Lock); On One Selected Surface (Command); Along Two Selected Points (Option); [ ] Points Radially About Center |
| Pointer (80,106) | click selects, drag moves | |
| Sizing (48,133) | drag (250,260)-(300,300): Size 143.33 x 60.136 x 100 % | "Sizing Options...": Width / Height, Depth (Control); Force Sizing About Width, Height, Depth |
| Rotate (80,133) | drag 60 px right: Orientation Y 59.998 | "Rotation Options...": Left/Right and Up/Down; Spin Around (Control); About Ground (Caps Lock); About One Selected Surface (Command); About Two Selected Points (Option); Camera: Pivots in Place, Untilted to Ground (ticked); Keypad Rotates 90.000 |
| Unlink (48,160) | dialog only | "Unlink which objects..." list, Help, Cancel, OK |
| Link (80,160) | dialog only | "Select the child to be linked..." list |
| Oval (48,189) | drag from the centre outwards | "Oval Options...": Line Segments Per Oval 24 |
| Path (48,216) / Polygon (80,216) | click points, Return | |
| Mesh (48,243) | one drag made "mesh 2": 20 points, 31 edges, 12 surfaces, Shape Is Solid: No; far bigger than the drag | "Mesh Options...": Columns 4, Rows 3, Polygons Per Square (1) / 2 / 4 |
| Box (80,243) | drag corner to corner | |
| Path Extrude (48,271) | worked, see below | not opened |
| Extrude (80,271) | one click, depth 20 | not opened |
| Cone (48,298) | one click on a selected rectangle, no points needed | "Cone Options...": Measure Length: From Center / (*) 20.000 |
| Lathe (80,298) | needs two consecutive points | "Lathe Options...": Amount of Revolution 360 (full circle) / [360.00]; Slices 12 |
| Spiral (48,325) | needs ONE selected point. From a rectangle: 76 points, 220 edges, 146 surfaces; with 3 coils a long helix | "Spiral Options...": Coils 1.0000, Slices Per Coil 18.000, Space Between Coils 25.000 |
| Ring (80,325) | needs ONE selected point. From a rectangle: 48 points, 96 edges, 48 surfaces | "Ring Options...": Amount of Revolution 360 / [360.00]; Slices 12 |
| Bevel (80,352) | flat rectangle became 8 points, 12 edges, 6 surfaces | "Bevel Options...": Measure Length From Center / 2.5000, Segments 1; Measure Width From Center / 2.5000; [ ] Flare Outwards |
| Grid (80,379) | dialog only | "Grid Options...": Grid Spacing 30 Horizontal, 30 Vertical |
| Guides (48,379) | Command-click: no dialog, the button turned black (on); effect not tried | |

**Path Extrude, the steps:** draw a rectangle and a path; take the pointer; click the rectangle, Command-click inside it (in Solids view) so its surface is outlined; Shift-click the path (Selected: 2); click the tool. The rectangle is carried along the path (12 points, 20 edges, 10 surfaces for a 3-point path). Without a surface: 'The path extrusion cannot proceed for "mesh 2" because there are no selected surfaces. Select one or more surfaces and try again.' [Cancel] (s10-s13).

**Third axis and typed values:** Control-drag down 60 px changed only Position z (0 to -12.456). With Caps Lock on, a drag changed x and z but not y (movement on the ground). In Object Info, double-click a field, type, Done: Position X 0 moved the object; Opacity 50 was accepted (no clear change seen in the picture). Align > Size... (Command-F): "Size Objects...": Uniformly 100.00 % / To Dimensions Width, Height, Depth (dialog only). Object > Flip...: with nothing selected "Flip the shape of which objects..." list; with a selection "Flip Objects..." Direction: Left with Right, Top with Bottom, Front with Back; Left with Right mirrored it.

**Views:** Command-1 Front, -2 Right, -3 Top, -4 Diagonal, -0 Main; the title says "(World - Front)" etc. Camera > Field of View...: "Set Field of View..." 46.007 (dialog only). Perspective is ticked (Command-Y). Image menu: Display as Lines (Command-[) and Solids (Command-]) tried; Shading is ticked by default and unticking it draws surfaces flat white; Color Mixing is ticked.

**Lights:** Object > Add Lights...: "Kind of Light" Directional / Radial (default) / Spotlight [60.009] Cone Angle; [20.000] Distance of Balanced Illumination; Add, Done. After Add: "The added lights will not be immediately visible because the Lights group is hidden. To unhide the group and make the lights visible, go to the Groups window and find the Lights group. Click in the vacant space under the eye icon and the lights will be visible." [Continue]. A radial light changed the shading of the box and ground. Ambient and Directional settings were not edited.

**Groups:** the eye icon (147,106) opens the Groups window: columns eye (visible), arrow (selectable), Group; rows Lights (selectable only), Cameras (selectable), Ground (visible), Anchor (selectable), Default (both); buttons New, Delete. A click under the eye beside Lights showed the lights. New made "group 1". Object > Put in Current Group (Command-G): Object Info then says Group: group 1.

**Animate to Disk:** "Animate Options..." (as for Window: Lines, 640 x 200, Allow Looping ticked), OK, "Save animation as..." default Animation.1 (shows "88 free of 140K."). Then a window "Animation.1" (Animation): "Size: 32K on disk", Frames Per Second [3], Play. Play ran it with the menu bar hidden. The Open dialog ("Open which project or animation?") lists it beside the projects. The clock is left at the stop time. Not reopened after a restart.

### Worked cup (done twice, saved, restarted, reopened)
1. File > New (Command-N): black window "Untitled" (World - Main) with a ground grid.
2. Polygon tool (80,216): click (350,340), (420,340), (450,220), (434,220), (406,322), (350,322), press Return. Half the outline; the left edge is the axis.
3. Pointer (80,106). Option-click the first point (350,340); Shift+Option-click the sixth (350,322). Green dots.
4. Click Lathe (80,298): a cup, 12 slices (50 points, 108 edges, 60 surfaces).
5. Click the orange swatch (45,442); Image > Display as Solids (Command-]).
6. Set Time (Command-T): double-click the middle field, type 01, Set.
7. Drag the cup about 90 pixels right.
8. Command-T, middle field 00, Set: the cup is back at its start.
9. Animation > Animate to Window..., Return (3 frames per second, 4 frames).
10. File > Save, choose the data disk, name it, Save.

### Only from the program's own texts
Holes need a "bridge"; DXF import tips; Animate to Disk "Optimize" (greyed in Lines mode); HyperCard XCMDs play animations. Link help: a child inherits the parent's position, orientation and size; one parent per object; cameras and special objects cannot be linked. Delete with Command held removes selected surfaces only, with Option selected points only.

### Open, most useful first
Link two objects all the way (a plain click on the Link tool with a selection showed nothing); Import DXF (a two-triangle TRI.DXF of ours is on the disk made by tools/mkdisks.py); Leave Trails (the try had nothing moving); Auto-Tweening off; Print and Page Setup; reopening Export Image; guides and grid snapping; the UNDO button and the (80,189) tool; Add Camera, Make Object Current, Move In/Out, camera Info; Appearance menu; Fix, Fuse, Subdivide, Convert; test files for ring, spiral, group, light, opacity; reopen 03, 08-10.

### Traps
Needs GS/OS 6; program disk nearly full. Ring and Spiral want one selected point, Lathe two, Path Extrude a selected surface. Lathe on an open path does nothing and says nothing. The Path or Box tool stays active: take the pointer before clicking objects. BackSpace deletes the selection. In Save As on a named world the old name is not selected: click its end and BackSpace first. A second disk with the same name brings 'There are two disks named "DATA". You must rename or eject the one in device .APPLEDISK5.25A.' Settings dialogs and saving may ask for SYSTEM.DISK. Menu choices need waits. Emulator: Caps_Lock latches (send it again to release; typed names come out in capitals); the 5.25in drive is `:fdc:0:525`; menu titles x: File 90, Edit 134, Windows 190, Object 262, Appearance 340, Align 414, Camera 468, Image 534, Animation 604 (y 52).
Shareware note (4 Dec 1998): $10, complete and not crippled; by Michael "Mad Dog" Lutynski.

## Second round, 30 Dec 2026
- [x] Option key: in MAME's driver "Option / Solid Apple" = host Right Alt, "Command / Open Apple" = Left Alt, Control = Left Ctrl, CapsLock. Proof by reading $C025/$C061/$C062 while held: `kd 108` (keycode) gives 60/00/bit7 set = Option alone; `kd Alt_L` gives a0 = Command; `kd Alt_R` (keysym) gives e0 = Command AND Option, so never use it.
- [x] Point picking: Option-click a point of the selected object: green dot. Shift+Option-click adds (sheet-e, pts3).
- [x] Lathe: with two consecutive points picked, one click on the tool. Rectangle -> cylinder (sheet-h). Polygon -> cup: Points 50, Edges 108, Surfaces 60, Shape Is Solid: Yes (sheet-i). Open path (3 and 4 points): no alert, nothing happens, Points/Edges unchanged (sheet-e, sheet-f, sheet-g). Alerts in the program file also name: all points collinear; more than one surface.
- [x] Lathe options (Command-click the tool): "Lathe Options..." Amount of Revolution: (*) 360° (full circle) / ( ) [360.00]°; Slices [12]; Cancel, OK (a1-lathe-set). Asked for SYSTEM.DISK when it was out.
- [x] Polygon tool: click points, Return closes it; object "polygon 1".
- [x] Display as Solids (Command-]): surfaces filled and shaded, ground solid grey.
- [x] Object Info (Command-I): "Object Info for NAME": Position, Orientation, Size %, Body Color % RGB (XYZ fields), Visible box, Field of View 46.007, Ambient Reflection 50.000 %, Body Reflection 100.00 %, Highlight Reflection 50.000 %, Highlight Glossiness 5.0000, H'light Color 100 100 100, Light Intensity 1.0000 Distance, Opacity 100.00 %; Kind: Model, Group: Default, Points, Edges, Surfaces, Attributes: 13, Parent: (none), Children: 0, Inherit... : Yes, Shape Is Solid, Forced Solid, Forced Hollow; Previous, Next, Revert, Done (b1-info). Editing fields not tried.
- [x] Set Time + drag = a second key moment; Animation > Auto-Tweening (Command-E) is ticked by default (sheet-l).
- [x] Timeline (clock icon, 110,106): "Untitled" (Timeline), View: Position, FPS: 3, Scope: 5 Seconds, start/current/stop 00:00.00 / 00:00.00 / 00:01.00, rows Directional, Main, Front, Right, Top, Diagonal, Ground, Anchor (more below, not scrolled) (k4-clock). Close box top left.
- [x] Animate to Window: "Animate Options..." Objects Appear As: Current, Boxes, Models; Leave Trails; Show Invisible. Images Appear As: Lines, Solids, Shading, Color Mixing, Color Filtering, Shades of Gray, 320 x 200 / 640 x 200 Pixels. Animation Appears As: Start Time 00:00.00, Stop Time 00:01.00, Frames Per Second: 3, Total Frames: 4, Numbered Frames, 1st Number, Optimize, Allow Looping; Cancel, OK (m1-anim). Played and stopped on the last frame; in-between frames not captured.
- Camera menu as listed below, Main and Perspective ticked (l2-align shows the Camera menu); no view changed yet.
- [x] Test files 01 and 02 reopened (ro-b, ro-o).
- [x] Save to a data disk and Open after a restart: cup world, 23666 bytes, opened from the 5.25in disk and saved again (u1-list, u2-open).

## Tools
All in the table under "For the writer".

## Window and other dialogs
- [ ] Title "name" (World - Main); clock icon = Timeline window, eye icon = Groups window (disk note); h: v: pointer position; Time: with step arrows (time shown mm:ss.ff); Selected: count
- [x] Delete key with nothing selected: "Delete which objects..." list: Ambient, Directional, Main, Front, Right, Top, Diagonal, Ground, Anchor, path 1 (greyed ones can't be deleted); Help, Cancel, OK. s5.png
- [ ] Object Info (from resources): Kind, Group, Points, Edges, Surfaces, Parent, Children, Shape Is Solid, Forced Solid/Hollow, Inherit..., Visible, Position, Orientation, Size, Body Color, Opacity, lights and highlight values

## Menus (names and keys from the program file; unticked = not tried)

### Animation menu
- [x] Set Time... (⌘T): dialog of three fields mm:ss.ff with Cancel and Set. Set 00:01.00 by double-clicking the middle field and typing 0 1. (It came up by itself after a Super_L+click; not yet chosen from the menu.)
- [ ] Auto-Tweening (⌘E)
- [x] Animate to Window...
- [x] Animate to Disk...
- [ ] Leave Trails
- [ ] Tween Attributes
- [ ] Untween Attributes
- [ ] Add Accel/Decel to Tween
- [ ] Duplicate Attributes
- [ ] Mark Object Position
- [ ] Mark Object Orientation
- [ ] Mark Object Size
- [ ] Mark Object Body Color
- [ ] Mark Camera Position
- [ ] Mark Camera Orientataion
- [ ] Mark Camera Field of View
- [ ] Mark Camera Body Color

### Image menu
- [x] Display as Lines (⌘[)
- [x] Display as Solids (⌘])
- [x] Shading
- [ ] Shades of Gray
- [ ] Color Mixing
- [ ] Color Filtering
- [ ] Set Background Color
- [ ] White Background
- [ ] Set Scale...
- [ ] Toggle Full Screen
- [ ] Toggle Menu Bar (⌘M)
- [ ] Redraw (⌘`)

### Camera menu
- [x] Main (⌘0)
- [x] Front (⌘1)
- [x] Right (⌘2)
- [x] Top (⌘3)
- [x] Diagonal (⌘4)
- [ ] Make Object Current
- [ ] Move In (⌘+)
- [ ] Move Out (⌘-)
- [ ] Point at Objects
- [ ] Untilt to Ground (⌘\)
- [ ] Perspective (⌘Y)
- [ ] Field of View... (dialog seen)
- [ ] Info...
- [ ] Add Camera

### Align menu
- [ ] Align Editing Cameras (⌘L)
- [ ] Orient Ground to Surface (⌘B)
- [ ] Orient to Ground (⌘U)
- [ ] Orient to Point at Anchor
- [ ] Orient to Face Camera
- [ ] Position Ground (⌘;)
- [ ] Position to Ground (⌘K)
- [ ] Position Anchor (⌘H)
- [ ] Position to Anchor (⌘J)
- [ ] Position at Camera
- [ ] Size... (⌘F) (dialog seen, not applied)
- [ ] Measure Distance (⌘D)
- [ ] Reset Orientation
- [ ] Reset Orientation Facing Camera
- [ ] Reset Size
- [ ] Home Ground

### Appearance menu
- [ ] Box
- [ ] Boxes Override All
- [ ] Outline
- [ ] Surface Coloring
- [ ] Self-Illuminated
- [ ] Invisible
- [ ] Show Invisible
- [ ] Force Solidity
- [ ] Force Hollowness
- [ ] Inherit Orientation from Orientation
- [ ] Inherit Position from Orientation
- [ ] Inherit Position from Size
- [ ] Inherit Size from Size

### Object menu
- [x] Info... (⌘I)
- [ ] Centers
- [ ] Recenter (⌘R)
- [ ] Names
- [ ] Rename... (⌘")
- [x] Put in Current Group (⌘G)
- [ ] Subdivide Surfaces
- [ ] Convert Surfaces to Paths
- [ ] Convert Paths to Surfaces
- [x] Flip...
- [ ] Fix
- [ ] Fuse
- [x] Add Lights...
- [ ] Create Highlight

### Windows menu

### Edit menu
- [x] Undo (⌘Z): brought back a deleted object.
- [ ] Cut (⌘X)
- [ ] Copy (⌘C)
- [ ] Paste (⌘V)
- [ ] Clear
- [ ] Select By Name...
- [x] Select All (⌘A)
- [ ] Select All Children
- [ ] Select All in Current Group
- [ ] Unselect All
- [ ] Show Clipboard

### File menu
- [x] New (⌘N): ⌘N. New window "Untitled" (World - Main), black, ground grid, tool column. n1.png
- [x] Open... (⌘O): ⌘O. "Open which project or animation?" Buttons Disks, Open, Close, Cancel. Opened "t" after restart. r4.png
- [ ] Close (⌘W)
- [x] Save (⌘S): ⌘S on an untitled world opens "Save project as...", default Project.1. "Saving file..." box. Title then shows the name. s4.png
- [x] Save As...: Same dialog (Disks, New Folder, Open, Close, Save, Cancel); saved O, red, t. save-red.png
- [ ] Revert to Saved
- [ ] Import DXF...
- [x] Export Image...: "Save image as...", default Image.1; wrote a $C0 aux $0002 file, 3594 bytes. Picture not opened.
- [ ] Page Setup...
- [ ] Print... (⌘P)
- [ ] Quit (⌘Q)

### Apple menu
- [ ] About Animasia 3-D... (⌘?)
