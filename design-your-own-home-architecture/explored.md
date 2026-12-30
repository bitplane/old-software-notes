# Design Your Own Home: Architecture: checklist

"Design Your Own Home", Version 2.5, by Rodger Smith, Abracadata, Ltd., (C) Copyright 1989 (strings in the program file).

## For the writer
Guide written and its first drawing followed in the program (30 December).
Still `[ ]`: see `review.md`.

Traps:
- The program disks do not boot; start from a GS/OS disk (Interiors disk 1 works).
- New shapes and text take the colour in the indicator box. Text typed with white selected is invisible.
- The tool drawn as "000" draws wall studs, not stairs.
- Dupe, Swap, Blend and Mix work on the **palette**, not on objects.
- Changed palette stays after File > New; Options > Default Colors restores it.
- Changing Scale without "Rescale Objects" leaves objects the same size on screen (so their size in feet changes).
  The Scale box keeps "Rescale Objects" ticked from the last time it was used.
- File > New on a changed drawing asks "Save changes to "name" before erasing for a new drawing?" Yes (default)/No/Cancel.
- Save As over a file asks 'Replace Existing File "name"' Yes/No (No is the default).
- The library disk set has ARCH.LIB.1A, 1B, 2A, 2B, 3B: there is no 3A among the six disks.

`[x]` tried to the end, `[ ]` open. Drawings in `../testdata/`. "⌘" is Open-Apple.

## Apple menu
- [ ] About  - [x] Status (⌘?): box with Document, Pages Wide/High/Used, Scale, Drawing Width/Height, Free Memory,
  Largest Memory Block, Memory Used By Drawing
- [ ] Disk Cache  - [ ] Clock (desk accessories from the boot disk)
## File (New ⌘N, Open… ⌘O, Close ⌘K, Save ⌘S, Save As…, Revert, Scan…, Overlay…, Save Paint Files…, Delete…,
Choose Printer…, Page Setup…, Print… ⌘P, Quit ⌘Q)
- [x] New: asks to save a changed drawing  - [x] Open…: "Open which file?", Disk/Open/Close/Cancel, arrows work
- [x] Save / Save As…: "Save File As:", "Free: 76k out of 800k.", New Folder, Disk
- [x] Revert: dim right after Save; after adding a rectangle it asks `Revert to the last version of "Shed" saved?`
  OK/Cancel; OK removed the rectangle
- [x] Quit (⌘Q): `Are you sure you want to quit?` OK/Cancel, back to the Finder; ARCHITECTURE starts
  again by double-click
- [x] Page Setup…, Print…: ImageWriter driver boxes opened and cancelled
- [ ] Close  - [ ] Scan…  - [ ] Overlay…  - [ ] Save Paint Files…  - [ ] Delete…  - [ ] Choose Printer…
- [x] Library house: Open, swap the boot drive to Arch.Lib.1a, Disk, Aframe1, Open; asked for the boot disk
  (`Please insert the "DYOH.INTERIORS" disk.`), put back, Ok; house opened. Only Aframe1 opened.
## Edit (Undo ⌘Z, Cut ⌘X, Copy ⌘C, Paste ⌘V, Clear, Select All ⌘A, Lock ⌘L, Unlock ⌘U, Group ⌘G, UnGroup ⌘H, Info ⌘I)
- [x] Cut  - [x] Copy + Paste: copy lands offset up and left of the source, selected, on top
- [x] Undo: greyed after a save; after Edit > Clear it brought the object back. The Undo button (bottom left) is the same
- [x] Clear: removes the selection
- [x] Select All: all objects get handles
- [x] Lock: handle shows a small ring; dragging does not move it; Info says "Rectangle: Locked"  - [x] Unlock
- [x] Group: one set of handles round both; Info "Grouped Object / Width: 13'0" / Height: 8'4" / Area: 108.87 '"
- [x] UnGroup
- [x] Info: "Rectangle / Width: 5'0" / Height: 4'6" / Area: 17.50 '". Greyed with two separate objects selected.
## Adjust (greyed until something is selected)
(Move To Top ⌘T, Move To Bottom ⌘B, Align With Grid, Rotate Left, Rotate Right, Flip Horizontal, Flip Vertical)
- [x] Move To Top (⌘T menu): red rectangle came over the black one
- [x] Move To Bottom (⌘B): it went under again
- [x] Align With Grid (⌘-): dim with Snap To Grid off (`With grid snap on, click the Selector and an unlocked
  object.`); with it on, an off-grid door jumped onto the grid
- [x] Rotate Left (ROTL)  - [x] Rotate Right (DOOR3)  - [x] Flip Horizontal (DOOR2)  - [x] Flip Vertical
## Text (greyed without text)
- [x] Choose Font… ⌘F: fonts Courier, Geneva, Helvetica, Shaston (start), Times, Venice; styles Plain, Bold, Italic,
  Underline, Outline, Shadow; size list and "Size:" box (start 8); Cancel/OK. Applied Times Bold 12 to selected text (FONT).
- [x] Arrange…: "Arrange Text": Horizontal As Is/Left/Center/Right, Vertical As Is/Top/Center/Bottom, Ok/Cancel.
  Left on two texts moved both to the left edge of the drawing (not to the leftmost text).
## Objects (Bath ⌘1, Doors ⌘2, Windows ⌘3, Stairs ⌘4, Electrical ⌘5, Other ⌘6, Custom… ⌘0, Save To, Clear Some…,
Clear All, Load From Disk…, Save To Disk…)
All palettes open "Get which object?" with Cancel.
- [x] Bath: 13 symbols (tubs, showers, toilets, basins)  - [x] Doors: 12; click one, then click the plan
- [x] Windows: 14  - [x] Stairs: 12  - [x] Electrical: 7  - [x] Other: 15 on page one, a "More" button, 1 on page two
- [x] A clicked symbol appears at once in the middle of the window, selected; drag it
- [ ] placing symbols of the other sheets one by one
- [x] Save To: grouped object; box `Your custom object is saved…`  - [x] Custom… shows it
- [x] Save To Disk…: `Save Custom As:`  - [x] Clear All: `Are you sure you want to delete all custom
  objects?`  - [x] Load From Disk…: `Load Custom Objects:`, loaded the saved file
- [ ] Clear Some…  - [ ] placing a custom object from the sheet
## Options
(See Full View ⌘W, Hide Rulers ⌘R, Show Measurements ⌘M, Measure In ft-dec, Snap To Grid ⌘Y, ✓Auto Scroll, Scale…,
Grid…, Drawing Size…, Stud Tool…, Patterns…, Default Patterns, Default Colors)
- [x] See Full View: whole page, no menus or tools; ⌘W again returns
- [x] Hide Rulers (item then reads Show Rulers)
- [x] Show Measurements: a bar under the title, "Length: 0  Angle: 0"  - [x] Measure In ft-dec: "Length: 0.0  Angle: 00"
- [x] Snap To Grid (⌘Y, menu shows no tick when off); off after restart although the grid dots came back with the file
- [ ] Auto Scroll (ticked at start)
- [x] Scale…: Units Feet-Inches/Metric; 1/32", 1/16", 1/8", 1/4" (start), 1/2", 1" = 1'; "Drawing width: 32.00 ft",
  "Height: 44 ft"; Rescale Objects. 1/8": rulers run to 48 ft, objects unchanged on screen (SCALE8). Back to 1/4" with
  Rescale Objects: the rectangle drawn twice as big (RESCALE).
  Metric: 1:200, 1:100, 1:50, 1:10 (selected), 1:5, 1:1 cm; "Drawing width: 203.00 cm", "Height: 279 cm"; rulers in cm.
- [x] Grid…: 6" (start), 1', 1'6", 2', 2'6", 3'; Show Grid; Snap To Grid. 1' with both: dotted grid, corners snap (GRID1)
- [x] Drawing Size…: click in box, type 3, Tab, 2, Ok; horizontal scroll box became shorter
- [x] Stud Tool…: "Stud Tool Parameters"  - [x] 16" applied: studs drawn 16" apart (STUD16)  - [ ] Info on a stud run, board sizes, orientations
- [ ] Patterns… (opened only): 8x8 pattern editor, colours, Ok/Cancel/Save/Load  - [ ] Default Patterns
- [x] Default Colors: restores the start palette
## Tools (left), all drawn by drag unless said
- [x] arrow (click selects; handles appear)  - [x] line  - [x] wall (two lines at wider pen widths, looks solid at the thinnest;)  - [x] rectangle  - [x] rounded rectangle
- [x] oval  - [x] arc  - [x] polygon (click corners, double-click to finish)  - [x] ninth tool (loop icon, listed as scissors before): free-hand closed shape following the pointer
- [x] stud  - [x] dimension (writes the length, 8'0")  - [x] text (click, type, then pick the arrow)
## Bottom bar
- [x] pen widths  - [x] colour swatches (16; with a selection the object takes the colour)
- [x] pattern swatches (brick tried)  - [x] indicator box (left of swatches): a click turns to a second page of patterns
- [x] Undo
- [x] Dupe, then drag from one swatch to another: the second becomes a copy of the first colour
- [x] Swap, then drag from one swatch to another: the two colours change places
- [x] Blend, then drag from one colour to another: the swatches between become a gradient (PAL)
  Messages: "The two colors on each end of the palette are reserved for the screen display and cannot be changed.",
  "You cannot place a color on itself.", "You cannot blend two adjacent colors.", "You can use this feature with colors
  only - not patterns.", "Click on a color other than white…"
- [x] Trn: the selected object's fill became transparent (outline only) (TRN)
- [x] Mix (needs a tool other than the arrow: "Choose a tool other than the Selector to use Mix."): "Change Mix" window,
  Red/Green/Blue sliders for the current colour, close box top left. Changes the palette, so every object in that colour.

## Third round, 30 December
- [x] Guide's first drawing (10 x 8 ft shed): drawn, saved as SHED, quit, restarted, opened.
- A new drawing's current colour is white; choosing the text tool then gives `Click on a color other than white or
  your typing may not appear.` A held click on a swatch gives `You cannot place a color on itself.` (colour still chosen).
- Snap, Show Measurements: not restored on opening. Grid dots are.
