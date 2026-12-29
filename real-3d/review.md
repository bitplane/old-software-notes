# Review notes

**Tried (29 Dec, second pass):** all nine Tools to a finished object; Modify Move, Move to, Size, Stretch, Rotate, Mirror, Extend, Explode, Copy, Rename, Locate, Delete, Color; Painting only for "has no painting"; Boolean renders. Pictures notes/shots/tool-*.png, mod-*.png; scripts notes/tools/steps/ (b01-b24, lib2.sh). First-picture walkthrough checked earlier. No bend command exists.

**Booleans, fourth pass (29 Dec):**
- candlescene rendered (notes/shots/bool-candlescene.png): the bowl is hollow. From the file's pointers (name 16 bytes, type u16 at +18: 4 AND, 5 AND NOT; flag 0x20 at +20 = has members; u32 first member at +26, parent +30, previous sibling +34): bowl(AND NOT)[ sphere17(AND)[ sphere17(AND)[sphere17, circle38], circle38 ], sphere18 ]. Not checked with Info in the program (clicking bowl selects it, does not open it).
- Box first, long cylinder second, AND NOT, box deleted: a disc is left (bool-cutter-second-box-deleted.png).
- Cylinder first, box second, AND NOT, cylinder deleted, fresh start (tools/bool/v1.sh): round hole through the box, seen by pixel values (bool-hole.png: centre black, box white around it); the picture has been looked at and shows it.
- Open: AND, EOR, DIVIDE and both paint forms on fresh pairs (no results; the tool-call limit ran out). The guide's click for the side-view stretch is worded from the script's points, not retried by hand.

**Other:** Lathe2's curve and Explode's three clicks seen once. Dragging the wireframe pad tilted the wireframe, but Pos stayed 0 0 1000 and the next render was still from the front.

**From the program's texts or menu names only:** Cut hyperbol; Wildcard, Macro, Costs, Representation, Offset, Settings items; material and most rendering settings; that right-Amiga keys work (menus show them); Painting with a painted material.
