# Fast Plans 6.1 demo: what was explored (29 December 2026)

## For the writer
**Tried (stage 1 and "finish"):** demo refusals; new drawing (external walls, layout design rooms, metric, feet and inches); all door types incl. folding; windows; internal wall; Split / Change type / DELETE external wall; Edit Copy, Paste, Move or Rotate, Change text, Erase; Design Rooms new, max size, delete, move, expand, shrink, finish, Mark External Walls; all toolbar icons identified; library symbol placed; Customise dialogs; Tools shapes and text; manual dimension; upper floor; stairs; save, Open, reopen.
**Writing stage, tried:** walkthrough to save and reopen, EXPAND base (arrow, position line with Enter, "EXPAND BASE BY" distance; left a stray line by the window), closing a wall with "+", Undo of it, RoundRect (radius box first), circle by radius, "No wall marked" off the wall.
**Only from help/program texts:** EXTEND/SHORTEN Internal Wall, SHRINK Floorplan Base, angled walls ("a"), DATUM/CENTRE use, ALTER Finished Room completion, ADD to a library, printing.
**Open:** Change Colour, Line Style, Textsize, Zoom items, Second Floor, Help menu, Calibrate, Printer Setup.

### Findings of the "finish" stage
- Toolbar, left to right (tooltips): Undo Last Object, Set Datum Reference Point, Find Centre of Line, Find Centre of Rectangle, Erase/Delete, Display Mode, Show Overlays, Text, Draw Multilines, [cursor distance box], Windows, Doors/Openings, Draw Internal Wall, New DESIGN Room, FINISH Design Rooms, Alter Finished Room, Max DESIGN Room Size, Mark External Walls on LAYOUT, Toggle Layout Grid.
- Split External Wall: point between wall lines, Enter. Not limited: 3 splits gave 7 external walls (the 6-wall limit only applies when drawing the base). Change External wall type: click wall, wall-type dialog, OK. DELETE: click wall line, gone at once, no question; dimensions stay.
- Copy: drag right round items (status "1,Circle"), Paste: copy appears bottom left; click reference point, click new place, Enter. Move or Rotate: drag round, click reference point; left click moves, right click gives "ROTATE clockwise" box (default 90), + and - fine-tune, Enter locks.
- Change text: click middle of text or dimension, box, type, Enter ("maximum of 24 letters/numbers/spaces"). A dimension can be overwritten with a word.
- Design rooms: Shrink/Expand: click room, arrow key, "ADJUST ROOM" box, distance, Enter. Move: click with LB, arrow, distance. Delete: click room. Max size: click empty area, dialog pre-filled (6240 x 4540), OK makes the room. Rotate: prompt seen, a square room shows no change. Toggle Layout Grid on a plan view: "You must be in a LAYOUT VIEW to use this function". Missed click: "no room selected"; Max size outside walls: "NO SELECTION / the click was probably outside the external walls".
- Layout method: New > "layout design rooms" > internal wall thickness > room dialog; drag rooms (auto-align); toolbar Mark External Walls > wall type > Enter on each inside corner clockwise and on the start again. Gives "External Area / Area and Dimensions should be checked manually / Total Building Area this floor: 22 sq. metres".
- Folding doors need 2nd step: after placing, "press enter when cursor is nearer the face wall line" (sliding, garage, slide-into-wall, wardrobe ask the same). The earlier failure was from skipping this.
- Limit counter, one placement each: window 1, wall opening 1 (6 accepted, 7th refused), garage 1, wardrobe 1, sliding-into-wall 2, folding 2, sliding with side frames 0, entry frame 0, hinged single 0; hinged double 1 (seen once). With the counter at 6, hinged doors are refused too.
- Feet and inches: "measurement" box with feet, inches, fraction; area given in sq. feet. New drawing dialog remembers the last "start with" choice.
- Customise: Grid: "Spacing in millimetres" (1000) then grid colour; Merge: "Millimetres" (1000); DR colours: wet, bedroom, other in turn; Default Colours: background, ..., overlay in turn; Dimensions: offsets internal/external 375/overall 750, text horizontal/parallel, 9/10 pt; Doors: width 820 mm / 30 in, angle 30/60/90, thickness 1/2; Font: Windows font box.
- Libraries: Electrical: computer, hotplate. Furniture: dining table, double bed, round table, single bed. Plumbing: kitch sink and disposer, kitchen sink, laundry tub, shower tray, standard bath, vanity bowl, wc. Miscellaneous: floor tile corner. To place: single click a name (preview bottom left), OK, click reference point on the symbol, click new place, Enter. Pressing Enter without clicking a name places nothing.

Help: `fphelp.chm` (HTML, `7z x`), also `FPWHLP.HLP`. `tools/res.py fp61.exe` dumps every menu, dialog and status string.

### Traps
- **The window/door limit counts uses, not objects on screen.** Deleting a window gave nothing back; the count is kept
  in the file (header field 3) and still applied after reopening. A drawing whose Windows dialog was OK'd
  but no window placed has count 1. Files with a single hinged, sliding or entry-frame door have count 0, so which
  door types count is not established. The room count is header field 2, also kept after reopening.
- Once the 6 are used up, the whole Doors/Openings command is refused, so no door on an internal wall either.
- Auto Save is on at start: File > New creates the file at once, every change is written, Save is grey. Save As writes a
  copy; "original is still in use", so work goes on in the old name.
- The Doors dialog remembers the last type and number of doors.
- Order for doors: dialog, then (for most types) point at the wall and press Enter, then the type's own dialog. For
  hinged doors the swing-icon dialog comes first. The swing icon must suit the wall's direction, or "No wall marked".
  Single hinged door was placed on a right-hand (vertical) wall with the first icon; on a top wall it gave that message.
- Windows and openings need the pointer between the two wall lines ("press enter when cursor is between wall lines").
- The Number of Lines box of Draw Multilines starts with the words "Number of Lines": type a number over it.
- One crash (Wine "fp61.exe has encountered a serious problem"): Zoom > Back to Normal / further drawing while the view
  had auto-scrolled during a design-room drag. Cause not isolated, seen once.
- Dragging near the window edge auto-scrolls; design rooms start in the bottom left corner.

## Demo limits and refusals (all seen on screen unless said)
| what | limit | title and wording |
|---|---|---|
| external walls | 6 per base; the 7th wall is refused | "DEMONSTRATION ONLY": "this DEMO restricts you a base with up to 6 external walls only - Restart with FILE/NEW" |
| windows + external doors | 6 uses (6 windows accepted, 7th refused; then Doors refused too) | "DEMONSTRATION ONLY": "This is an evaluation programme. You have already drawn some windows/external doors" |
| design + fixed rooms | 4, "including any deleted" (the message; 5th design room and a fixed room refused, also after reopening; a successful delete then New was not confirmed) | "DEMO LIMIT": "This demo allow a maximum of 4 rooms - including any deleted" |
| File > Rotate/Mirror Drawings | refused | "ROTATE/MIRROR": "This function is not available on the demo - it will rotate the entire drawing 90, 180 or 270 degrees or mirror reverse it" |
| File > Save as a bitmap .BMP | refused | "SAVE AS .BMP": "This function is not available on the demo - it saves your drawing as a bitmap file, for use in other programmes" |
| Views > Site Plan | refused | "SITE PLAN": "This function is not available on the demo - the site plan shows the floorplan base scaled down, you can move and rotate it, add lines, text etc.," |

At File > New: "DEMO": "This programme is for DEMONSTRATION ONLY / Some functions are disabled, others have limits on
usage". The exe also holds "This is an evaluation programme. This function is only available on the real programme";
from the disassembly no call passes that message's number, so it appears unused. The registered program shows the
buyer's name where the demo says "DEMONSTRATION ONLY" (readme). Help and readme agree on 6 / 6 / 4; readme says
price US$63 (A$89).

Not demo refusals: Print without a printer: "Before you can perform printer-related tasks such as page setup or printing
a document, you need to install a printer. Please install one and retry." Stairs with one floor: "You only have one
floor". Alter Finished Room with none: "There are no fixed rooms". Views > Room Layout on a wall-first drawing: "There was
no layout view for this drawing, use FILE/NEW and select 'layout design rooms'".

## Checklist
Screenshots: `shots/menus.png` (menus), `shots/more-commands.png` p01-p15 (order: windows limit after reopen, room limit
after reopen, Copy, Paste, Alter Room, Display Mode, Overlays, Room Layout, Split, Change wall type, Delete wall, Expand,
ADD library, Titles, Calibrate Printer), refusal*.png.

### File
- [x] New: name (up to 24, no extension); "layout design rooms" / "drawing external walls"; metric / feet & inches. Then wall type: custom (2 or 4 lines; defaults 4 lines, width 270, gaps 110 and 50), cavity brick 275 (4), solid brick 230 (2), brick veneer 240 (4), 200/150/100/75 walling (2). Then secondary lines BELOW (default) / ABOVE / LEFT / RIGHT of main line.
- [x] Open (Windows file box, `.DB0`), [x] Save As (save test), [x] Exit (ordering notice first)
- [ ] Save (grey while Auto Save is on), [ ] Auto Save off
- [x] Rotate/Mirror: refused. [x] Save as bitmap: refused. [x] Print: printer message. [ ] Printer Setup
### Views
- [x] Display Mode: walls normal / cross hatched / solid for advertising; show all dimensions (dialog only)
- [x] Show Overlays: ground, first, second, show dimensions on working floor (dialog only)
- [x] Ground Floor, First Floor: first time asks "Will the outside dimensions be the same as the ground floor?" Yes, then wall type dialogs, then the base is drawn. [ ] Second Floor
- [x] Site Plan: refused. [x] Room Layout: see above. [x] Floor Area: box with TOTAL, ground, first, second floor area in sq. metres
### Zoom
- [x] Back to Normal (see crash), [ ] Zoom UP, [ ] Fit on Screen, [ ] Shrink by Half
### Edit
- [x] Erase/Delete: "DRAG LB completely over items to DELETE - WALLS will not be deleted with this function"; deleted a window
- [ ] Copy (prompt: "press LEFT Button and DRAG over objects to COPY - use PASTE to insert the copy")
- [ ] Paste (inserted the shipped clipboard text "one way of using Design Rooms"; "click LEFT Button on a reference point and MOVE, press ENTER to finish")
- [ ] Move or Rotate, [ ] Change text/number, [ ] Alter Finished Room (only the message)
### Tools
- [x] Line (drag, or Enter + arrow key), [x] Line + Text (drag, then "line text" box: up to 20 characters, LEFT/ABOVE or RIGHT/BELOW)
- [x] Arc (Enter on both ends, level or upright; then "ARC HEIGHT", minus for below/right), [x] Circle (drag from centre), [x] Ellipse (drag)
- [x] Rectangle (Enter on a corner, arrow + length twice). [ ] RoundRect (asks RADIUS, but nothing was saved; try again)
- [x] Draw Multilines: number of lines, Enter, arrow + length, then Enter where the last line starts; 3 lines seen
- [x] Text: "text details" (font Arial, weight 700, 12 pt; centred or to the right of cursor; horizontal/vertical), click the point, type, Enter (80 characters)
- [ ] Change Colour, [ ] Tool Line Style (solid thin, solid thick, dashed, dotted, dot dash: from the dialog resource), [ ] Textsize
### Walls & Base
- [x] Draw Internal Wall: width (110 default) and side of second line, Enter on start, arrow + length
- [ ] Split External Wall ("press ENTER on external wall at point to split wall to two"; see whether it hits the 6-wall limit)
- [ ] Change External wall type ("click Left Button on external wall"), [ ] DELETE External Wall ("click LB on line of EXTERNAL wall"), [ ] EXTEND / [ ] SHORTEN Internal Wall, [ ] EXPAND ("press ARROW key of direction") / [ ] SHRINK Floorplan Base
- [x] Doors/Openings: width of each door (870 default), number; hinged (1-2), entry frame with hinged (1-2), sliding with side frame(s) (1-2), sliding that can go into the wall (1-2), wardrobe passing sliders (2,4,...10), folding (max 10), garage (1), wall opening. All placed but folding (open). Wardrobe with 1 door: "You cannot have an opening bigger than the sum of the door widths - reselect door icon"
### Design Rooms
- [x] New DESIGN Room: first time asks internal wall thickness for the floor; then name (15), sizes (3000 x 3000), no/wet area/bedroom/other colour, sizes shown none/both/horizontal/vertical. Appears bottom left; drag with left button (aligns)
- [x] FINISH Design Rooms: becomes a room with double-line walls and dimensions
- [ ] Max DESIGN Room Size, Delete, Expand, Move, Rotate, Shrink Room, ALTER Finished Room, Toggle Layout Grid, Mark External Walls on LAYOUT
### Other
- [x] Manual Dimension (Enter on 1st and 2nd point, the 1st sets the arrow offset; "Measurement" box to accept or change)
- [ ] New Room (fixed) (prompt "Click cursor in new ROOM area, near corner to work from"; only tried at the limit)
- [x] Windows: width, height (1728 x 1152), 7/9 pt, show sizes, show cill; then point between the wall lines, Enter
- [x] Stairs: width 900 (800-2000), halfway return landing / straight, stairwell length 2000 (600-7500), storey height 2550 (2000-5000), TOP tread at top/right/bottom/left of screen; then position and Enter. Drawn on both floors
### Customise
- [x] Floor Plan Titles (dialog: four titles, 24 characters), [x] Calibrate Printer (dialog: "15000 m.m printed out at 100:1 scale shows as")
- [ ] Default Layout Grid, DESIGN Room Merge, DESIGN Room Colours, Default Colours, Default Dimensions, Default Doors, Default Font
### Libraries
- [ ] ADD to a library (prompt "click LB just outside one corner and DRAG over new library item")
- [ ] Electrical, [ ] Furniture (list: dining table, double bed, round table, single bed; prompt "click reference point on library object & click new position"; nothing appeared), [ ] Plumbing, [ ] Miscellaneous. Files are in `libs\`
### Help
- [ ] Introduction, Contents, Search for, Context help, Examples, Hints, How to, Quick start (topics from `fphelp.chm`), [ ] About
### Toolbar
- [ ] icons (help topic `icon.htm` covers DATUM, CENTRE, CENTRE CENTRE; UNDO per status strings)
