# ArchiCAD 6.0 R2 demo: what has been explored

## Round 3 (finish and write; guide.md is written)
- [x] Fresh-start walkthrough as in the guide: units (Standard Plain Meter also sets area), 1:100, Actual Size, rectangle walls with Δ pressed (Δ is OFF at start), window, door, zone with Show Area ticked (box at the right of the row) -> stamp "A: 41.250 m2", PhotoRender (300x200 picture). Roof step not repeated after the fresh start (flyout pick missed); multi-plane roof is from round 2.
- [x] Element, Component, Zone lists (Calculate > Create ... List > Basic) on the house.
- [x] Multiply (3 copies, Drag, Increment), Resize (200%, Define graphically off, then a centre click), Elevate (+1), Find & Select (type Wall, Add to Selection: 5 selected with 1 before).
- [x] GDL: New Library Part > Object, table script, "The GDL script is OK.", 3D View preview. Close > Yes opens "Save Library Part as ArchiCAD Object File" (.GSM); nothing written, so it cannot be placed.
- [x] Camera tool (two cameras), Create Fly-Through, Show played into the 3D window.
- [x] DWG R14 (AC1014) as first Open: "(R-14)", default 1.00 inches, font Skip, entities in QuickViews preview. BMP opens as a picture window.
- [ ] PlotMaker: started, Layout Size OK, File > Add Drawing, DXF dialog, font prompt; the drawing was NOT seen placed on the layout.
- Note: the old testdata "a-dwg14.dwg" in the install folder is really AC1009, not R14.

## For the writer
Two explore rounds are done; no third is planned. Write from this file ("Round 2 findings" at the end) and
`how-to.md`. The 5.0 guide is the map, but **menus, shortcuts and several tools differ**: take them from here.

Tried: install, start, demo limits; walls, window, door, slab, zone, all four roof shapes, section; column, object,
lamp, linear and angle dimension, text, label, fill, line, circle, spline; edit and group commands; stories; layers
dialog; all Preferences pages; units; 3D window, projection, rendering and sun study dialogs, one rendering;
DXF R12 and R14 open; DWG R12 accepted.

**Open** (say "not tried", or take from the help and say so):
- GDL: no library part was opened or typed. Source: `Help/GDL Syntax.htm`, menu File > New Library Part > (Object,
  Window, Door, Lamp, Zone Stamp...), File > Open Library Part (Ctrl+Shift+O). The 5.0 guide's example is for 5.0 only.
- PlotMaker: installed, never started (5.0 guide and `WORK/text/PlotMaker-menus.txt` / `-dialogs.txt`).
- Lists (Element, Component, Zone), Properties/Components; mesh drawing; camera; hotspot; radial/level/elevation
  dimension results; Mirror without copy, Click to Trim, Click Wall to Split, Trim to Roof, Fillet/Chamfer, Explode,
  Lock, Magic Wand, ordering, Paste; Display Options, Grid, Pens, Line/Fill Types, Composites, Materials, Zone
  Categories; Select Image Items, Cutting Planes/Cutaway, Fly-Through with presets, OpenGL rendering, More Sun.
- DWG R13/R14 (our one R14 try was through the wrong importer, so it says nothing), DWG R12 drawing not looked at,
  BMP and other pictures, 2dl, obj, Merge.

The zone-area answer: three separate unit settings. Options > Preferences > **Dimensions** > last icon
"Area Calculations" starts as "decimal feet" (hence sq ft although Drawing Units are meter). Set it to meter
and the zone reads m2.

Traps (besides how-to.md): menus grey out while something is half drawn (Cancel in the Control Box); a linear
dimension needs OK in the Control Box before placing it; after Insert Above you are already on the new story;
after a DXF import a tool may say "The former layer of this tool has been cleared. Please choose another layer.";
in the Open dialog, **changing "Files of type" in a later Open can list one format but read it with the previous
importer** (a DWG then gives "Unexpected group code at line 3.", a BMP opens the DXF/DWG dialog): restart the
program and open that type first.

## Findings (in the order tried; exact wording)
- Welcome box (window "Demo version"), heading "Welcome to ArchiCAD!", buttons **Quit** / **OK** (shot 09): "This ArchiCAD 6.0 Training Software allows you to learn and explore all of ArchiCAD's features without using one of your key-protected sites. Only the Print, Plot, Cut, Copy and Save functions have been disabled." / "This software is intended for use by your company only and should be copied on all computers used for learning ArchiCAD." Splash: "ArchiCAD 6.0 for TeamWork, Copyright 1984-1998 GRAPHISOFT".
- **Choose Action** dialog after it (new in 6): Name (filled with the Windows account name), radios Create a New Project / Open (greyed) / Open an Existing Document, box "Don't display this dialog the next time". Cancel/OK.
- [x] File menu with a drawn project (shot 34): **Save, Save as..., Save Special, Plot..., Print..., Open Recent Documents greyed**; New, Open..., Merge..., Close, Project Info..., New Library Part >, Open Library Part..., Load Libraries..., Digitizer Setup..., Turn Digitizer On, Plot Setup..., Page Setup..., Exit enabled. Ctrl+S does nothing. So no .pln/.pla can be written from the menu (unlike what was hoped for 6.0 demos).
- [x] Start state: imperial units (feet & fractional inches), scale 1:96 (1/8"=1'-0"), grid shown, tool = Wall, status "Enter First Node of Wall.".
- [x] Options > Preferences > (submenu item) opens one **Preferences** dialog with a page popup: Units, Dimensions, Mouse Constraints, Remote Elements, Imaging and Listing, Data Safety, Miscellaneous (shot 23). Length Unit: meter, centimeter, millimeter, feet & fractional inches, feet & decimal inches, decimal feet, fractional inches, decimal inches. Decimal **point**.
- [x] Options > Floor Plan Scale... opens "Drawing Scale": popup + "1:" field.
- [x] Options menu (shot 20): Floor Plan Scale..., Display Options..., Home View & Grids... (Shift+F8), Grid Snap, Grid Display (F8), Clean Wall Intersections (F7), Stories >, Layers >, Pens & Colors..., Line Types..., Fill Types..., Composites..., Materials..., Zone Categories..., Preferences >.
- [x] Edit menu with nothing selected (shot 15): Paste enabled, Cut/Copy/Undo greyed; Select All Walls, Find & Select... (Ctrl+Shift+A), Click Wall to Split..., Click to Trim..., Wall Settings... (Ctrl+T).
- [x] Display menu (shot 26): Redraw (Ctrl+R), Rebuild (Ctrl+Shift+R), Unlink Section/Elevation, Rebuild & Renew All S/E (Ctrl+Alt+R), Zoom In (Ctrl+/), Zoom Out, Pan (Ctrl+,), Zoom to Selection, Fit in Window (Ctrl+'), Actual Size, Full Screen (Ctrl+\), Home View, Set Home View, Previous View (Ctrl+[), Next View.
- [x] Window menu (shot 16): Floating Palettes > (Palette Shapes..., Hide All Palettes, Hide Toolbox, Hide Coordinates, Hide Control Box, Hide Info Box, Hide QuickViews, Hide 3D Navigation Palette), Floor Plan (Ctrl+2), 3D Window (Ctrl+3), Element List, Component List, Zone List, Project Notes, Project Preview, Report.
- [x] Screen (shot 28): toolbar row (new in 6); separate floating palettes Toolbox, **Info Box** (tool name/"Default Settings", tool icon, reference-line flyout, geometry flyout, fill, t/b heights, layer), **Coordinates**, **Control Box**, **QuickViews** (new; tabs Stories, Sections/Elevations, QuickViews; "Current View", "Home"; Go). Status bar: prompt left, free disk and memory right.
- [x] Wall Settings (Ctrl+T, shot 27): three icon pages (plan/section, 3D model, listing), "Default" top right; height 2.438, "to Element Beneath", "to Story 1", "to Project Zero", Gravity, reference line side, offset 0.000, thickness 0.203; line type Solid Line pen 1, fill Common Brick pens 2/91, "Use Line & Fill Colors of Composite", "Use Background Colors of Composite"; layer popup at the bottom (Exterior walls).
- [x] Geometry flyout of the wall tool (Info Box, shot 30): straight, chained, rectangle, rotated rectangle / centre arc, 3-point arc, tangent arc, spline curve / trapezoid, polygon.
- [x] House step 1: height 3, thickness 0.25, rectangle method. Status "Enter First Corner of Rectangle Wall." then "Complete Rectangle Wall.". Press the **Δ** button left of the x/y fields (relative), click the first corner, type x 8 y 6 Enter -> 8 x 6 m outside (reference line = outer face). Without Δ, typed x/y are absolute. Ctrl+Z undoes the whole rectangle.
- [x] Window tool (toolbox 3rd row left; hold it for the flyout window/door). Status "Click on a Wall to Place Window Centerpoint.". Window Settings: 4 pages; library part popup (default "W Awning"), width 0.914, height 1.219, head 1.981, sill 0.762, parameter list (Frame width .. Opening line), Anchor Point, Dimensions Setup, Default. Set 1.5 / 1.2 / sill 0.9 (head becomes 2.100); clicked upper wall on outer face, then one side -> placed.
- [x] Door: flyout of the same button. "Click on a Wall to Place Door Centerpoint." then "Click at one of two Door Reveal Orientations.". Default "D1 Metal" 0.914 x 2.134; set 0.9 x 2.
- [x] Slab (4th row left), Slab Settings: thickness 0.305 (set 0.2), "to Story 1", "Show on: All Stories / One Story Up / One Story Down", layer Floors, fill Structural Concrete. Geometry flyout: polygon, rectangle, rotated rectangle. "Enter First Corner of Rectangle Slab.".
- [x] Zone (7th row left, sheet-with-label icon). **Automatic in 6**: "Click into an Area enclosed by Walls to designate a Zone." then "Enter Zone Text Position.". Zone Settings (shot 08): category "1 Residential and Recreation", name "Living Room", number 001, three geometry buttons (manual / inner edge / reference line), Zone Height 0.203 (set 3), Zone Level, Subfloor Thickness; list has **Show Area: Off by default** (tick it). Result: room tinted, stamp "Living Room / 001 / A: 444.01 sq ft / 1 A 2 / H: 9'-10 1/8"" (= 41.25 m2 = 7.5 x 5.5, correct; the stamp stays in feet although Length Unit is meter).
- [x] Mesh tool (5th row left, stacked-blocks icon): Mesh Settings opened only (thickness 0.914, layer Special constructions, three solid types). Prompt "Enter First Node of Mesh.".
- [x] Roof (4th row right, the hip-roof icon). Roof Settings: to Story 1 (2.438, set 3), pitch "in 12'" (units popup), thickness, layer Roofs, fill Batt Insulation. Geometry flyout (new in 6): single plane polygon / rectangle / rotated; **multi-plane roof, dome, barrel vault**. Multi-plane: "Enter First Node of PolyRoof Polygon." / "Enter Next Node..."; click the 4 outer corners and the first again -> **PolyRoof Settings** (Levels 1, level heights, pitches "in 12'", to Story 1 3.000, three eave-edge radios, Roof Thickness 0.102, Eave Overhang 0.305) -> OK -> hip roof.
- [x] Section (toolbox bottom row left; **icon is blank until hovered**, tooltip "Section/Elevation Tool"; the right one is "Camera Tool"; the two top buttons are blank too: arrow and marquee by position, not hovered). "Enter First Node of Section Line.", click, click, click again on the end, then "Enter Elevation Orientation and Optional Depth Limit.": click above -> markers A/1 with dashed depth box. No hidden-layer message. Window > Sections/Elevations > "A/1 / Model" opens it.
- [x] 3D window Ctrl+3 ("Untitled 3D / All", opens small; maximise, Ctrl+' fits). 3D Navigation palette (new): Editing-Motion, Motion, Look to, Reset. Image menu: 3D Projection Settings (Ctrl+Shift+3), Select Image Items (Ctrl+Alt+A), 3D Window Settings, 3D Cutting Planes (Ctrl+Shift+Y), 3D Cutaway (Ctrl+Y), Block, Wireframe (Ctrl+Shift+F9), Hidden Line (Ctrl+F9), Shading (F9), PhotoRendering Settings >, PhotoRender Projection (F10), Create Fly-Through (F11), Create Sun Study (F12).
- [x] 3D Window Settings (shot 15): Hidden Line Mode Analytic; Shaded Mode Analytic/Raster; Contours Draft; Vectorial 3D Hatching, Transparency in Shading, Vectorial Sun Shadows (all Off); window size in pixels, line weight, background. **No OpenGL choice here**; "OpenGL Rendering Engine.rex", "Z-Buffer", "QuickTime VR 1.0/2.0", "RealSpace VRML" are in Add-Ons/Visualization (look in PhotoRendering Settings; not tried).
- [x] Image > PhotoRender Projection: new window "Untitled / Picture # 1", 228x169, textured roof tiles (shot 16). With the picture window active, File: Save, Save as, Save Special, Print all greyed.

### Saving (most important)
- Menu Save/Save as greyed; but **closing a changed project (Ctrl+N) asks** 'Save changes to the Project "Untitled" before closing ?' Yes / No / Cancel (shot 17). **Yes opens a real Save dialog "Save Plan as ArchiCAD Solo Project File"**, name "Untitled", extension .PLN (shot 18). Pressing **Save** showed no message, a new empty project appeared, and **no file was written** (no *.pln anywhere on drive C; the unsaved house is gone). Tried once.
- [x] Open (Ctrl+O), "Open ArchiCAD Solo Project File" with "Info & Preview / Version" pane. Files of type (shot 19): ArchiCAD Solo Project File (*.pln;*.pla;*.bpn), ArchiCAD 2D Lines File (*.2dl), Bitmap (*.bmp), GIF, TIFF (*.tif), JPEG (*.jpg), Windows Enhanced Metafile (*.emf), Windows Metafile (*.wmf), DXF, DWG, Wavefront (*.obj), All image files, All files. **Which DXF/DWG versions: not tested** beyond our small R12-style DXF.
- [x] DXF open: "Open DXF/DWG Document: test.dxf (R-0)" (shot 20): Open as ...ArchiCAD Project (DXF/DWG symbols: Explode / Explode but keep grouped / Create library parts) or ...ArchiCAD Library; "Translate one DXF/DWG Drawing Unit into: 1000.00 mm / inches"; Use defaults, Expert..., Cancel, OK. Then "Select font file: TXT.shx" (Open / **Skip**). Project is named after the file ("test / 1. Story"); circle, arc, text appear.

## Round 2 findings (sheets in shots/22-37; each sheet is labelled)

### Units (shots 22, 37)
- Options > Preferences submenu opens one dialog; page popup: Units, Dimensions, Mouse Constraints, Remote Elements, Imaging and Listing, Data Safety, Miscellaneous.
- [x] Units page: Length Unit, Length Decimals 3 (or Fractions 1/32), Angle Unit "decimal degrees", Angle Decimals 2, "Angle & Text Size Decimals in Dialog Boxes" 2. Changing it does not change dimensions or areas.
- [x] Dimensions page: Standard popup (Custom, DIN, Plain Meter, Plain Millimeter, US Architect, US Builder, US Detailing), Add..., Clear; 8 icons, each with its own Unit: Linear, Angular, Radial, Level, Elevation, Window/Door, Sill Height, Area Calculations. Start: linear etc. feet & fractional inches 1/16; angle decimal degrees 0; area "decimal feet", 2 decimals, sample "1.33 sq ft". Area unit "meter" gives sample "0.12 m2". After setting area to meter and Standard "Plain Meter", Zone Settings showed "Measured Area: 446.895 m2".
- [x] Calculate > Units... is something else: units for listed components (1 pieces, 2 cu ft, 3 ft, 4 sq ft; format 11.3; New, Delete).

### Other Preferences pages (shot 22; values as installed)
- Mouse Constraints: Horizontal-vertical, Horizontal-vertical to Skewed Grid, Fixed Angle 45.00 ("Relative to Skewed Grid" off), Custom 30.00 "Always Relative to Horizontal"; all ticked. "Use the Parallel or Perpendicular Modifier Icons to enter a new Custom Angle on the fly."
- Remote Elements: line type above and below home story: Dashed.
- Imaging and Listing: Auto-rebuild 3D Window when activated; 3D Settings changes bring 3D Window to front; Keep zoomed detail on Rebuild; Show Progress Window; Interrupt with error messages; 3D progress sounds; Write Report; slider Brief/Full Report.
- Data Safety: Autosave On/Off greyed; Save every 60 seconds / 10 steps; Undo Limit 20 steps; Make Backup Copy; Permanent Integrity Checking.
- Miscellaneous: Cursor Snap Range 3 pixels; Line Drawing Standard / CAD-like (CAD-like); Use Drawing Background Color / All Fills Transparent / Use Fills' Background Color (last); Display Startup Dialog; Auto Plan Redraw (off); Enable Drag-and-Drop; Auto ID Increase; Hide Locked Layers in Pop-Up Palettes (off); Temporary Folder Location: Volume...

### Menus as seen, with shortcut keys
- Edit (shot 28): Undo Ctrl+Z, Redo Ctrl+Shift+Z, Repeat <...> Settings Ctrl+B, Cut Ctrl+X and Copy Ctrl+C (greyed), Paste Ctrl+V, Clear, Select All Ctrl+A, Find & Select Ctrl+Shift+A, Stretch Ctrl+H, Resize Ctrl+K, Split Ctrl+F, Adjust Ctrl+-, Click Wall to Split Ctrl+Shift+F, Click to Trim Ctrl+Shift+0, Trim to Roof Ctrl+0, Drag Ctrl+D, Rotate Ctrl+E, Mirror Ctrl+M, Drag a Copy Ctrl+Shift+D, Rotate a Copy Ctrl+Shift+E, Mirror a Copy Ctrl+Shift+M, Elevate Ctrl+9, Multiply Ctrl+U, Edit Selection Set Ctrl+Shift+T, <Tool> Settings Ctrl+T. There is no Offset command.
- Tools (shot 29): Group Ctrl+G, Ungroup Ctrl+Shift+G, Suspend Groups Alt+G, Autogroup Alt+Shift+G, Bring to Front Shift+F6, Bring Forward F6, Send Backward F5, Send to Back Shift+F5, Reset Default Order, Create Patch Ctrl+; (greyed), Lock, Unlock, Unlock All Elements >, Magic Wand Settings..., Explode Ctrl+=, Line Extras > (Fillet, Chamfer, Intersect, Create Roof Level Lines), Labels >, Update Zones..., Load Add-On..., Triangulate Selected Polygons.
- Image: 3D Projection Settings Ctrl+Shift+3, Select Image Items Ctrl+Alt+A, 3D Window Settings, 3D Cutting Planes Ctrl+Shift+Y (greyed), 3D Cutaway Ctrl+Y, Block, Wireframe Ctrl+Shift+F9, Hidden Line Ctrl+F9, Shading F9, PhotoRendering Settings >, PhotoRender Projection F10, Create Fly-Through F11, Create Sun Study F12.
- Calculate: New Properties, Edit Properties, Criteria, Components, Descriptors, Keys, Units, List Setup, Create Element List >, Create Component List >, Create Zone List >. No Area List item was there.
- Menus File, Edit, Image, Calculate grey out while something is half drawn. Cancel with the Control Box "Cancel" button.

### Toolbox (no beam, stair, detail or figure button)
Rows: arrow | marquee (blank icons); wall | column; window+door flyout | object+lamp flyout; slab | roof; mesh; dimension flyout (linear, radial, level, elevation, angle) | text flyout (text, label); zone | fill; line flyout (line, arc/circle, spline) | blank cell (hotspot? not checked); section | camera (blank icons).
- [x] Column: "Enter Anchor Point of Column." one click. Column Settings: height 2.438, to Story 1 / Project Zero, Gravity, core 0.305 x 0.305, veneer 0.051, Core "Structural Concrete", Veneer "Gypsum Firecode", Wrapping, "Anchor Point of Core" (3x3), layer Columns.
- [x] Object: "Enter Anchor Point of Object." Object Settings (4 pages): part popup, default "Detail-Marker" 1.219 x 1.219; popup: "Choose Other Object...", "Detail-Marker", "Select Library Browser..." (greyed); angle, mirror, to Story 1, to Project Zero, Gravity, Show on: All Stories / One Story Up / One Story Down; layer Furniture & Equipment. Library folder contents not listed: open.
- [x] Lamp: "Enter Anchor Point of Lamp." placed. Lamp Settings: "DeskLamp1" 0.300 x 0.525 x 0.648, Light Color, Light Intensity 100, layer Lamps. (The 5.0 demo had no lamp part; this one has.)
- Stairs: no tool, and no StairMaker among the Add-Ons (GDL: Data, DateTime, Text GDL IO; Import-Export: 3DStudio, Artlantis 2.1/3.0, Camera, DWG-DXF IO, Lightscape, QuickDraw 3D, RenderMan, VRML, WaveFront 2D In and 3D IO; Tools: Triangulate Polygons; Visualization: OpenGL, QuickTime VR 1.0/2.0, RealSpace VRML, Z-Buffer).
- [x] Dimension Settings (shot 23): font, size 3.17 mm, italic, text above/inside/below, 3 pens, Dimension Type (3), Witness Line & Text (4), Options..., Static Dimension, layer Dimensioning.
  - Linear: "Enter First Dimension Node Point." / "Enter Next Dimension Node Point." then **OK in the Control Box** (a double-click did not end it) / "Enter Dimension Line Position." (shot 25).
  - Radial: "Click an Arced Element to Place Radial Dimension." Level: one click. Elevation: one click, nothing seen on the plan. Angle: "Click First Edge or Draw First Vector of Angle Dimension." / "Complete First Vector." / "Complete Second Vector." / "Enter Angle Dimension Position." The values were too small to read at fit zoom.
- [x] Text Settings: font, Plain/Bold/Italic/Underline, alignment, Leading Single/1 1/2/Double/Custom, size 4.23 mm, block angle, 9 anchor points, pen, layer Text blocks. "Draw a Fixed Width Text Block or Double-Click for a Flexible Width Text Block." / "Type Text." / click outside (shot 26).
- [x] Label: arrow point, two more clicks, dialog "Type Label text", OK. Layer Labels.
- [x] Fill: outline line type and pens, pattern (default "Glazed Tile"), "Show Area Text", "Link to Project Origin" / "Link To Fill Origin", layer Fills. "Enter First Node of Fill Polygon.", end on the first node (shot 27).
- [x] Line "Enter First Node of Line."; circle: "Enter Arc Centerpoint.", centre, start, the start again = full circle; other end point = arc. Spline: clicks, double-click ends (shot 24).
- [x] Zone Settings (shot 27): Zone Category, Name, No., Measured Area, list (Show Zone Name On, Show Room No. On, Show Area Off, Show Room Material Codes On, ...), 3 geometry buttons, Zone Height 0.203, Zone Level, Subfloor Thickness, text 3.00 mm, Use Zone Stamp Colors, layer Zones. (Switching Show Area by clicking its box failed this round; round 1 had it on.)

### Roofs (shots 33, 34)
Geometry flyout: single-plane polygon, rectangle, rotated rectangle; multi-plane, dome, barrel vault. All drawn (multi-plane, dome, vault, single-plane polygon).
- Roof Settings (single plane): to Story 1 2.438, pitch 1.219 "in 12'" (Info Box shows 18.43 deg), thickness fields 0.107 / 0.102, fill Batt Insulation, Show on (3 boxes), layer Roofs. Single plane: two clicks for the pivot line, a click on the side, then the outline ending on its first node.
- Multi-plane: "Enter First Node of PolyRoof Polygon.", close the polygon, "PolyRoof Settings": Levels 1, level heights, pitches "in 12'", 3 eave-edge radios, Roof Thickness, Eave Overhang.
- Dome: centre, "Enter Startpoint of Dome Perimeter.", "Complete Dome Perimeter.", "Dome Settings": Height, to Story 1, Horizontal Segments 7, Vertical Segments 15, Roof Thickness 0.102, 3 edge radios.
- Vault: "Enter First Point of Vaulted Roof PolyArc Profile." / "Enter Next Point of Vaulted Roof Profile." (OK) / "Enter Extrusion Vector and define Bottom Surface of Vaulted Roof Profile." (2 clicks) / "Vaulted Roof Settings": to Story 1, Roof Thickness, 3 edge radios.

### Edit commands tried (shots 30, 32); select first, then the key
- [x] Drag "Enter Drag Reference Point.", end point. [x] Drag a Copy. [x] Rotate "Enter Rotation Centerpoint.", arc start, "Complete Rotation Arc." [x] Mirror a Copy: two axis points. Mirror without copy: not run.
- [x] Adjust: "Click an arc/edge or draw a line to adjust the selected elements to it." (a short line was extended to the drawn line).
- [x] Split: draw the split line, "Click on either side of the split line to keep elements selected there."
- [x] Stretch: click an end point, click its new place.
- [x] Group: Ctrl+G; one click then selects the whole group (nodes in another colour).
- Dialogs only (not applied): Multiply (Drag / Rotate / Elevate / Matrix; Number of copies; Vertical displacement; Increment, Distribute, Spread..., Distribute -1), Resize (ratio or %, Define graphically; resize wall and column thickness, library parts, text, arrows and markers), Elevate ("Elevate selection by:").
- Find & Select palette: "Selected: N Editable: N"; type, fill, pen, line type, material, layer, Elevation, Name, ID, Font; Deselect / Add to Selection. It stays open until its X.
- Not run: Cut/Copy (disabled), Paste, Clear, Click Wall to Split, Click to Trim, Trim to Roof, Fillet/Chamfer/Intersect, Explode, Lock, ordering, Magic Wand.

### Stories and layers (shot 31)
- Stories submenu: Story Settings Ctrl+7, Go Up Ctrl+6, Go Down Ctrl+5, Go to Story Ctrl+4, then the stories.
- "Stories" dialog: No., Label, Elevation, Height to Next (2.743); Insert Above, Insert Below, Delete Story; Copy from / Clear from / Paste to / Cut from Story with "Paste Controls" per element kind; "Event List" ("Insert above 1"). After Insert Above + OK you are **on the new story 2**. Go Up from the top story: "Attention! This Story does not exist yet." Cancel / Create Story.
- Layers submenu: Layer Settings Ctrl+L, Show All Layers, Show 2D Elements Only, Show 3D Elements Only, Show All, Lock 3D Elements, Show and Lock All, Show and Unlock All, Show Walls Only.
- "Layers..." dialog: New, Rename, Clear; lock and eye per layer; Lock, Unlock, Select All, Show, Hide; List by Name / Extension / This Extension; combinations Add, Modify, Clear; Print...

### 3D, rendering, sun (shots 35-37)
- Ctrl+3 opens a small 3D window with the "3D Navigation" palette (nothing happens while a selection rectangle is half drawn).
- Parallel Projection Settings: axes X -7.13, Y 41.19, Z 90 (lengths 1.00, 0.50, 1.00), "Dimetric axonometry", Azimuth 270, Sun Azimuth 240, Sun Altitude 35; buttons Perspective Settings..., Pre-Sets..., More Sun...
- Perspective Settings: Camera Z 1.524, Target Z 1.524, Distance 16.790, Azimuth 225, View Cone 60, Roll Angle 0, sun; a little plan with camera and target.
- Pre-set Projections: Add Current Projection..., Set to Current Projection, Clear; for Fly-Through: Inbetween frames, Open/Closed, Wait frames.
- "More Sun" was not opened.
- 3D Window Settings: Hidden Line Mode Analytic, Shaded Mode Analytic, Contours Draft, Vectorial 3D Hatching Off, Transparency Off, Vectorial Sun Shadows Off; window size in pixels, Keep Proportions, line weight, background Single Color / As in PhotoRendering.
- PhotoRendering Settings > Effects, Image Size & Background, Brightness & Partial Imaging, Memory (one dialog, 4 tabs). Effects: Rendering Engine **ArchiCAD / OpenGL / Z-buffer**; Method Flat Shading, Better, Final, Best; Antialiasing Off, Good, Better, Best; Highlights, Fog, Emission, Transparency, Smooth Surfaces, Textures; light from Sun, Lamps; shadows Sun, Lamps, High Accuracy. OpenGL was not rendered.
- Fly-Through with no presets: "To create a Fly-through of Parallel Projections, store at least two pre-set projections in the 3D Projection Settings dialog box."
- "Create Sun Study": source 3D Window / PhotoRendering Window; date; sunrise to sunset or From/To; interval 30 min; frames; Result "PlayBack's BMS File", 64K Colors, frame rate 10; Show, Cancel, Save... (greyed).

### Saving
Ctrl+N on a changed project: "Save changes to the Project "Untitled" before closing ?" Enter = Yes, which opens the save dialog; **Cancel there keeps the project**. Save itself writes nothing (round 1).

### Open: DXF, DWG, BMP (shots 39-42)
- Types in the Open list: Solo Project (*.pln;*.pla;*.bpn), 2D Lines (*.2dl), BMP, GIF, TIFF, JPEG, EMF, WMF, DXF, DWG, Wavefront OBJ, All image files, All files.
- [x] DXF: dialog "Open DXF/DWG Document: <name> (R-0 | R-14)" (R-0 = our DXF without a header version): open as ArchiCAD Project (symbols Explode / Explode but keep grouped / Create library parts) or ArchiCAD Library; "Translate one DXF/DWG Drawing Unit into: 1000.00" mm / inches; Use defaults, Expert..., Cancel, OK. Then "Select font file: txt.shx" (Open / Skip). The project takes the file's name.
- [x] R12-style DXF: line, circle, arc, text all arrive. R14 DXF: MTEXT arrives with braces shown.
- [x] DWG AC1009: after a restart, DWG chosen in the first Open of the session: "(R-12)" dialog, then the font prompt. Drawing not looked at.
- The same DWG, and an AC1014 DWG, chosen in a later Open after DXF: "Error! Unexpected group code at line 3." A BMP chosen that way: "Open DXF/DWG Document: a-pic.bmp". Artifact of the Open dialog as above (cause inferred, seen under Wine).

### Not reached
GDL, PlotMaker, lists and the other items listed under "Open" at the top.
