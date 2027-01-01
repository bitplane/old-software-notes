# Drawing Board 6.01.195: what was tried

## Catalog and menu session (2026-12-29, latest; overrides what follows)
Wine 11, `GrabPointer`=`N` in the prefix (checked in `user.reg`), program restarted:
- [x] Drag Room/Walls in 100 small steps of 0.12 s onto the page: icon highlights, page unchanged.
- [x] Right-click icon (Rhvac catalog): Change Object Icon, Use Default Object Icon, Change Object Name, Cut, Copy, Delete all greyed; only Help on this Figure. Icon selected + toolbar Copy, then Edit > Paste (enabled): nothing.

Windows 98 SE, overlay `vm/disk.qcow2`, `-cpu pentium3` (the guest has no network):
- [x] 2011 setup (`DUCSET11.EXE`): WinZip box appears; after Setup the guest hangs (pointer and Ctrl+Alt+Del dead, still hung after 5 minutes).
- [x] 2011 program folder copied from the Wine install to `C:\DB6`, `MDraw32p.ocx`, `DrbObjs1.dll`, `DrbEnum1.dll` registered: "Invalid WEF File / Wef file is not valid. Program aborting." With `DrawBrd.wef` in `C:\DB6` and in `C:\My Documents\Elite Software Data\Drawing Board 6`: no window, no message, several minutes. No message names a Windows version.

Menus, drawing of the guide's first job (screenshots `shots/q39 q43 q45* f0-f7 v0-v8 w0-w3 n1-n7 h1-h6 t1 t2`):
- [x] Format: Bring to Front (rectangle hid label and dimension line), Send to Back (showed them), Bring Forward, Send Backward; Flip Horizontal, Flip Vertical on a polygon (mirrored); Free Rotate Mode (yellow corner handles, green centre; dragging a corner turned the triangle; Esc ended); Font submenu Bold Ctrl+B, Italic Ctrl+I, Underline Ctrl+U, Left, Center, Right, Standard, Stretchable, Enclosed Multiline, Boxed, Text Color (greyed with a rectangle selected, enabled with nothing selected).
- [x] View: Zoom In (154 to 185%), Zoom Out, Page Width (76%), Whole Page (51%), Zoom and Pan (left drag down zoomed out to 39%), Show Rulers off, Show Catalog Browser (focus only when open; brings it back after X).
- [x] Window: Cascade, Tile Horizontally, Tile Vertically, Minimize, Arrange Icons, Restore (drawing maximized), Close ("Do you want to save the changes to 'guide-first'?").
- [x] Help: Overview, Frequently Asked Questions: nothing. Tip of the Day: box says TIPOFDAY.TXT not found. Web submenu: Free Online Instructional Videos, Free Software Demos, News Room, Program Updates, Training Services, Elite Software Home Page. About: "Version 6.01.195 Demonstration Version", "For Demonstration Use Only", License... button. Send Mail: "Shell Error" for a mailto: address.
- [x] File > Close greyed with drawings open (second time).

## For the writer
**Later session (guide written; see review.md), overrides what follows:** Ductsize started; `Sample DB.dsw` opens and its Project > Drawing Board shows a full plan (rooms, walls, doors, ducts). Room and Supply Trunk Special tabs read (`shots/o1.png`, `o2.png`). File > Save Copy of Drawing As Template to `.dtp`, opened in DrawBrd; box select + Ctrl+C, new drawing, **toolbar Paste** brought walls, door, window, runout, dimensions, room name (`p5.png`; Ctrl+V just before showed nothing). Saved `plan-room.dbp`, reopened after restart (`p15.png`). DXF of it: ENTITIES empty. View: Zoom In, Show Rulers toggle work; Show Catalog Browser only gave the browser focus (once). Help: Getting Started shows nothing; Read Me gives Shell Error. Right click on empty paper: Background Properties, Units, Scale, Grid, Layers, Sheets, Page Setup, Zoom and Pan, Zoom Window. Format: Group, Ungroup, Rotate Left work (rotated text/dimension figures vanished). File > Close greyed. Guide's first job followed to reopen (`w3.png`, `w4.png`).

Tried: every Draw tool, save/reopen, all export types, DXF import, sheets, layers, group, rotate, colours, line style and width, the settings dialogs (looked at), Undo and Print Preview (opened). **From help only** (most of the rest): how rooms, walls, doors, windows and ducts behave; most View, Window and Help items. **Open**: placing catalog objects (below; so rooms, walls, doors, windows, their properties and their DXF are all unseen), Help items, most View and Format commands, Ductsize (never started), Customize Toolbars, Page Setup changes, templates, Ductsize.

**Help text**: the program's own `Drawbrd2.chm` did not install. Drawing Board's topics are inside `Elite Software\Ductsize 6\Ductw.chm` (extract with 7z; topic files `drawing_board_*.htm`). Text already extracted: work folder `mytools/chm2txt.py`, result `txt/dbhelp.txt`. `Drawing Board 6\Readme.doc` is a version history 2001-2010 (catdoc).

Traps, most useful first:
1. **DXF export writes no objects** (AutoCAD 10 and 14; each shape, all together, selected, imported DXF). Use WMF or EMF to get the drawing out.
2. The Export box remembers the last type, also after a restart; the typed extension does not choose the format. Types: DXF AutoCAD 10, DXF AutoCAD 14, WMF, EMF, BMP, MetaDraw.
3. A printer must be installed, or New hangs.
4. Display bug in feet and inches: a value just under a whole foot shows one foot too many (4'-11.83" shows as 5'-11.83"; seen on every unsnapped polyline and polygon).
5. Text is real size (default 40-53 units) and nearly invisible at 1/4" scale when the whole page is shown: zoom in.
6. BMP export is huge (tens of MB).
7. A new template's border is one Container object: click it and press Del for a blank page.
8. After typing a value in Object Properties, keys keep going to that field; click the drawing (twice) or restart before typing text.

## Screen
[x] Menus: File, Edit, Draw, Format, View, Drawing Board Tools, Tools, Window, Help. Toolbars below; Catalog Browser and Object Properties docked left; tabs of open drawings at the bottom. Screenshots `shots/menus.png` (in the work folder, as all shots).

## File
- [x] New Ctrl+N: "New Drawing File": tabs Templates, RHVAC Drawings, Ductsize Drawings, CHVAC Drawings; Browse..., preview. 16 `.dtp` templates: 8.5x11, 11x17, 22x17, 36x24 at quarter, eighth, 1:50, 1:100. `newdlg.png`
- [x] Open Ctrl+O, Save Ctrl+S, Save As..., recent files, Exit
- [ ] Close, Save Copy As Template..., Print Setup...
- [x] Import...: file types start at DXF AutoCAD 14 (help: DXF 10/14, WMF, EMF, BMP, MetaDraw; try.md: also JPG, All files). DXF opens "DXF File Conversion Guide - Page 1 of 3", "DXF drawing units:" (Inches), Back, Next, Preview..., Finish, Cancel. Finish imports as one container object. `imp.png imp2.png`
- [x] Export...: "Export As"; see traps 1, 2, 6. All six types written.
- [x] Closing a changed drawing asks "Do you want to save the changes to 'NAME'?" Yes/No/Cancel.

## Edit
- [x] Undo...: window "Undo" with a preview, "Position:", |<, < Undo, Redo >, >|, "Maintain Current View", OK, Cancel (opened; `undo.png`)
- [x] Delete (Del). [ ] Cut Ctrl+X, Copy Ctrl+C, Paste Ctrl+V (help: paste goes to the centre of the window), Edit Object (help: containers, bezier, polyline, polygon, text)
- [x] Selecting: click an outline; drag a box for objects wholly inside; Ctrl+drag (all touched). Help: Shift+click adds. Several selected shows "Multiple Objects".

## Draw
All tried: drag for Line, Rectangle, Rounded Rectangle, Ellipse, Arc, Pie, Chord, Bezier Curve, Dimension Line; Polyline and Polygon: click each point, Esc ends; Text: click, type, Enter. Drawn shapes are not left selected. Shapes snap to the 6" grid; polyline and polygon points did not (help: Ctrl toggles snapping, Shift forces horizontal/vertical). Arc/pie/chord have two yellow end handles, rounded rectangle two yellow radius handles.

## Format
- [x] Object Properties: tabs Standard (Object, Layer, Sheet, then Left/Top/Width/Height, or StartX, StartY, EndX, EndY, Length, Angle), Special, Appearance (Fill Color, Fill Style, Line Color, Line Style, Line Width, Shadow, Shadow X, Shadow Y, Shadow Color), Font (Size, Name, Bold, Italic, Strikethrough, Underline, Horizontal Alignment, Vertical Alignment, Text Style "Enclosed Multiline", Color, Rotation). With nothing selected: "Background (Defaults)", sets new objects; also Dimline Color, Arrow Width 2.76", Arrow Length 2.76", Arrow Style "Perpendicular Arrow".
  - Line Style list: Auto, Solid, Dash, Dot, Dash dot, Dash dot dot, Invisible. Shadow: None, Light, Normal, Solid. Line Width: type a number, Enter.
- [x] Units, Scale, Grid, Layers, Sheets open one box "Drawing Properties" (close with OK/Cancel, not Esc)
  - Units: "Length and width units:" Twips, Points, Inches, Feet, Feet And Inches, Yards, Miles, Millimeters, Centimeters, Meters, Kilometers; "Display decimal places:" 2
  - Scale: "Drawing scale:" list (1:10 to 1:1000, 1"=1", 0'-6" down to 0'-0 3/16"=1'-0" and more) and "Multiplier:" (48)
  - Grid: Snap to grid Yes; Grid style Under; width 6, height 6
  - Layers: Name, Visible, Select, Line Style, Line Color, Fill Style, Fill Color (all "Auto"), Add, Remove. Predefined: Floor Plan, Room Background, Room Names, Supply Ductwork, Appliances, Electrical, ...
  - Sheets: Name, Active, "When this sheet is not active, make it..." (Visible and grayed); Add, type name, Enter. [x] Current sheet is chosen in the toolbar list. Print Preview showed the grey sheet too.
- [x] Page Setup: Page Size "Letter", Width 8.5 in, Height 11 in, Portrait/Landscape, margins Left Right Top Bottom 0
- [x] Group (makes a "Container"), Rotate Right, Line Color, Fill Color (menu: Auto, 20 swatches, Other..., Copy, Paste; with nothing selected it changes the default)
- [ ] Bring to Front, Send to Back, Bring Forward, Send Backward, Ungroup, Free Rotate Mode, Rotate Left, Flip Horizontal, Flip Vertical, Font submenu
- [x] Toolbar layer list moves the selection to a layer
- Right click on an object: Object Properties..., Special..., Appearance..., Font..., Rotate/Flip >, Order >, Zoom and Pan, Zoom Window, Delete

## View
- [x] Select Objects, Zoom Window (drag), Zoom To Whole Page, Zoom To Fit All
- [ ] Zoom and Pan (help: left drag zooms, right drag pans), Zoom In, Zoom Out, Zoom To Page Width, Show Rulers, Show Catalog Browser; mouse wheel zoom and middle drag pan (readme)

## Drawing Board Tools / Tools
- [x] Drawing Board Options... (same box from Tools > Options...): Recent Files 4, Maximum Undo Operations 200, ticked: Buffered repainting (slower), Full object moving for native objects (slower), Compress drawing file when saving, Default to Save as Internal on New Drawing Options, Move to next property on pressing Enter, Load all available catalogs upon opening drawing, Show X,Y distance tooltip while moving objects, Enable the Undo feature (slower)
- [x] Special Property Category Manager... (opened): Component Object, Smart Figure, categories Add/Edit/Delete/Copy/Paste/Move Up/Move Down, Done
- [x] Print Preview Drawing: toolbar print, print page, open, save, PDF, page arrows, page/zoom modes, zoom %, Close Preview. **Alt+F4 there closes the whole program.** PDF tried in try.md.
- [ ] Save Copy of Drawing As Template..., Customize Toolbars, Reset All Drawing Board Toolbars, About (try.md), Tools > Toolbars, StatusBar
- Import Into Drawing / Export From Drawing: same as File

## Window, Help
- [ ] Cascade, Tile Horizontally, Tile Vertically, Arrange Icons, Minimize, Restore, Close
- [ ] Getting Started, Overview, Frequently Asked..., Tip of the Day, Read Me, Elite Software On the Web, Send Mail, About

## Catalog Browser
- [x] Looked: list box of catalogs and icon tabs: Rhvac MJ8 Drawing Objects (Room/Walls, Window, Sliding Glass Door, Single and Double French Door, Skylight, Single, Double, Roll-Up Door), Plumbing Fixtures, Furniture; files also: Appliances, Architecture, Electrical, HVAC Equipment, Heating, Landscaping, Miscellaneous, Ductsize Drawing Objects, Custom Example (`Public\Documents\Elite Software Data\Drawing Board 6\Catalogs\*.dbc`)
- [x] Right click an icon: Change Object Icon..., Use Default Object Icon, Change Object Name..., Help on this Figure, Cut, Copy, Delete
- [ ] **Placing an object: not managed** (two agents). Help: drag it onto the drawing.
  - Wine 11: the drag **does start** (`WINEDEBUG=+ole` logs `DoDragDrop`, then the drop target is fetched and `fixme:ole:OleQueryLinkFromData ... stub!`), but no object appears, and a ctrl-drag box over the page selects nothing. Same with slow separate mouse steps, with `GrabPointer`=`N` under openbox, and in a Wine virtual desktop. So a Wine drag-and-drop fault is the likely cause (inference). Also nothing: double click, Copy then Ctrl+V, Enter with the icon selected. Edit > Paste was then enabled but was not clicked.
  - Windows 98 SE in QEMU: no run of the program. The 2011 installer `original/ducsetup.exe` stops with "A fatal exception 06 has occurred" (seen twice, `-cpu pentium2`; not tried with `pentium3`). `original/DucSetup-2005.exe` (Ductsize 6.01.182, Drawing Board 6.01.136) installs, with `-cpu pentium3`, into `C:\Program Files\Elite\Drawbrd`, but `DrawBrd.exe` dies at the splash: "DRAWBRD caused an invalid page fault in module DRAWBRD.EXE at 0167:004d587b". Same after a restart and after running Add Printer for an HP printer.
  - Not tried: Windows XP or later in QEMU (the most promising), the 2011 installer on 98 with `pentium3`, Ductsize on the 98 machine, Edit > Paste.

## Ductsize
Installed beside it (6.01.273, duct sizing calculator with the same drawing board inside). Never started (neither under Wine nor on the Windows 98 machine), so whether it draws or saves is unknown.

## Test drawings session (1 January 2027, Wine 11)
- Tried: catalog figures place by right-click > Copy and the toolbar Paste (Furniture); Edit Object on a bezier shows four yellow control points to drag; arc and pie end handles drag through 270 degrees; details and traps in `../testdata/fine/README.md` and `format.md`.
- Seen once: with 10 lines selected, typing Left and Top moved only one end of each line (a group moves properly).
