# 3D Home Architect 1.1: what was explored (29 December 2026)

About box (save test): "Version 1.1, October 5, 1993", Broderbund Software; program by Advanced Relational
Technology. Screenshots are in `shots/`. Menu and dialog lists come from the EXE's resources
(`tools/neres.py`), help topics from `3DHOME.HLP` (`tools/winhlp.py`, 398 topics: the writer's best source).

## For the writer

**Tried here:** walls (4" and 6"), all five door types and a hinged door, all seven window types, base cabinet,
toilet and loveseat from the libraries, stairs, fireplace, 110V outlet, light, switch, connect, text, exterior
dimensions, select / move / resize / copy / delete / Undo, stair, stair style, fireplace and room
specifications, Zoom and Undo Zoom, Show Items (dialog read), PlanCheck, materials list (build, price, totals,
TXT export, print dialog), 2nd floor and foundation, 3D overview, camera, wall elevation, view angle, select
color, DXF current and all, WMF, print to file, save/reopen.

**Seen in the menu (or resources), not tried:** Cut, Copy and Paste from the menu, Delete Items, Move Area,
Reverse Plan; rotate (triangle handle); resizing fixtures, furniture, cabinets, stairs, walls; moving a wall or
door; full-height and wall cabinets, shelf/rod; railings, beams, room definition, hatching, break wall, 2/8/12"
walls; piers; metal fireplaces; 220V, symbol library, Place Outlets; manual dimensions; fixture, furniture and
railing specifications; Move Out, Fill Window (F6), Color Off, Hide Toolbar (F5), Reference Toggle, Swap
Work-Ref, Tile, Cascade, Arrange Icons; 3D camera buttons, Remove 3D; Build from Area / Room; defaults dialogs.
Camera Setup / 3D Preferences: where they open from is not found.

**Traps**
- **Undo is off** until Options > Plan Setup > "Undo enable" is ticked. It went back one step only: a second
  Undo changed nothing (seen once).
- A **door is only a doorway** if you just click. Press on the wall and **drag** toward the side it should open
  to, and you get a hinged door.
- **Fireplace Specification opens by double-clicking** the fireplace. When selected it has no Open Item button.
- Clicking the empty floor selects the **room** (walls outlined red); Edit > Open Item then gives Room
  Specification. Delete did nothing to a selected room.
- After moving an object by its centre handle it is no longer selected: click it again before resizing.
- Resizing a window by one end handle grew it **on both sides** (36" to 62" from a short drag).
- Materials list: File > Export > Materials (TXT) works only while the **Materials window** is the active
  window. It is greyed on a plan window. Make the list with Options > Materials List > Build from Plan.
- A price typed and exported at once came out as `$0.0` in the TXT (seen once). After File > Save
  (writes `.MTn`) and building the list again, the export had `$12.50`. Tell users to save before exporting.
- Pressing **F4** in the Materials window ended the whole program without asking (seen once; unsaved price
  lost). File > Close (alt+f c) closed only that window. Retry before putting it in the guide.
- F9 did nothing when sent once (program window, DOSBox-X); Options > PlanCheck worked. Not a claim about F9.
- Only one new floor per opening of Show Floors: "You can only build one new floor each time you display this
  dialog box."
- A derived 2nd floor gets the walls only (no door, window or contents).
- Each plan stores its own full path. Opening a plan renames a backup `.PB1` (`.PB0`, `.PB2`); DIMS.PB1 seen.
- DXF has no import; WMF and DXF can't be read back.

## Added by the write stage
- F4 in the Materials window: with a saved plan the program ended (seen twice now); with unsaved changes it asked
  "File for floor 1 modified. Save?" first. F4 is Close (accelerator), and goes past the materials window.
- Price typed, exported at once: `$0.0`; after File > Save, `$12.50` (second time, no rebuild needed).
- Double-click on the camera in a plan opens Camera Setup (12, 10, 48, clip 24, remove wall 48, unless opening).
- Double-click on a room floor opens Room Specification. Room Labels are off in Show Items on a new plan.
- F6 and F9 did nothing under DOSBox-X; the menu commands work.

## Checklist

### Start and files
- [x] Start: opens an "Untitled: Plan" window at once, Std Wall tool active.
- [x] Save As (alt+f a, type name, Enter; `.pl1` added). Save (alt+f s). Save All (alt+f v): wrote
  DIMS.PL0, PL1, PL2. Open (alt+f o, full name; `.pl0`/`.pl2` open that floor). New (alt+f n). Close (alt+f c).
- [x] Recent files 1-4 at the bottom of the File menu; key `1` with the menu open reopened the first.
- [ ] Close All, Exit prompt on unsaved plan.

### Toolbar (y=54; title bar shows the hint under the pointer) - `shots/toolbar-dim-door.png`
x=16 Select, 40 Wall, 64 Door, 88 Window, 112 Cabinet, 136 Fixtures, 160 Furniture, 184 Stairs,
208 Electrical, 232 Text, 256 Dimension, 280 Zoom, 304 View. A box names the current tool; the tools of the
mode are to its right (Wall: Std Wall, Railings, hatch, break, thickness 4"). With an object selected, extra
buttons appear there (`shots/dialogs.png`, first picture).

### Build
- [x] Wall: drag. Four drags made a closed room; lengths are stored to the inch (ours 185" x 115").
- [x] Thickness: Build > Wall > 6 Inch Walls (alt+b w 6), 4 Inch (alt+b w 4). Affects walls drawn afterwards.
- [x] Door (Std Door(way)): click a wall; got a "doorway" 80 high x 36 wide, no swing drawn.
- [x] Window (Std Window): click a wall; 36 x 36, Floor to Top 80, double hung in the materials list.
- [x] Cabinet (Base Cab): click inside near a wall; 24 wide, 24 deep, 36 high ("BDR24").
- [x] Fixtures: library dialog "Fixture Library", Active Library FIXTLIB; groups Bathroom Fixtures, Sinks,
  Appliances, Utility; Toilets: Standard, Lowboy, Corner, Handicap, Bidet. Click item, OK, click in plan.
  `shots/cabinet-fixturelib.png`, `shots/toilets.png`
- [x] Furniture: FURNLIB; groups Cabinetry and Other, Tables and Desks, Seating, Bedroom, Miscellaneous;
  Seating: Sofas, Sectional Components, Upholstered Chairs, Side Chairs; Sofas: 54" Loveseat, 6', 7', 8' Sofa.
  `shots/furniture.png`
- [x] Stairs: drag from the base; arrow and "UP" drawn.
- [x] Electrical tools at x=480 110V, 505 Light, 529 Switch, 554 Connect (drag switch to light gives a dashed
  curve), then two more (symbols). `shots/electrical-text.png`
- [x] Text: click, "Edit Text" box (Character Height 4., Make Default, Include Arrow), OK.
- [x] Dimension Lines > Exterior Dimen (alt+b i e): dimensions on all four sides (9'11, 7'10, 7'11, 5'6, 10'3;
  the WMF also shows overall 15'9).
- [x] All door types (mode button x=64; tools x=480 Std Door(way), 504 Sliding, 528 Pocket, 551 Bifold, 575 Garage):
  click a wall. Size labels when selected (width, height in feet-inches): doorway/hinged 3068, sliding 5068,
  pocket 2668, bifold 3068, garage 8068. Garage shows a dashed door area inside the room. Hint: "Place a doorway
  or standard swinging door into a wall." `shots/door-types.png`, test drawing DOORS.PL1.
- [x] Hinged door: Std Door(way), press on a wall and drag into the room: door leaf and swing arc. Door Type
  then reads "hinged", Thickness 1 3/4.
- [x] All window types (mode button x=88; tools x=480 Std, 504 Bay, 528 Box, 551 Bow 5 Sect); Bow 7, 9, 11 from
  Build > Window (alt+b n 7, alt+b n 9, alt+b n 1). Click a wall; bay, box and bow project outward.
  `shots/window-types.png`, test drawing WINDOWS.PL1. Sizes of bay/box/bow not read.
- [x] Fireplace: Build > Fireplace (alt+b r), click a wall: masonry fireplace with hearth. Test drawing FIREPL.PL1.
- [ ] Wall: Railings, Room Definition, Beams, Hatch, Break, 2/8/12 inch. Cabinet: Full Height, Wall, Shelf/Rod.
  Piers: Round, Square. 220V, Symbol Library, Place Outlets. Manual Dimension. (All in help, one topic each.)

### Object dialogs (select, then Edit > Open Item, alt+e o) - `shots/dialogs.png`
- [x] Opened and cancelled, fields as found:
  - Wall Specification: Thickness 2" 4" 6" 8" 10" 12"; Invisible, No Room Def., No Locate, Beam, Railing, Define...
  - Window Specification: Window Type (plan default), Material, Height 36, Width 36, Floor to Top 80, Frame
    Width/Bottom/Depth 1 1/2 (D), Trim Width 3 1/2 (D); OK, Cancel, Default..., Help.
  - Door Specification: Door Style (default), Door Type (doorway), Height 80, Width 36, Thickness, Frame
    Width/Bottom (greyed), Trim Width 3 1/2 (D), Draw closed; Default..., Color...
  - Cabinet Specification: Face Style (plain doors), Special (normal), Item Type, Item Height, Add New, Delete,
    Cabinet Height 36, Width 24, Depth 24, Floor to Bottom 0, Roll out shelves, Glass doors.
- [x] Door Specification lists: Door Style: default, slab, glass. Door Type: doorway, hinged, slider, pocket,
  bifold, garage. (Lists opened and cancelled; no change made.)
- [x] Staircase Specification (select stairs, alt+e o): "Staircase does NOT reach next floor", button "Make
  Reach"; No. Sections 1, No. Landings 0, No. Risers 6, Riser Height 8 1/2, Best Tread 8 9/16; "Best riser height
  of 7 3/16 inches requires 15 risers to reach 108 inches to next floor."; Section # 1, Length 46, Tread Width
  9 3/16, # Treads 5; OK, Cancel, Revert, Style..., Help. Make Reach not tried.
- [x] Stair Style (Style...): Open Underneath (off), Open Risers (off), Large Stringer Base (on), Railing (on)
  2 Inch (chosen) / 4 Inch, Use Exterior Colors (off).
- [x] Fireplace Specification (double-click the fireplace): Height 48, Width 48, Depth 31, Hearth Depth 20,
  Firebox Height 25, Firebox Width 24, Firebox Depth 18, Firebox Offset 0, Left / Right (Right).
- [x] Room Specification (click the floor, alt+e o): Room Name (list), Flooring "carpet 1 (D)", Ceiling Height
  96 (D), "Show ceiling in 3D Windows" (on), "To remove a moulding, set its width to zero.", Crown Mould. Width
  0 Height 96, Chair Rail Width 0 Height 36, Base Mould. Width 5 1/2; OK, Cancel, Default..., Help.
  `shots/specs-stair-room-fireplace.png`
- [ ] Fixture, furniture and railing specifications (fields are in the resources).

### Edit
Menu: Undo Ctrl+Z, Cut Ctrl+X, Copy Ctrl+C, Paste Ctrl+V, Delete Del, Delete Items..., Select Items, Open Item...,
Move Area. Pictures: `shots/edit-window.png`.
- [x] Select: pointer tool (x=16), click an object: red handles, temporary dimensions, size label, and buttons
  "next" (x=480), Open Item (504), Copy (527), Delete X (551). ("next" not tried.)
- [x] Move a window: drag its centre handle along the wall. Move a cabinet: drag it (straight down worked; a
  first diagonal drag moved it sideways only, not explained). Selected cabinet: handles and a rotate triangle.
- [x] Resize a window: select, drag an end handle: both ends moved, label 3030 became 5230 (62" x 36").
- [x] Copy: select, Copy button: tool name reads "Paste", pointer shows a copy sign; click on a wall places the
  copy. Clicking away from a wall: "Cannot create or modify a door or window because you clicked the left button
  too far from any wall." After OK the next click on a wall still placed it (seen once).
- [x] Delete: select the cabinet, Delete key: gone. Ctrl+Z brought it back.
- [x] Undo (Edit > Undo, alt+e u, or Ctrl+Z), after ticking "Undo enable": removed the pasted window; a second
  Undo changed nothing. Menu hint: "Undo the last move, resize or other operation."
- [x] (write stage) Ctrl+X cut a selected cabinet, Ctrl+V and a click pasted it, Ctrl+Z removed the paste, a
  second Ctrl+Z did nothing. Ctrl+C and the menu entries not tried.
- [x] (write stage) Delete Items (alt+e i): Furniture, Single Room, click in the room: loveseat gone, Done.
- [x] (write stage) Move Area (alt+e m): dragged a box over the right part, dragged inside it: walls stretched,
  stairs and cabinet moved, top and bottom exterior dimensions updated, the right-hand one stayed where it was.
- [x] (write stage) Rotate: dragged the loveseat's triangle a quarter turn; turned 90 degrees, then deselected.

### Options
- [x] PlanCheck: box with Next, Hold, Done, Help, "This 1 Total 2": "An exhaust fan (from the symbol library)
  is recommended for all bathrooms." and "At least one room in your plan should be 120 square feet or more in
  size." `shots/plancheck.png`
- [x] Materials List > Build from Plan (alt+o m p): window "[NAME.PL1: Materials]", columns ID, Size, Item,
  Count, Un, Price, Tot. Cost, with Subtotal rows. Click a Price cell, type 12.50, Enter: Tot. Cost $62.50 for
  5. Calculate Totals (alt+o m c). `shots/plancheck-materials.png`, `materials-price-export.png`
- [x] Materials window: File > Export > Materials "Write Materials Export File" (*.TXT); File > Print opens
  "Print Materials List" (Printer, Copies, Setup...), cancelled. Edit, Build, 3D mostly greyed.
  `materials-menus.png`, `materials-reload-print.png`
- [ ] Build from Area, Build from Room; Show Items inside the materials window.
- [x] Set Plan Colors (alt+o s): colours for Dimensions, Room Labels, Text, Std Walls, Nolocate Walls, Beams,
  Wall Hatching, Windows, Doors, Cabinets, Fixtures, Furniture, Electrical.
- [x] Plan Setup (alt+o a): Undo enable, Fixture/Furniture resize enable, Ignore casing for opening resize (all
  unchecked); Unconnected wall min. length 18; Inches scrolled by arrow key 12.
- [x] Dimensions Setup (alt+o d): Place Numbers Above Line (off), Allow Dimensions in Eighth Inches (on),
  Locate Openings Along a Wall (off), interior walls at Center/Surface (Center), Number Height 5, Wall &
  Opening Snap Unit Inches 1 / Unrestricted.
- [x] Show Items (alt+o i), as found in FIREPL.PL1. Checked: Doors, Cabinets, Fixtures, Furniture, Electrical,
  Wall Hatching. Unchecked: Manual Dimensions, Automatic Dimensions, Opening Size, Room Labels (its Area and
  Size greyed), Text, Modules (under Cabinets), Beams, Invisible Walls. OK, Cancel, Help. No box was changed; no
  entry for windows. Help: an X means the type is shown. `shots/show-items-zoom-menu.png`
- [x] (write stage) Reverse Plan (alt+o r): whole plan mirrored, text readable, dimensions mirrored.

### 3D (mnemonic alt+3)
- [x] Plan Overview (alt+3 o): colour 3D of walls, door, window from above; tools select, view angle/colour,
  zoom. `shots/3d-overview.png`
- [x] View Angle (alt+3 v): Top/Elevation/Bottom slider, In/Out slider, Back-Left-Front-Right-Back slider,
  small preview; cancelled. `shots/3d-viewangle.png`
- [x] Select Color (alt+3 s), click a surface: R G B (249 242 211 for the wall), Brightness, Contrast, 20
  swatches, "Wall", Use Second Color, OK, Cancel, Revert, Help, Copy, Paste. `shots/3d-selectcolor.png`
- [x] Place Camera (alt+3 c), then drag from eye toward view: "[..: Camera]" window with furniture, stairs,
  window; buttons for turn and move. `shots/3d-camera-elevation.png`
- [x] Elevate Wall (alt+3 e), click near a wall: "[..: Elevation]" line drawing of that wall with window and
  toilet (same picture).
- [ ] Camera turn/move buttons, Remove 3D, printing/saving a 3D view.

### Window and floors
- [x] Show Floors (alt+w s): columns Found., 1st, 2nd, 3rd, 4th; rows Working Plan, Reference Plan, In Memory;
  a Build button under each. `shots/show-floors.png`
- [x] Build 2nd (needs the 1st): "New Working Plan": Derive new ... from the 1st floor plan / Make new (blank)
  plan / Switch current ... plan to represent ... The same for the foundation. `shots/floors-build.png`
- [x] Foundation then shows "Foundation Setup": Wall Thickness 8, Wall Height 24, Footings Width 18, or Piers:
  Diameter 12, Depth 96, Max. Separation 96; Done. Footings are drawn dashed. `shots/foundation.png`
- [x] Switch floor: tick its Working Plan box, OK.
- [x] Zoom: mode button x=280 (or Window > Zoom), drag a box: "Pick an area to magnify to fill the window by
  surrounding it with a box." Tools x=480 Zoom, 504 Undo Zoom ('Undo the last "Zoom Window" operation, returning
  to the previous view.'), which restored the view; 528 and 551 are Move Out and Fill Window by help order.
- Window menu as seen: Zoom, Undo Zoom, Move Out (x2), Fill Window F6, Color Off, Hide Toolbar F5, Reference
  Toggle, Swap Work-Ref, Show Floors..., Tile Shift+F6, Cascade Shift+F5, Arrange Icons.
- [x] (write stage) Reference plan: DIMS 2nd floor working, 1st ticked as reference, alt+w e: the 1st floor's
  walls, window, doorway and stairs drawn over in other colours (no furniture, fixtures, dimensions); alt+w e
  again hid it. Swap Work-Ref (alt+w w) swapped floors. With two floors the Zoom mode tools are Reference x=480,
  Swap 504, Zoom 528, Undo Zoom 551, Move Out 575, Fill 599.
- [ ] 3rd/4th floor, Move Out, Fill Window, Color Off, Hide Toolbar, Tile, Cascade, Arrange Icons.

### Export and print
- [x] File > Export > DXF Current (alt+f e d), DXF All (alt+f e a): "Write DXF File" dialog, name, Enter.
- [x] Metafile (alt+f e w): first drag a box on the plan, then "Write Windows Metafile" name, then "Metafile
  Size": Width 6, Height 3.805 (inches), Wall Line Thickness (blank). `shots/wmf-size-print-dialog.png`
- [x] File > Print: "Printer: Apple LaserWriter II NT: FILE", Color (greyed), Copies 1, Wall Lines 3, Current
  Screen / Entire Plan/View, Scaling Full Page 100 % or 1/4 Inch = 1 foot. Printed at 1/4" to
  `c:\3dhome\dims1.ps` through Windows "Print To File". `shots/print-to-file.png`
- [ ] Print Setup dialog, printing a 3D view or elevation.

### Help
- [x] Help file read by script. [ ] Help menu items in the program.

### CAD menu
- [ ] The resources have a greyed **&CAD** menu (Line, Arc, Box, Oval, Circle, Point, snaps, CAD Setup, North
  Pointer), dialogs for CAD items and a DEMO about box from "Chief Architect". Not seen in this program's menu
  bar; leave it out of the guide unless found.

## Data job (31 Dec 2026)
- F3, F6 and F9 work when sent as X key codes 69, 72, 75 (by name, xdotool F3/F6/F9 did nothing: earlier notes).
- Ceiling height typed as 120 in Room Specification was kept as 103 1/2 (dialog after reopening).
