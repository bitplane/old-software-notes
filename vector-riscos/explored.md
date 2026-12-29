# Vector demos: what has been explored

## For the writer
(Guide written: `../guide.md`. What was and wasn't tried: `review.md`, which is newer than the lists below.)
- Tried: all tools, the dialogues with hotkeys, Choices, library, layers, masks, interpolate, replicate, radiate, arcs, selection, text (also multi-line), walkthrough. Pictures:, `arc-finish-select-resize.png`, `mask-library-keystrip.png`.
- InfoFiles of 1.55 all read (pictures); their text is retold in the guide, marked (maker).
- Traps: Return does not finish arcs or 4-point curves (Adjust on the last point does); text is lost on changing tool; Multi-line text makes Return a new line; "Too many documents"; System font cannot go to path.
- The lists below are the first session's; its `[ ]` marks are superseded by `review.md`.
- **No saving, no printing.** 1.55, F3: "Message from Vector" - "Saving is not available in this demonstration version." [Continue]. !VectDemo, F3: the same words, button [OK]. Print... and Setup... are grey. Export (Vector, Compress, Draw, Poster) was opened but not run. No way round was looked for.
- **The documentation is in `InfoFiles/`**, as Vector drawings. Open them in the program (double-click once it is running): Tools, Display, Layers, Palette, Interpol, Mask1, Mask2, MultiText1, MultiText2 (1.55 only), PathMerge1/2, Radiate1/2, Replicate1/2, Skeleton1/2, Library. **Only Tools has been read** - read the others first. Also the `Read` / `!Help` text files (saving formats, paths, text, rulers, arranging).
- Version 1.55: splash "Copyright (c) 4Mation 1992-1999", window "Vector: Untitled". !VectDemo: window "<Untitled>", rulers shown, "D D" on its icon, same tool bar.
- Opens: Draw files (tried). DXF: "Cannot load files of this type". !Help names the save formats: Vector file, Compressed (Draw), Draw, Poster, text lines, settings.
- Needs a 26-bit RISC OS (see how-to). Status bar gives the mode ("New drawing: Select mode", "4 objects selected", "Magnification 50%").

## A. Tools (names from InfoFiles/Tools,)
Left column: [x] create straight path (click points, Return ends), [ ] closed straight path, [ ] curved path, [ ] closed curved path, [ ] insert move, [ ] arc, [ ] 4-point curve, [x] rectangle (two corners), [x] ellipse (two corners: with Corner-Corner, two points at the same height give a flat line), [ ] polygon, [ ] select higher layer.
Right column: [ ] abandon operation, [x] Select mode, [ ] Edit mode, [ ] Library mode, [x] Text mode (click, type, Return), [ ] toggle Zoom (Adjust opens Zoom box), [ ] constraint, [ ] drag setting, [ ] origin mode, [ ] grid lock (Adjust opens Rulers box), [ ] lower layer. Below: layer number and line width box.
(Adjust while drawing a path goes to Edit mode, per Read.)

## B. Menus (1.55;, `refusal-export-selection-menus.png`). All seen; only those marked [x] were used
- File: Info, Save F3 [x refused], Options, Export Shift-F3 (Vector, Compress, Draw, Poster; grey: Sprites ^F3, Text area ^F4, JPEG image Shift-F4, Text strings), Print... (grey), Setup... (grey), Save defaults.
- Drawing: Rulers... ^F6, Layers... Shift-F5, Dashes... ^F5, Page size... ^F7, Simple setup, Tidy objects, Check boxes.
- Display: Scale view ^Y, Enlarge PageUp, Reduce PageDown, Full view Home [x], Constraint ^O, Corner-Corner (ticked), Centre-Corner, About origin, Show status F1, Show tools F2, Show rulers ^P, Show palette ^T, Auto scroll, Dithering.
- Create: Box ^F10, Ellipse ^F9, Polygon ^F11, Text Shift-F9, Bezier Shift-F10, Line F10, Arc ^Shift-A, 4-point ^Shift-B, Move F11, Closed Shift-F11, Finish Return, Delete.
- Select F6: All ^A [x], Clear ^Z, Delete ^X, Undelete Insert, Copy ^C, Order ^Shift-O, Group ^G, Ungroup ^U, Lock ^H, Unlock ^E, Untag.
- Edit F5: Move F11, Line F10, Bezier Shift-F10, Closed Shift-F11, Insert, Remove Delete, Segment, Snap point, Snap all, Straighten, Smooth, Horizontal, Vertical, Finish Return, Continue.
- Library Shift-F6: Store ^I, Retrieve Shift-F6, Show... ^W, Reset layer (ticked), Paste scale.
- Arrange: Rotate/Skew ^R, Flip L-R, Flip T-B, Scale/Transform ^S, Change layer ^L, Snap to grid ^Shift-G, Size/Position ^Shift-P, Align ^J, Distribute ^D, Space/Pack ^K.
- Text/Area: Text font... ^Shift-T, Text size ^Shift-S, Text colour ^Shift-C, Background, Layout ^Shift-K, Smart quotes, Reset quotes, Set as default, Apply default.
- Path/Mask: Line/Outline ^Shift-L, Fill/Overlay ^Shift-F, Line width ^Shift-W, Overlay width ^Shift-V, Line pattern, Cap/Join/Wind ^Shift-J, Set as default, Apply default.
- Special: Text to path, Explode text, Reset object, Bounding box... ^Shift-X, Replicate... Shift-F8, Radiate... ^F8, Skeleton... Shift-F7, Mask... F7, Interpolate F8, Reverse path, Merge paths, Split subpaths, Split to lines (the menu reached the screen's bottom edge; there may be more).

## C. Open
Every dialogue box; all submenus of the third level; editing points; fills and line styles; layers; library (the `Library` and `KeyStrip` files); text areas, fonts; replicate, radiate, skeleton, mask, interpolate; icon bar menu; closing a changed drawing; CSV, text, sprite and JPEG loading.
