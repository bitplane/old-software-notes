# 3D Landscape 1.0: checklist of everything

## For the writer
**Writing stage done (29 Dec): guide.md written; what was checked since this list, and what is still open, is in review.md.** The "not tried" line below is out of date.
**Tried** (screenshots in `shots/`, `*-sheet.png` = many on one): placing all 58 tools; save, Save As, open, reopen after restart, Revert to Saved; Cut, Copy, Paste, Delete, Select All, Mark as New/Existing; every View command; 3D View; Slope Dig, Fill, Smooth, all four Tilt arrows, Reset; inspectors (see below); Materials Estimator; Plant Selector: Local Conditions, Find All, Find By Name, Find By Attributes (dialog); Print Setup, Print to a file; Shadow Caster; Growth Over Time; Tape Measure; Note; landscape size, grid, labels, XY location; How-To Guide contents, 8 chapter pages, 5 estimators (opened only).
**From the help only** (`3DLAND.HLP`; extract with helpdeco, 272 pages: read "Tips and Tricks" first): curves by dragging the Split handle; Shift-click multi-select; Shift-drag moves straight; double-click a tool icon to keep it (push pin); Locked; sweep and range of sprinklers; zone map; deck heights with "Height Above Ground".
**Seen in the menu or on screen, not tried:** File > Exit; Play Sounds; Help > Contents, Tutorial, Balloon Help toggle (About text is in `../try.md`); How-To menu entries (the chapters were opened from the Contents page), Previous Topic, Search, topic pages, Survival Guide "Toll Free Numbers"; Zone Map...; an attribute search with a filter set; Materials List... from a project inspector; Wall Color.../Roof Color...; Notes..., How-To buttons of inspectors; splitting edges into curves; inspectors of Door, Window, Steps, Downspout, Garage, Garage Door, Sidewalk, Driveway, Property Line, Wall/Raised Bed/Edging, Trellis, Arbor, Planter, Bench, Drain, Meter, Buried Line, Furniture, BBQ, Plant Bed, Arrow, Bubble, Compass; typing numbers into estimators.

**Traps**
- Needs 256 colours; in 16 it says "Too Few Colors: 16" and runs (see how-to.md).
- "Save changes before opening new file?" has Yes as default: Return saves over the file (Reset or Tilt included).
- Slope > Reset flattens at once, without asking. The terrain does not show in Top View.
- Inspectors: Escape closes some (Sprinkler Head, FloodLight) but not others (plant and project kinds, Overhead Utility): use Cancel. With a project inspector open, typing a letter changes its Type drop-down.
- Trees and shrubs: drag from the icon or click the icon then draw; after choosing a species with OK in Plant Library Results, one click on the plot places it.
- Window, door, steps, garage door, downspout need a house or garage beside them: "No house is close enough to attach this item to."
- Enter = Inspect Item. Some items answer "Nothing happening here, please move on." / "Thanks for inspecting this object, but there is really nothing interesting to say about this item." (seen on an attached item).
- File > New keeps view settings (grid, labels) and the north direction from the drawing before.
- Growth Over Time is only a preview: a file saved after it was byte-for-byte the same in content as before ("Redisplay the scene temporarily using the future ages").

## Sources of this list
Menus: resource type 284 of `BIN\3DLAND.EXE` (NE) and screenshots of each menu. Dialogs: resource type 315. Tools: the Spiral Binder tabs on screen.
Program help: `3DLAND.HLP` (272 pages), turned to text with helpdeco (work folder `hlp/help.txt`).

## Menus
### File
- [x] New (Ctrl+N)
- [x] Open... (Ctrl+O)
- [x] Save (Ctrl+S)
- [x] Save As...
- [x] Revert to Saved
- [x] Print... (Ctrl+P)
- [x] Print Setup...
- [x] Exit (Alt+F4)
### Edit
- [x] Cut (Ctrl+X)  [x] Copy (Ctrl+C)  [x] Paste (Ctrl+V)  [x] Delete (Del)
- [x] Select All (Ctrl+A)
- [x] Inspect Item... (Enter)
- [x] Mark as New/Existing...
### View
- [x] Top View  [x] 3D View  [x] Slope View
- [x] Zoom In  [x] Zoom Out  [x] Zoom to Fit Page
- [x] Show Foliage (on)  [x] Show Utilities (on)  [x] Show Tools (on)  [x] Show Labels (off)  [x] Show Shadows (on)  [x] Show Sprinkler Coverage (on)
### Options
- [x] Landscape Size...  [x] Show XY Location  [x] Show Grid  [x] Grid Spacing...  [x] Play Sounds (on)
### How-To (menu of the Guide)
- [x] Contents  [x] Previous Topic  [ ] 1 Gallery of Ideas  [ ] 2 Designing Your Landscape  [ ] 3 Preparing the Site  [ ] 4 Building Projects  [ ] 5 Selecting Plants  [ ] 6 Planting Techniques  [ ] 7 Tools  [ ] 8 How to Buy Materials
### Help
- [x] Contents  [x] Tutorial  [x] Balloon Help (on)  [ ] About 3D Landscape...
### Debug (in the resources only; not on the menu bar)
"Super Secret Development Stuff": 640x480, 800x600, Tab Color, Match Top Tab Color, Page Color, Compress Tabs, Revert Pointer, Warp Pointer, Max Button, Posterize Slope, Outline Billboards, Debugging Polygon, Tessellate 3D View, Draw 3D Ground (Sides) First.

## Buttons above the binder
- [ ] Top View  [ ] 3D View  [ ] Slope  [x] How-To Guide  [ ] Zoom In  [ ] Zoom Out
- [x] Materials Estimator  [x] Plant Selector  [x] Shadow Caster  [x] Growth Over Time

## Spiral Binder tools (placing)
- [x] Lot: Prop. Line, Road, Sidewalk, Driveway
- [x] House: House, Steps, Window, Door, Garage, Garage Door, Downspout
- [x] Trees: Round, Pyramidal, Oval, Irregular, Weeping, Broad-sprd, Vase, Columnar
- [x] Shrubs: Mounded, Round, Vase, Prostrate, Arching, Trailing, Horizontal, Pyramidal
- [x] Plants: Vine, Hedge, Ground C., Lawn
- [x] Project: Retain. Wall, Patio, Walkway, Stairs, Fence, Gate, Wall, Raised Bed, Edging
- [x] Struct: Shed, Trellis, Arbor, Gazebo, Deck, Pool, Planter, Bench
- [x] Utility: Overhd. Line, Buried Line, Meter, Drain, Light, Sprinkler
- [x] Other: Fountain, Pond, Boulder, Furniture, BBQ!, Plant Bed
- [x] Tools: Note, Arrow, Bubble, Compass, Tape Meas.

## Dialogs (resource type 315)
- [x] Inspector (several kinds)  [x] Plant Inspector  [x] Hedge Inspector  [x] Landscape Size  [x] Grid Spacing  [x] Mark new or existing?
- [x] Note text box  [ ] Shadow Caster  [x] Materials Estimator  [x] Plant Selector  [x] Find Plants By Name  [x] Find Plants By Attributes
- [x] Plant Library Results  [x] Set Local Conditions for Plant Searches  [x] USDA Hardiness Zone  [ ] Growth Over Time  [x] Print (3 kinds)

## What happened (tried items)
- **New**: asks "Save changes before opening new file?" Yes / No / Cancel when unsaved. **Save As**: "Save As" dialog, type "3D Landscape Files", folder `c:\\btw\\3dland\\bin`; title then shows the path. The last saved file reopens at the next start. (menu1.png)
- **Menus** as photographed: menu1-5.png. Edit items are grey without a selection; the whole Edit menu is grey in 3D View.
- **Tools** (tabs.png): each places one item by dragging on the plot; status bar then reads "<Name Selected> DOUBLE CLICK: Inspect - DRAG: Move - CLICK: Select other - SHIFT CLICK: Select multiple". Hovering an icon: "CLICK: Change tool to ... - DRAG (onto canvas): Tear a copy off - DOUBLE CLICK: Let you use tool multiple times". Note opens "Enter the text of the note". Tape Meas.: a drag gives a box "Measurement / Length: 44' 8\"" (t4.png).
- **House Inspector** (i1.png): Area "1621.38 sq.", Perimeter 163' 10", Existing Item, Locked, Height 8.00' (set to 12), Wall Color..., Roof Color..., OK, Cancel, Notes..., How-To.
- **Ctrl+A, Ctrl+C, Ctrl+V** with one shrub: a second copy appeared, both labelled "Shrub" with labels on (op1.png).
- **3D View** (v1, v3.png): "Rotate Camera" with up, down, left, right buttons, checkbox "Slope Detail"; right rotation and Zoom In work. On a sloped plot it asks "Suggestion: You can get a dramatically more realistic (albeit slower) rendition of the ground by enabling slope detail in 3D view. Shall I enable it for you?" Yes draws a triangle mesh (v5.png).
- **Slope** (sl1, sl3.png): "Grading:" Dig, Fill, Smooth; "Height:" +5' to -5'; "Tilt:" four arrows; Reset. Top arrow: "Click here to make your landscape slope down towards the top of the screen". Fill at +3' dragged on the plot paints lighter squares; status shows "Height: 2' 5\"".
- **Materials Estimator** (me2.png): Show Detail, Show Existing, OK, Cancel, Print..., How-To; columns Description, #, Units, Est. Price, Your Price (editable), Subtotal, Notes. House and garage are $0.00. Project items list materials, e.g. "22' 5\" Brick Edging $107.80" (68 bricks at $0.45, mortar, concrete mix, rebar, sand, forms, nails) and "249.44 sq. ft. Concrete Patio $480.08" (3.32 cu. yd. ready-mix at $75.00, $50 delivery, gravel, mesh...).
- **Plant Selector** (ps1, ps2.png): "What type of search would you like?" Find By Name..., Find All..., Find By Attributes..., checkbox "Limit Search to Local Conditions" (on), Local Conditions..., Cancel. Find All: "437 Plants Found", list, then for the chosen one Mature Size, Use, Hardiness Zones, Flowers, Sunlight, Water, Soil, Maintenance, text, two pictures; OK, Search Again... (grey), Cancel, How-To. Escape does not close it.
- **Shrub Inspector** (pl1.png): name and Latin name, Width 4.00', Height 5.00', Age 0, Set Size to Default, Set Size from Age, Price $30.00, "Existing Plant (used by Materials Estimator)", Locked, Select Plant..., Detailed Info..., Your Notes..., OK, Cancel, How-To.
- **Growth Over Time** (gr1.png): small box, "Age plants by [5] years", Update Plant Ages, Exit. Preview only.
- **Shadow Caster** (sh1.png): "Cast Shadows" Date (12/29/26 = the clock), Time, Latitude 38; "Animate Shadows" Over a Day, Over a Year; "Note: To account for the direction of north, use the Compass Rose from the Tools page."; How-To, OK, Cancel. Opening it lengthens the shadows at once. Over a Day was pressed; the animation was not examined.
- **Options**: Landscape Size: Length 80', Width 100' (length set to 60: size60). Grid Spacing: "Top View Grid Spacing: 5'" (op4.png). Show XY Location adds "X: 34' 8\" Y: 37' 2\"" at the right of the status bar.
- **How-To Guide** (ht1.png): "Contents": chapters 1 Gallery of Ideas to 8 How to Buy Materials; Estimators: Screening for Privacy, Rough Grading, Choosing a Lawn Grass, Improving the Soil, Concrete; Survival Guide: Toll Free Numbers; side buttons Backtrack, Search, Help, Designer, Exit. The Concrete estimator was clicked (ht2.png, not looked at: open).

## Second round (same day)
Driving scripts, one per menu, in `tools/`: view-menu.sh, edit-menu.sh, slope-menu.sh, inspectors.sh, plants.sh, howto.sh.

### View (shots/view-sheet.png; on a drawing with house, tree, sprinkler, overhead line, note; each switch added to the ones before)
- Show Labels: names the kind on each item ("House", "Tree", "Sprinkler Head", "Overhead Utility"); the note has none.
- Show Foliage off: the tree becomes a thin circle outline. Show Utilities off: the overhead line goes, the sprinkler's circle stays. Show Tools off: the note goes. Show Shadows off: no shadows. Show Sprinkler Coverage off: only a dot is left of the sprinkler.
- Zoom Out twice shrinks the plot in two steps; Zoom In goes one step back; Zoom to Fit Page restores the full size.

### Edit and Revert (shots/edit-sheet.png)
- Cut removes the selected tree, Ctrl+V puts it back in the same place, selected. Delete key removes it. Select All puts handles on everything (a selected note turns black).
- Mark as New/Existing...: box "Mark new or existing?": "Do you want to mark all the selected items as new or existing? New means that the items don't currently exist in your yard; you will buy or build them. Existing means the items are already in your yard; you won't need to buy them. By default, items which you create in this program are marked as new. This is information can be used by the Materials Esitmator. Note: You may view or change this attribute for an individual item by inspecting it (double clicking on the item in 2D view). The \"Existing\" checkboxes in the inspector windows hold this information." (program's wording) Buttons New, Existing, Cancel. Existing ticks "Existing Item" in the inspector (pair mixed/mixedex).
- File > Revert to Saved: box "Revert": "Ignore changes and reload last saved version of file?" OK / Cancel. OK brought the cut tree back.

### Slope (shots/slope-sheet.png)
- Dig: pick Dig and a height (-3'), drag over the ground: grey squares, status "Height: -3'". Smooth: drag over the patch and its edges soften (deepest point -3 to -2.37 ft after five strokes).
- Tilt left, right, bottom: balloon "Click here to make your landscape slope down towards the left of the screen" (right, bottom likewise); shading shows the fall. Reset: "Click here to reset all of the slope information in your landscape".

### Inspectors (shots/insp-sheet.png; all have OK, Cancel, Notes..., How-To, Existing Item, Locked unless said)
- Deck: Area 249.44 sq., Perimeter 63' 3", Height 3.00'. Pool, Pond, Road, Lawn: Area and Perimeter only. Shed: also Height 6.00', Wall Color..., Roof Color....
- Gazebo, Fountain, Boulder, FloodLight: "Size" Width, Length, Height (12 x 12 x 12; 3 x 3 x 4; 2 x 2 x 1; .75 x .75 x 1.50), "Height Above Ground" 0.00', Area, Perimeter.
- Tree: "Round Shaped Tree." "Generic", Width 14.00', Height 14.00', Age 0, Set Size to Default, Set Size from Age, two pictures, Price $50.00, "Existing Plant (used by Materials Estimator)", Locked, Select Plant..., Detailed Info..., Your Notes....
- Hedge, Vine, Ground Cover: Common Name(s), Botanical Name "Generic", columns Actual / Typical / Mature for Width and Height, Spacing (Actual, Typical), Price per Plant, Total Price, "Plant Library": Find By Name..., Find All..., Find by Attributes.... Hedge 4' x 4' (mature 7' x 7'), spacing 3', Total Length 22' 5", $30.00 each, $210.00. Vine 7' x 10' (mature 10' x 15'), spacing 3', $5.00, $30.00. Ground cover 1' x 3" (mature 2' x 6"), spacing 1', Total Area 249.44 sq. ft., $5.00, $1,245.00.
- Sprinkler Head: "Coverage" Range 15', "Sweep: 360 deg."; "Location" X, Y; "Existing Sprinkler". Overhead Utility: Length 22' 5".
- Seen on screen, screenshots not kept: Patio (Type drop-down "Concrete", Area, Materials List ...), Walkway (Type, "Brick" shown), Stairs (Type "Landscape Timber", Height 0.17'-0.19' from one opening to another), Fence (Type "Picket", Height 4.00', Length 22' 5"), Gate (Type "Wood", 4.00'), Retaining Wall (Type "Gravity-Stack Concrete", Height 3.00', Width 1.00'); all with Materials List ....

### Plant searches (shots/plant-sheet.png)
- "Set Local Conditions for Plant Searches": "Hardiness Zone" Zone [Any], Zone Map...; "Soil pH" Acid, Neutral, Alkaline; "Soil Type" Clay, Loam, Sand; "Soil Attributes" Organic, Well Drained, Poorly Drained, Moist, Dry; OK, Cancel, How-To.
- "Find Plants By Name": "Enter a [partial] name to search for:", "Find Plants of Type:" Tree, Shrub, Vine, Ground Cover (all ticked), Search..., Cancel, How-To. "rose" + Return: "Plant Library Results", "23 Plants Found", first "Cistus ladanifer (Crimson-Spot Rockrose or Brown-Eyed Rockrose)", with Search Again... active.
- "Find Plants By Attributes": Type, Shape, Deciduous, Usage, Height, Sunlight, Water Prefs, Flower Color, Flower Season, Maintenance (all "Any"), "Number of matching Plants: 437", Search..., Cancel, Local Conditions >>, How-To.

### Printing (shots/print-sheet.png)
- Print Setup: Default Printer / Specific Printer, Orientation Portrait / Landscape, Paper Size, Source, OK, Cancel, Options.... (Windows printer here: Apple LaserWriter II NT on FILE:.)
- Print: "Scale To Fit Page" or "Print To Scale:" 1, 1/2, 1/4, 1/8, 1/16, 1/32, 1/64 Inch "= 1 Foot (1x1 pages)" (the page count shown), OK, Cancel, Setup.... OK, then Windows "Print To File" / "Output File Name:". plants.lnd at 1/64 inch gave a one-page PostScript file of 158 KB.

### How-To Guide (shots/howto-sheet.png; open with the button above the binder)
Every page shows a balloon "The picture could not be displayed because of an authoring error." (cause unknown; it covers the first topic names). Chapter pages carry advertisements. Side buttons: next/previous arrows, Back Track, Contents, Print, Search, Help, Designer. Topics that could be read:
1. Gallery of Ideas: ..., An Informal Landscape, A Yard for Contemplation, A Terraced Yard.
2. Designing Your Landscape: ..., Deciding What You Want, Where to Put It?, How Big to Make It?, Using Sun and Shade, Screening for Privacy, Buffering Noise, Buffering Wind, The Artistic Side of Design, Working with Pros.
3. Preparing the Site: ..., Protecting Plants and Structures, Clearing the Area, Controlling Weeds, Rough Grading, Improving Drainage, Controlling Erosion.
4. Building Projects: ..., Walkways, Stairs, Fences, Building and Hanging a Gate, Garden Walls, Raised Beds, Edgings.
5. Selecting Plants: ..., Local Conditions, Minimizing Maintenance, Continual Color, Designing for Texture, Choosing a Lawn Grass.
6. Planting Techniques: ..., Buying Plants, Laying Out Planting Areas, Planting Trees and Shrubs, Planting a Lawn.
7. Tools ("Rental Tools" on Contents): Renting Tools, Pole Pruner and Saw, Chipper/Shredder, Stump Grinder, Come-Along, Trencher, Soil Compacting Tools, Post Hole Auger, Rotary Tiller, Lawn Tools, Bolt Cutter, Masonry Tools.
8. How to Buy Materials: Gravel, Concrete, Brick, Mortar, Stone, Concrete Blocks, Drainage Pipe, Mulch, Soil Amendments, Topsoil, Delivery Checklist.
Estimators (opened, nothing typed): Screening for Privacy "Screen Height Calculator" (your distance and the eyesore's height and distance, on a picture); Rough Grading "Cut-Fill Calculator" (Volume to Cut, Volume to Fill, Excess, Cubic ft.); Choosing a Lawn Grass "Lawn Grass Selector" (tick Tolerates heat/cold/drought/shade, Establishes quickly, Needs less mowing, Needs little fertilizer, Resists disease, Resists wear; list "Grass to plant", "About this grass"); Improving the Soil "pH Ammendment Calculator" (current pH 4.0-8.5, Sand/Clay/Loam, area, carbonate equivalence, pounds); Concrete: "Rectangular Hole" and "Circular Hole", "Amount of concrete" in cubic feet and other units.
