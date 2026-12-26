# Generic CADD 6.0 command reference

Type command codes at the editor prompt or during an appropriate nested prompt. Spaces below mark the separate stages of a command or menu sequence. This reference follows the retail `CADD6.MNU`, the annotated `HELP6.MNU` also used by the demo, and Autodesk's 6.0 online manual. Menu wording differs a little between the two files. The [guide](guide.md) explains the main workflows and identifies the work exercised in the editor. Where a device or utility is required, the entries describe the supplied Help or menu behavior.

## Draw

| Key | Action |
| --- | --- |
| `PO` | Place standard drawing points. Use `PS` to show them for inspection or output. |
| `LI`, `L1` | Draw a chain of straight segments, or one independent line. |
| `RE`, `RP` | Give opposite corners for a rectangle. For a regular polygon, choose the number of sides and choose to construct from the center or a side. The resulting edges are separate lines. |
| `C2`, `C3` | Circle from center and rim, or from three points on its circumference. |
| `A2`, `A3` | Arc using a center and starting radius followed by the end direction, or an arc through three points. |
| `EP` | Ellipse from the major-axis endpoints and minor-axis location. Follow the construction mode and axis prompts. |
| `BV`, `BW`, `CV` | Chained Béziers with generated controls, one Bézier with explicit controls, and a cubic spline through input points. `PU` finishes a point chain. |
| `L2`, `DB`, `TH` | Draw a pair of parallel lines, set double-line spacing/placement, or enter its offset directly. |
| `MU`, `MS` | Multidraw and its settings. Use these for up to sixteen parallel lines or offset curves, with independent offsets, layers and styles. |

## Snaps

Use at prompts for a point. The lateral pick tolerance and which layers are visible/editable matter.

| Key | Action |
| --- | --- |
| `SC`, `NP` | Snap to the closest eligible point. Help describes `SC` as the menu-accessible equivalent of `NP`. |
| `SO` | Project the cursor onto the geometry of the closest line, arc or circle. |
| `SM`, `SR` | Snap to the midpoint or a specified percentage along an object. Arc percentages are measured counterclockwise from the first point. |
| `SI` | Provide the intersection of two selected objects. |
| `SL` | Construct geometry parallel to a picked line, arc or circle at a supplied offset. |
| `SP`, `ST` | Obtain a perpendicular or tangent point. The prompts depend on which ends and shapes are already supplied. |
| `SN` | Snap to the center of the picked arc or circle. |
| `SG` | Snap to the grid. |
| `GC` | Control snapping to points within components. |
| `SY` | Allow snaps to visible, noneditable layers. |
| `TO`, `QP` | Set the search tolerance and control quick picking when several nearby points qualify. |

## Trims

| Key | Action |
| --- | --- |
| `RM`, `XT` | Trim to a boundary or extend to a target. Pick the affected segment with attention to the retained side or end. |
| `FI`, `FR`, `AF` | Fillet two objects, set the radius, and switch automatic filleting using the current radius. |
| `CH`, `CA` | Chamfer a corner and set its distances. |
| `IT` | Trim an intersection of two sets of nearly parallel lines, such as X, T and L corners. Follow the choice of intersection cut. |
| `MT`, `MX` | Apply trim or extend to multiple objects. |
| `QP` | Change quick picking before choosing trim targets. |

## Constraints

| Key | Action |
| --- | --- |
| `OR`, `OA` | Control orthogonal input and the angle of the orthogonal axes. |
| `TK`, `SD` | Tracking aids point input. Show Distance measures a pair of points and can pass the result to a waiting numeric prompt. |
| `CF`, `CM` | Free the constrained cursor or set cursor movement for constrained positioning. |
| `GR`, `SG`, `GS`, `GO` | Show the grid, snap to it, set spacing and shift the grid origin. The 1.0 Grid and .5 Grid entries feed preset spacing values to `GS`. |
| `MO`, `MR`, `MB`, `BP` | Use the drawing origin, the last point or a temporary base point for manual offsets. `BP` sets the temporary base point. |

## Edits and Shortcuts

| Key | Action |
| --- | --- |
| `MP`, `BE` | Move a defining point. Bézier Edit moves paired controls to shape joined curves. |
| `MV`, `CO` | Move or duplicate a selection by a reference point and destination. |
| `MI`, `RC`, `RO`, `SZ` | Mirror-copy about a line, copy around an axis, rotate through an angle, or scale about a point. |
| `CG` | Change selected geometry's layer, line type, width and color. |
| `OB`, `SS` | Break an object or move all its construction points within a stretch window. |
| `ER`, `EL`, `UE` | Erase selected objects, erase the last object created, or recover the last erase operation. |
| `OO`, `UU` | Undo and redo supported actions. |
| `OC`, `WC` | Copy a picked object or the contents of a window. |
| `OE`, `WE` | Erase a picked object or the contents of a window. |
| `OM`, `WM`, `WS` | Move an object, move a window selection, or stretch the points inside a window. |
| `WR`, `DR` | Rotate a window selection or the entire drawing. |
| `WZ`, `DZ` | Scale a window selection or the entire drawing. |
| `OG`, `WG`, `DG` | Apply Change to an object, a window selection or the entire drawing. |
| `WI` | Mirror the objects in a window. This shortcut is documented in Help. |

## Text

| Key | Action |
| --- | --- |
| `TL`, `TA`, `TG`, `TE` | Place a line, append text, change text parameters, or edit a line's content. |
| `TP`, `TI`, `TD`, `TX` | Place, insert, delete or replace individual characters. |
| `WT`, `LA` | Draw a new character for a font using window selection, or import ASCII file contents as text lines. |
| `TS`, `MH` | Show text settings, or match parameters by picking an existing object. |
| `FS`, `TZ`, `TR`, `TC` | Direct access to font selection, text size, rotation and color. |

For a custom glyph, use a small drawing in the same scale as its neighbors. `WT` starts from the character code, a new or existing font name, the glyph's reference and font spacing points, and the window containing its geometry. Select the resulting font with `FS` and type a proof. Select a new font in `FS` or `TS` before drawing its first glyph. The supplied standalone `FILLFONT` turns suitable outline fonts into fillable fonts. Its own Help topic covers file selection and operation.

## Components and Attributes

| Key | Action |
| --- | --- |
| `CP`, `CC`, `CW` | Place a definition by name, define one from a selection, or define one using a window. |
| `CZ`, `CR`, `IP` | Set future component scale and rotation, or temporarily shift the insertion point during `CP`. |
| `CE`, `CN`, `CX` | Explode a placement, substitute a different definition at some or all placements, or remove a definition and all its placements. |
| `CI`, `GC`, `XY` | Place component geometry as individual objects, allow internal snaps, or choose the destination layer rule for exploding. |
| `SA C`, `LO C`, `CL`, `CD` | Save or load a component file, use the keyboard loading shortcut, or dump all component definitions to separate disk files. |
| `AC`, `AT`, `DE` | Define an attribute schema and defaults, attach it to a component, or detach a placed attribute. |
| `AE`, `AD`, `AS` | Edit a definition or a particular placement, choose display on/off/per placement, or configure placement prompts and appearance. |
| `LO T`, `SA T`, `XA` | Load or save an attribute definition, or export attached data. |

## Zooms

| Key | Action |
| --- | --- |
| `ZA`, `ZW`, `ZI`, `ZO`, `PA`, `ZP` | Fit the drawing, frame a window, zoom in, zoom out, pan, or return to the preceding magnification and position. |
| `VP`, `VS`, `AV` | Pick a multi-viewport layout, set viewport activation and layer scope, or select which view responds to commands. |
| `RD`, `BR`, `WD` | Redraw, redraw in reverse order, or refresh a selected window. |
| `ZL`, `ZM` | Fit the drawing limits or enter a zoom ratio. |
| `ZV`, `NV`, `NX` | Apply, define or delete a named view. |

## Dimensions

| Key | Action |
| --- | --- |
| `UD H LX`, `UD V LX`, `UD A LX`, `UD E` then angle and `LX` | Horizontal, vertical, aligned or specified-angle linear dimensions. `LX` uses the active direction until changed. |
| `UM`, `PF` | Choose single/partitioned/cumulative placement, and fixed or freely positioned offset. |
| `AX`, `RX`, `IX` | Angular, radial and diameter dimensions. |
| `LE`, `LL` | Place a leader and set its horizontal shoulder length. |
| `UV`, `UG` | Relocate dimension graphics or change dimension properties. `UG` can use one dimension as a template for a selection. |
| `US` | Dimension settings menu covering text, extensions, arrows, dimension line, modes, visibility, numeric display, layer and color. |
| `DT`, `XS`, `AR`, `AW` | Settings for dimension text, extensions and arrows. Arrow Switch changes whether the arrows sit inside or outside the extensions. |
| `DD`, `UL`, `UY` | Display controls for dimension parts, and the dimension layer command/menu setting. |

## Layers

| Key | Action |
| --- | --- |
| `AL`, `YC`, `YD`, `YN`, `YH` | Allow edits on all visible layers, select the current layer, show a layer, name a layer or hide a layer. |
| `YE`, `YR`, `YZ` | Erase, rotate or scale by layer. |
| `YG` | Use Change on a layer. Its objects can take a new layer, line type, width or color. |
| `UL` | Select the layer for new dimensions. |
| `YL`, `YS` | Load an existing drawing onto a single layer, or save objects by layer. |

## Hatch/Fill

| Key | Action |
| --- | --- |
| `WH`, `OH`, `FH`, `BH` | Hatch closed boundaries in a window, hatch selected boundary objects, find a boundary using fitted hatch, or give the boundary points yourself. |
| `HS`, `HN`, `HZ`, `HR`, `HC`, `DH` | Hatch Settings, and direct access to pattern name, scale, rotation, color and visibility. |
| `WF`, `OF`, `FF`, `BF` | The corresponding four ways to place a solid fill. |
| `FC`, `DF` | Set fill color or toggle fill display and plotting. |
| `PU` | Finish a free hatch or fill boundary. The dashed divider in the supplied menu binds this command. |

## Display

| Key | Action |
| --- | --- |
| `LC`, `LT`, `LW`, `LZ` | Current line color, type, width and type scale. |
| `CS`, `DK`, `CK`, `CU` | Color settings, display and cursor color, and cursor size. |
| `UN`, `DC`, `NF`, `DV` | Display units, coordinate readout, numeric formatting and decimal places. |
| `DI`, `RA` | Screen Display options and screen proportions for accurate view scaling. |
| `PR`, `PC`, `PS` | Show reference, construction and standard points. |
| `OD`, `RB`, `FA`, `HI` | Object outlines while dragging, live previews during point input, fast redraw, and selection highlighting. |

## Utilities

| Key | Action |
| --- | --- |
| `EX` | Break a compound object into its available constituent objects. |
| `ME`, `MD` | Measure distance, area or an angle. The shortcut measures distance. |
| `SF`, `OI` | Flip to the text screen, or view information about objects. The Utilities menu supplies the pick-and-finish sequence for an object. |
| `EF`, `SE`, `=` | Set the entity filter, work with a selection, or obtain a prompt value from an object using Like. |
| `LS`, `MH` | Set view limits, or match drawing parameters. |
| `SH`, `TV` | Run a DOS executable, or control fast display of text. |
| `DO` | Relocate the drawing origin, changing coordinates throughout the drawing. |
| `SB`, `BS`, `LB`, `MA`, `WB` | Save a whole drawing or selection as batch commands, execute a batch, assign a macro, or pause a batch. |
| `BI`, `SH BOM` | Create a bill of material from the drawing and start the separate report application. |
| `A`, `D`, `V` | At compatible prompts derive a two-point angle, distance or three-point angle for the waiting command. |
| `G1` | Show information about Generic CADD. |

The retail BOM utility uses its own text interface. Its File menu has Open, New, Close, Close All, Regenerate, Save, Save As, Import, Export, Print and Quit. Its row and column editing menus work on a tabular report, with layout files controlling its presentation. The shipped BOM and AutoConvert `.MSG` and menu files document their prompts. The shortcut inside CADD assumes the shell path leads to the utility.

## File, Menus and Convert

| Key | Action |
| --- | --- |
| `DP`, `DP 1 1`, `DP 1 2`, `DP 1 3`, `PL` | Open Output, preselect plotter/printer/PostScript from the menu, or select the items to plot. Configure device, port, page, view and pens in Output. |
| `EN`, `PD`, `DU` | Save the environment template, compact erased data, or unload unused definitions. |
| `SV`, `DN`, `DX` | Save a selection as a drawing, change the in-memory name or remove the current drawing from memory. |
| `LO`, `DL`, `SA`, `DS` | Open the load menu, load a drawing, open the save menu, or save a drawing. |
| `FP`, `P1`, `P2`, `P3` | File Paths or the individual drawing, component and font paths. |
| `QU`, `HE` | Quit and write environment settings, or open Help. Help is on the root menu. |
| `LV`, `VX LV`, `VX`, `VM`, `PG` | Load a video menu, remove the current menu and load a new one, remove the menu, show/hide it, or jump directly to a menu page. |
| `LD`, `DM`, `DA`, `AA`, `TM`, `RZ` | Load a digitizer menu, set its active areas, align a drawing, set the digitizer active area, and choose tracing mode and scale. |
| `LO A`, `LO X`, `SA X`, `XG` | AutoCAD DWG import, DXF import/export, and AutoConvert configuration. |
| `SH HP`, `LA` | Start the HP-GL-to-GCD converter or load an ASCII text file. |

The Help index also has a short list of historical two-character aliases. For commands that open a longer prompt, the active menu is the best source of available sub-options. A menu key described by Help may require a driver, optional utility or full edition.
