# Sierra LandDesigner 3D 7.0: what was explored

## For the writer
(Updated after the third session; the guide is written: `../guide.md`, review notes `review.md`.)
**Tried:** new, save, save as, open after restart, exit, fence, path, pool, patio, plant, note (incl. editing its text), Lot, House,
Slope, Irrigation and Garden Bed wizards, Roads, Symbols, Visible Layers, Plant Labels, copy and paste, Dynamic F/X panel,
Age Plants, Recorder Options window, Print dialog, 3D view, 3D Photo, Export Bitmap, Delete, Undo, Options, Spec Sheet,
Plant Search, Shopping List + export, Finish tab, right-click menu in the plan.
**Only from help/screen text:** actual printed output, Print Preview/Setup, playing a walkthrough, snapshots, virtual tour, Material
Painter, own objects/materials, mail, Resources, Design Guide, Designer Gardens, Ruler, Drag Select, Group, Lock, Drip parts, Edging.
**Traps**
- A new design (Start a New Design / File > New) opened on the Lot Wizard in this session.
- Pointer moves are sometimes lost in the emulator: use `move X Y`, `wait 2`, then `click`, and look at the result.
- A double-click on a fence's middle handle does nothing; double-click elsewhere on the line.
- File > Open: click File, `keys o`, wait 15, type the path. Saved designs reopen on the step where they were saved.
- A square sprinkler or a patio thumbnail must show a green frame (selected); sprinklers need dragging.
- Metric units and other options persist across restarts (this disk now has metric on).
- A printer "Apple Color LaserWriter 12/600" on FILE: is now installed on the work disk.

## Third round (screenshots in work folder `f/`, contact sheets `s*.png`)
- [x] Irrigation Wizard, 4 steps: "Choosing a system" text; "Place sprinklers" (Lot > Irrigation > Sprinklers, 8 patterns; click
  then click did nothing, dragging placed them, blue coverage lines); "Place pipes and valves" (Pipes: 4 items; valve dragged, pipe
  by click, click, double-click); "Drip irrigation" (Drip: emitters and 2 lines, none placed); Done. (`s13`, `s17`, `s19`, `s21`)
- [x] Garden Bed Wizard, 4 steps: Beds (free-form + 19 shapes, More), Clusters > Top Picks, Plants > Annual > Generic Shapes,
  Edgings ("To stop drawing the edging, click the right mouse button or press the Enter key"); Done goes to Irrigation. (`s23`)
- [x] Roads (Lot > Pavement > Roads, 4 surfaces): drag gives a rectangle with two sets of handles. Driveways not opened. (`s31`)
- [x] Symbols (Lot > Utilities): first icon dragged = "Gas Line" marker line. Others not placed. (`s31`)
- [x] Visible Layers: Foliage*, Slope Detail, Utilities and Symbols*, Sprinkler Coverage*, Plant Labels, Your Notes* (* ticked).
  Plant Labels ticked shows names. (`s27`, `s29`)
- [x] Plan right-click on nothing: No Selection for Specs... (Enter), Group Objects, UnGroup Objects, Plant Labels..., Select Object.
- [x] Copy/paste: Ctrl+C, Ctrl+V on a bed gave a copy on top of it; dragged away. Ctrl+A showed no handles (not settled). (`s29`)
- [x] Dynamic F/X > Mini View: Cast Shadows Date/Time/Latitude 38, Animate Shadows Slow-Fast, One Day, One Year; Growth Over Time
  "Age Plants: N Years", Reset Age; season slider Spring/Summer/Fall/Winter; Draft Mode. Age 10 on a tiny annual showed no visible
  change. Shadows not animated. (`s35`, `s37`)
- [x] Recorder Control > Walkthrough: "Recorder Options", tabs Walkthroughs, Snapshots, Virtual Tour; Record, Play, Stop, Save,
  Delete, Render 3D photo quality. Nothing recorded. (`s35`)
- [x] Print without a printer: "Before you can print, you need to install a printer..." With one: Ctrl+P opens the Windows Print
  dialog. Printing to a file not completed (call limit). (`s35`, `s85`)
- [x] Finish tab: Design Review, Print Plans, Shopping List; Problems tab, "Review All" (from screen text, not run). (`s87`)
- [x] The guide's first garden followed from a fresh start, saved, program restarted, reopened; all there, height 1.219m. (`s59`-`s85`)

## Screens and tools
- [x] Start screen: Start a New Design / Designer Gardens Library / Open a Saved Design / Open Most Recent... / Help / Quit.
- [x] Tabs: Start (Welcome, Interview), Site (Lot, House, Slope, Symbols, Roads/Driveway), Design (Hardscape, Structures,
  Plants, Gardens, Irrigation, Dynamic F/X), Finish. New Design opens Start > Welcome with a "Getting Started" button.
- [x] Guide panel (left): text for the current tab, a Tutorial button, Mini View tab.
- [ ] Lot Wizard step 1 of 3 (seen, not completed): "Enter the size you want for your lot. The maximum allowable size is
  1000' or 300m; the minimum size is 5' or 2m." Width, Depth (100), Change 3D Ground..., Change 3D Backdrop..., Next.
- [ ] Over the plan: zoom in, zoom out, Visible Layers, Ruler, Drag Select. [x] 3D, Top, Note.
- [x] Note: click the icon, click the arrow point, double-click where the label goes: a "Notes" label. Double-click the
  label: "Text and Background Properties" (Font, Font style, Size, Strikeout, Underline, Color, Script, Text, Show
  Arrowhead, Draw Border, Background Color).
- [x] Toolbar categories: "Hardscape" > Decks, Edging, Fences, Gates, Paths, Patios, Pavement, Railings, Raised Beds,
  Rocks, Stairs, Walls, Water; Fences > "Metal". Plants > "Annuals" > "Generic Shapes". Search: Plants, Objects (not tried).
- [x] Draw Type fly-out: lines offer multi-line and single line; areas offer rectangle, polygon, circle, free form
  and a fifth button (icons only). "None" when no object is picked.
- [x] Fence: thumbnail, click, click, double-click to end. Selected: stretch handles at ends and midpoints.
- [x] Patio: rectangle and circle by dragging. Selected: handles and a round handle below (rotation, not tried).
- [x] Plant: thumbnail, one click in the plan.
- [x] Spec Sheet (double-click an object): tabs Basics, Personal Notes, Price; Replace With...; Lock Size, Lock Size &
  Location; for areas Materials and Lock Materials. Fence shows Length, Depth, Height, Height Above Ground. Press OK with
  the mouse: Enter in the Height box did not close it.

## Menus (from the resources of ld3d.exe; [x] = tried)
**File:** [x] New (Ctrl+N), [x] Open... (Ctrl+O), [ ] Open Designer Gardens..., [x] Save (Ctrl+S; dialog starts in folder
`Designs`, type "Sierra LandDesigner 3D Design (*.3dl)", name "Design1"), [x] Save As..., [ ] Save as Sample File...,
[ ] Mail this Design..., [x] Export Bitmap... (greyed outside 3D view; worked in Wine), [ ] Print... (Ctrl+P),
[ ] Print Preview, [ ] Print Setup..., [ ] Exit

**Edit:** [x] Undo (Ctrl+Z), Cut (Ctrl+X), Copy (Ctrl+C), Paste (Ctrl+V); [x] Delete (Del key);
[ ] Select All (Ctrl+A), Select None, Drag Select, Group Objects, UnGroup Objects, Lock Selected In Place,
Clear Your Object Bar, Options...

**Features:** [ ] Add your own Objects..., Add your own Materials..., Material Painter...
- [ ] Wizards: Interview, Irrigation, Garden Bed; [x] Lot, House, Slope (see "Second round")
- [ ] Render: Render This View..., Render Recorded Snapshots...
- [ ] Recorder Control: Walkthrough..., Snapshot..., Virtual Tour...
- [ ] Dynamic F/X: Shadow Caster, Growth Over Time, Seasonal Change
- [ ] Design Review, Shopping List..., Resources...

**View:** [ ] 2D View, 3D View, Zoom (Zoom In, Zoom Out, Zoom to Lot Size), Search Options (Plant Search..., Object Search...)

**Design Guide:** [ ] Contents, Search..., Chapters 1-8 (Ideas, Design, Preparing, Building, Selecting Plants, Planting
Techniques, Tools, Materials)

**Help:** [ ] Contents, Credits, About..., Version...

**Before a design is open:** [ ] File (New, Open, Open Sample..., Exit), Features (Options..., Cartoon Color Mode,
Plant Finder), Help (Contents, Guided Tour, Tips & Tricks, Using Help, Credits, About, Version)

**Pop-ups:** [ ] plan: Object Specs..., Group Objects, UnGroup Objects, Plant Labels...; 3D: Mouse WalkAbout, Mouse Edits
Objects; pull handle: Split (add a point), Join (remove a point), Change curve/line; own-object bar: Remove This Object,
Clear Your Object Bar.

Also in the resources, not seen on screen: a second in-place menu set (Move, Windows, Export Shopping List) and a
developer "Debug Mode" menu (Convert AI, Verify DB, Object Links).

Screenshots: `../testdata/*.png`; others only in the work folder `shots98/`.

## Second round (all tried in Windows 98; screenshots in work folder `x2/`, `*-s.png` half size)
### Site tab (sub-tabs y=74: Lot 15, House 70, Slope 137, Symbols 210, Roads/Driveway 300)
- [x] Lot Wizard 1 of 3 "Set scene size": Width, Depth (100'), Change 3D Ground... (Material Picker, "Ground Material": Colors,
  Fabric, Ground Cover, Metal, Stone, Tile, Wall Cover, Water, Wood, Other, My Materials > Custom Materials; Search Materials;
  Add Materials..., Material Painter...; `lw1`), Change 3D Backdrop... (not opened), Next.
- [x] 2 of 3 "Create property lines": object bar "Property Lines" with lot shapes. Clicked the L shape, then the plan: a dashed
  outline with diamond handles (corners and mid-sides), stretch triangles and a rotation dot (`lw2`).
- [x] 3 of 3 "Set North": the North Arrow Compass in the middle; "drag the black dot" to rotate (not rotated); Done.
- [x] House Wizard 1 of 7 "Choose a template or sample": square, L, T, fourth shape, or "Use a finished sample home".
  Leaving early asks: "If you leave the House Wizard now, no house will be created. To create a basic house block, continue at
  least through step 4. Are you sure you want to quit?"
  2 "Dimensions": A 45', B 30', Rotate and Flip buttons. 3 "Attributes": Roof Type Gable/Hip/Flat (Hip), Roof Slope slider,
  Roof Overhang Yes/No, Number of Stories 1/2/3, Wall Material..., Roof Material..., Trim Material.... 4 "Adding house blocks"
  (bar "House Block"). 5 "Windows and doors" (3D view, bar Doors > Entry > Single, "More"; Height, Mouse Moves Objects /
  Mouse WalkAbout; Mini View = camera on a circular track). 6 "Other details" (bar Parts > Chimneys). 7 "Place house on your
  lot"; Done. Only the default block was built (`h3`-`h7`). Double-click the house later to return (screen text).
- [x] Slope Wizard 1 of 2 "Cross section": Maximum Ground Height 20', a height box for each of the four sides (10'), Reset
  Tilt, Advanced. Typing 16' in the top box set the bottom one to 4' (tilts about the middle). Advanced shows a profile with
  Reset Profile and a radio button left and below (direction); dragging the middle point bends it (`sl4`).
- [x] 2 of 2 "Fine detail": bar Terrain > Mounds & Holes, 6 shapes (3 marked as drawable). Clicked the 4th (mound), clicked the
  plan: mound with four triangles and a rotation dot (`sl6`). Done goes on to Symbols.
- [ ] Symbols (screen text: labels for wind, noise, views; "will not show up in 3D View"): object bar Lot > Utilities with symbol icons seen (`x2/r3`), none placed. Roads/Driveway not opened.

### 3D view
- [x] 3D tab (242,99), about 45 s. Bar below: 3D Photo (462,690), View (helicopter 520,662 / person), move arrows, Height
  box (5'), Tilt. Status: "Drag mouse to walk around! Adding <Shift> will move sideways; Adding <Ctrl> will change height".
  Helicopter goes to Height 60', looking down (`v4`).
- [x] File > Export Bitmap... (enabled only in 3D): Save As, types "16-bit image (*.bmp)", "8-bit image (*.bmp)", "All Files".
  16-bit saved: `../testdata/view16.bmp` (24-bit, 804 x 517). [ ] 8-bit: offered, not written (floppy trouble).
- [x] 3D Photo = "Render 3D View": Date (Today), Time (Now), Camera Lights (Available Light), Rendered Image Size 160x120
  (small, but fastest), 320x240, 640x480, 800x600, 1024x768 (large, but slowest), Custom Width/Height; Anti-Alias On; Start
  (becomes Stop, "Percent Complete"), Save, Cancel, Help, Recorder Options. 160x120 reached 14% in about a minute. Cancel asks
  "Do you want to save your image before closing?" Yes/No/Cancel (`p3`).

### Design > Hardscape, draw types
- [x] Category pop-up (197,655): Decks, Edging, Fences, Gates, Paths, Patios, Pavement, Railings, Raised Beds, Rocks, Stairs,
  Walls, Water. Water has a sub-category "Pools". Thumbnails with a small pencil mark are shapes you draw.
- [x] Draw Type fly-out for a path or pool, top to bottom: rectangle (916,531), polygon (560), circle (588), free form curve
  (616), line (644, not tried). (`d12`)
- [x] Free form: click points (it is not a freehand drag), double-click to close; a smooth closed curve, "Concrete Slab Path",
  Perimeter 167', Area 1461 ft2; a second double-click opens the Spec Sheet.
- [x] Polygon: click corners, double-click to close; pool "Pool", material "Pool Water", Perimeter 68.328m, Area 97.036m2.
  Price tab: Low $25.00 / Medium $35.00 / High $50.00 / Yours, Units sq. ft., "Add to the shopping list", Total installed
  price $36,556.96. While drawing, the length of the segment is shown at the pointer.

### Editing
- [x] Delete key; Ctrl+Z restores; repeated Ctrl+Z undid the drawing itself. [ ] Ctrl+C / Ctrl+V: tried with nothing
  selected only. Edit menu with nothing selected: Undo, Select All (Ctrl+A), Drag Select, Options... enabled; Cut, Copy,
  Paste, Delete, Select None, Group, UnGroup, Unlock Selected, Clear Your Object Bar greyed.
- [x] File > New on a changed design asks "Save changes to house?" Yes/No/Cancel. Recent files are listed above Exit.

### Options (Edit > Options...), "Options for LandDesigner 3D"
- [x] Program: "How fast do plants grow in your area?" Slow - Average - Fast; Hide plant photo insets in object bar (for
  speed); Show All on Shopping List; Walkthrough Sound (Ambient Wave, Foot Steps, Crunchy Footsteps, Percussion Bounce, Royal
  Age, Aboriginal WalkAbout, Arts and Crafts, Classical 1, Classical 2, ...), Program Sounds, Audition.
- [x] View: Scene Lighting Dim-Bright; Quality: "Full Light, all materials (slowest, highest quality)", "Minimal light, all
  materials (intermediate speed)", "Full light, no materials (fastest)"; Use 3D Hardware Acceleration if available; Display 3D
  ground beyond site boundary; Change 3D Ground/Backdrop; 2D View: Display Grid, Display Metric Units, Hide Area Fills, Enforce
  minimum and maximum sizes, 2D Grid Spacing 10' + Default, Plant Labels...; 3D Photo: depth-of-field blur, time-of-day shading.
  Grid and Metric turned on and seen; they stayed on.
- [x] Design Review: checkboxes (all on): trees too close to house; plants shaded by other plants; evergreens blocking sun on
  south side; driveway too narrow; path too narrow; irrigation exists; plants survive the zone; plants too close; generic
  placeholders; deck too close to lot line; deck has railing; shed too close to lot line; size of lawn; more below the scroll.

### Plants, lists
- [x] Plant Search (Search Plants button 37,680): Search by Name; or by Type, Shape, Height, Usage, Sunlight, Flower Color, Bloom
  Season, Plant Features, Zone, Soil; Deciduous, Evergreen, Show Custom Plants; Clear Search Items; 4666 Matching Plants; Sort by
  Common/Botanical Name; tick plants and Add ("Checked items will be added to Your Object Bar"); View Plant Info; Add Custom
  Plant.... Plant Info: photo, Description and Attributes tabs, speaker button, Prev/Next Plant. (`f1`, `f2`)
- [x] Features > Shopping List...: columns Name, Size, Quantity, Unit Price, Subtotal, Notes; grouped (Structures); Total cost;
  Expand/Collapse All Categories; Export Spreadsheet (writes tab-separated "Text Files (*.txt)": `../testdata/shopping-list.txt`;
  the dialog took over a minute); Print... (not tried); Close. The export gave the area in sq. ft. although the list showed m2.
