# MiniDraft 1.10: what was explored
The guide is written (../guide.md); what is left untried is in review.md.

## For the writer
**Unregistered ("PD") version refuses** with the alert `MiniDraft v1.10 / This facility is disabled. / Send in your registration fee / to obtain the full version.` followed by `One-off registration fee £12. / Registered users subtract fee / already paid.`: Edit > Import ASCII Text, Edit > Import ASCII CADja, Edit > Export ASCII CADja. IMG file import is greyed. Manual: only one X and one Y page... the Y pages strips and Copies are disabled too (not provoked). The resource also holds a `The 'tile' facility is disabled` alert (not seen).

**Traps** (all tried)
- Dialog number fields keep their old values and typing is added to them: press Esc to clear a field, Tab to the next. Also the file selector keeps the last name.
- Angle fields are `___._`: typing 30 is 30.0, 300 is 300.0.
- Line, polyline etc. stay armed: right click ends the object, a second right click leaves add mode. Mouse (Alt/M) repeats until a right click.
- Box hangs on the pointer by its LOWER LEFT corner (manual says top left: wrong).
- Regular Polygon / Regular Polyline do not draw: the shape goes to the paste buffer; use Paste (F4). Its dialog field is Radius (manual says diameter); title of both is "Regular Polygon".
- Library shapes also go to the paste buffer.
- Toolbar icons work, but only with a held click (p: in drive.py); a short click does nothing.
- Saving an empty drawing writes nothing, without a message.
- A Guide line is visible when drawn, but not after any redraw (Home, Load), with Tools > Guides ticked or not.
- Placing clicks in the emulator need to be held about 0.4 s.

## Checklist
### Desk, File
- [x] About: v1.10, Jim Taylor 1992, address, "Future enhancements: plotter output, more tools, image handling?", buttons Ok, Registration, History. [x] History text ( April 1992 v1.00 "Released (escaped)"; August 1992 v1.10 Manual updated, Restoreable Undo, Ascii import, Portrait printout, Save null file fixed, More library shapes, HOME key implemented, Grid within window area, Large screens supported)
- [x] Clear: on a changed drawing alert `!! WARNING !! The drawing has been changed` Save / Lose / Cancel
- [x] Load: opens C:\DRAWINGS\*.DBD, shows the full view (Mag 1:3); Home gives 1:1
- [x] Save as   [x] Save (writes without asking)
- [x] Hardcopy dialog: 9 Pin / 24 pin; 1:3 1:2 1:1; Portrait / Landscape; User Setup: Dots/col ±, Columns/page, X pages, Y pages, Copies; Printer Paper width A4 A5 A6 80 132; Drawing size 2A A0..A6 80 80a 132; Auto setup, User, Print guides, Print, Cancel. Defaults seen: 24 pin, 1:2, Landscape, 719, 125, 1, 1, 1, width 80, size 80. Print wrote data to the emulated printer. X pages 2 printed without complaint.
- [x] Quit (save test)
### Edit
- [x] Mark F1 (drag a rectangle, shown inverted), Cut F2, Copy F3, Paste F4 (repeats until right click)
- [x] Rotate F5 (90 anticlockwise), Vflip F6 (mirror left-right), Hflip F7 (mirror top-bottom), Scale F8 (dialog "Scale Block" Magnify, Reduction; 2:1 tried). They act on the paste buffer and add up.
- [x] Block Save (door.blk)  [x] Block Load (loaded and pasted)
- [x] Import ASCII text, Import CADja: refused. Export CADja: refused. IMG greyed.
- [x] Mouse (click a point, then where it should go). [x] Keyboard: dialog "Sceen offsets" Horizontal, Vertical ([ ] apply new values)
### Graphics
- [x] Add (Space); Line, Circle ("Rad"), Arc ("Rad, Beg ang, End ang"), Text, Box ("rectangle": Width, Height), Polygon (click points, right click closes and fills), Ellipse and Elliptical arc ("Elliptical": H-rad V-rad Beg ang End ang), Polyline (right click ends)
- [x] Regular Polygon, Regular Polyline ("Radius, #Sides (3-128), Angle")
- [x] Libraries Architectural ^A, Mechanical ^M, Electrical ^E: a box of icons, pick one, Ok, Paste
- [x] Text dialog: Text line with column ruler 1..50; normal heights 4 6 13 26; style buttons; VECTOR button; four arrows; Bk; Vector text angle, size (%); Vector Font Filled / Line. [ ] normal text styles and directions
### Tools
- [x] Undo (menu): removed a whole pasted door at once. Uundo restored it. [ ] Undo/Alt+Undo keys
- [x] Set Origin ^F (click: marker moves there)  [x] Last view (back from full view)  [x] Units (Magnify 1, Reduction 1, Pixels/grid 10)
- [x] Attributes: fill patterns, perimeter switch (dotted square at right), line styles (6), line end styles (square, arrow, round for each end), Width, Guide, Bk, Rep Tr Xor Rev. Tried: style 2, width 5, arrows, Guide, solid fill. [ ] Tr/Xor/Rev, Bk off, perimeter off
- [x] Grid ^G (dots, 10 px)  [x] Snap ^S (line ends go to grid points)  [x] Drawing Edge off/on (menu)  [ ] Guides (see trap)
- [x] Help: dialog "Help": Alt/Insert left button, Alt/Clr-Home right button, Alt/arrows 8 pixels, Alt+Shift/arrows 1 pixel, arrows page 90%, Shift/arrows 10%, Z zoom in, Alt/Z zoom out, Help this dialog. "[Alt sign] in menu items = Alt, ^ = Control"
### View
- [x] Z (Mag 2:1), Alt/Z back. [x] eye icon full view (Mag 1:3, dotted sheet edge). [x] magnifier icon mark-and-zoom (Mag 3:1). [ ] arrow paging
