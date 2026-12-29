# Perspectives demo: checklist

[x] tried, [ ] open, (T) from the program's texts, (L) from the BASIC listing. Pictures in.

## For the writer
Everything on the menus, icon bar and Toolbox that the demo lets you reach has been tried. Open: Shift/Ctrl step sizes (L),
zoom limits and beep (L), coordinate entry. Traps: Ctrl-X deletes although Delete is shaded; the "modified" box's Save opens a
save box (not used); typing into the scale box needs hover, not click.

## A. Start and files
- [x] Double-click !Perspect (icon bar), double-click Chair, Computer, Lamp: each opens with four views (computer.png, lamp.png)
- [x] Second sample dragged to the icon while one is open: "To load a new object, close the current document." (second-document.png)
- [x] Draw, DXF, text on icon and window: ignored, no message (files-dropped-ignored.png, ../testdata/)
- [x] Icon bar menu: Info (Perspectives / 3D Editor / Techsoft UK Ltd / Demo version), User (Single user / Demo version), Quit

## B. Main menu (menus-1.png, menu-process.png, menu-misc-view.png)
- [x] Misc: Info, File info (Modified?, 3Dobject(c0b), path, 16384, date), Object info (360/524, 157/184, 144/204);
      Plot object..., Print object... shaded (their Parallel/Serial and dialogs not reachable)
- [x] Save: Object, Draw shaded
- [x] View: all seven single views, 1st and 3rd angle, four pictorial types (views.png, pictorial-types.png); submenu of the unused angle shaded;
      scale 2 doubles the pictorial view, eye resets; Stereoscopic view
- [x] Enter: New object, Open line, Closed line, Rectangle, Polygon, Circle all shaded. Abandon is in the Menus file, not shown
- [x] Select: All ^A, Clear ^Z, Delete ^X, Delete edges shaded, also with points selected. Keys ^A, ^Z, ^X work (one try each)
- [x] Process: all seven open, contents shaded (Angle 10, Steps 10, Offset 10, Distance 20)
- [x] Zoom: Magnifier 3:1 and back
- [x] Grid/Snap: all four shaded, Snap ticked
- [x] Toolbox (ticked), Coords: X Y Z follow the pointer (100 px = 60.00); OK did nothing

## C. Toolbox
- [x] 16 icons of rows 1 and 2, Select once each: "This function is not implemented in the demonstration version." (refusal.png).
      Padlock sprite looked open afterwards. Names follow the menu order and the pictures (inferred)
- [x] eye, rotate vertical (Select, Adjust, hold), rotate horizontal (Select), zoom (Select, Adjust), stereo

## D. Mouse and keys
- [x] drag box, blue dots, drag a dot moves all, click in space clears (selected.png, vertices-moved.png)
- [x] stereo: mouse turns, Menu+move zooms, Adjust leaves (stereo.png)
- [ ] Shift / Ctrl with rotate icons (L lines 4200-4210); one Shift click made, step not measured

## E. Ends
- [x] close changed window: Save / Discard / Cancel (modified-box.png). Discard closes; reopened file is original.
      Save: "Save as:" box with the file's own path and OK (save-as-box.png). Dismissed, not used
- [x] Quit with a change: "1 file edited but not saved in Perspectives: are you sure you want to Quit?" YES / NO (quit-box.png)
- [x] Disk: nothing new or changed under hostfs after Discard; samples and program unchanged at the end (checksums)
