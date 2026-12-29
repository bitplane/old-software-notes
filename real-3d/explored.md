# Real 3D 1.3 demo: what was explored (29 December 2026)

## For the writer
Guide is written (`../guide.md`). Tried: see [x]. From the program's strings or menu only: [ ].
Traps: Save does nothing; pictures written are header only; right button cancels; Create root is not "new".

## Menus (all opened and photographed: shots/sh1, sh2, sh4, sh5)
- [x] Primitives: triangle 3 clicks, rectangle 2, circle 2, prism 3, cube 2, pyramid 2, sphere 2, cone 3 (name cutcone1), cylinder 2, hyperbol 3, lamp 2
- [ ] Cut hyperbol
- [x] All nine Tools, each to a finished object (click order in guide.md). Pixel tool fed with a small ILBM of our own (notes/shots/dots.iff)
- [x] Hierarchy list: level name enters, top name goes up; primitive selects. Teapot in candlescene (type OBJECT) did not open. Right click on a name: "Illegal selection". Double click: nothing
- [x] Create (obj0, no requester), Create root (newroot above root, no requester seen)
- [x] Info: fields and switches (switches not pressed)
- [x] Move (m); right click cancels, Esc does not
- [x] Move to, Stretch, Size, Rotate, Mirror, Extend, Explode, Copy, Rename, Locate, Delete, Color; Painting only on an object without a painting ("... has no painting"). No bend command in any menu
- [x] Material (b): requester opened, list read, cancelled
- [x] AND: rendered, result is the intersection. AND NOT: second object becomes type AND NOT, name darker; result picture not isolated
- [x] EOR, AND with paint, AND NOT with paint, DIVIDE: applied and rendered once, results unclear (review.md)
- [ ] Wildcard
- [x] Materials Load (materials), Create requester (mat0, start values); [ ] Modify, Delete, cycling Mapping/Maptype
- [x] Animation Load (candlescene; Replace/Concatenate/Join), Size 5, Orbit for observer (path, right click, From 0 To 4)
- [ ] Animation Delete, Insert, Remove, De-expose, Rotation, Direction, Edit orbit; Aim point; Observer Position/Rotation
- [x] Wireframe view: pad drag, >>, Frame; [ ] REC, CLEAR, PLAY, AR, RBOX, SAVE, sliders
- [x] Rendering: FAST, NORMAL, SHADOWLESS; RENDER; EDITOR; Control menu (shots/p4), Exit
- [x] Picture Save: requester, typed DH1:pic1, OK: no file
- [x] IFF-24 and TARGA: header-only files (../testdata)
- [ ] LAMPLESS, OUTLINE, other options, sliders, BOX, Print
- [ ] Macro, Projects > Screen, Settings (submenus read, not used), Extras (submenus read, not used), Colors/Palette
- [x] Exit: "EXIT REAL 3D", OK returns to the Shell
- [x] Objects Save, Animation Save, Materials Save: nothing (../try.md); Objects Load mattlamp
