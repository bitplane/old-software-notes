# Review notes: Vector 1.55 demo guide

## Tried in the running program (1.55, RISC OS 4.02)
- The guide's first drawing, steps 1-11, in a freshly started program: all worked (fill by swatch: a grey square was hit first, then red). Start-up by double-clicking !System and !Vector.
- Tools: straight, closed, curved, closed curved, arc, 4-point, rectangle, ellipse, polygon (3 sides only), text, select, edit, library, layer arrows (seen active). F3 refusal; quit warning.
- Boxes opened: Rulers, Layers (Add layer used), Dashes, Page size, Rotate/Skew, Scale, Size/Position, Align, Distribute, Space/Pack, Line, Fill, Line width, Caps/Joins, Replicate (static made with defaults), Radiate (made with defaults), Text font, size, layout, Palette, Interpolate (run), Mask (run), Choices (both pages), icon bar menu, library window and its menu, library placement.
- Selection with Select/Adjust/drag box, move, resize, copy, delete, undelete, group, ungroup, edit text, multi-line text.
- !VectDemo: icon menu, window, main menu, Edit menu. F3 from the first session.

## Only from the maker's files
Everything marked (maker). Menu entries described by name or from `Read`: Flip, Snap to grid, Edit entries, Order, Lock, Untag, Explode, Reset, Bounding box, Reverse, Split, Merge, Skeleton. Graphics-level slider and !4M Fonts of !VectDemo.

## Not tried
Skeleton; Merge paths; Text to path with an outline font (the font was chosen but the text looked unchanged: retry); palette click to colour an object (no change seen with nothing suitable selected); point drag in Edit mode on a non-rectangle; Tab line break in existing text (one try with the option off did nothing visible); Zoom box, constraint, drag setting, origin, insert move; polygon side count (Adjust on the tool while a path was open was refused); Simple setup, Tidy objects, Check boxes, Info, Options, Save defaults; Choices "Colours..." (nothing appeared); Library Store/Save/Export; Draw loading (first session only); CSV, text, sprite, JPEG loading; the Demo's InfoFiles (it has an extra one, `Overlays`, unread); KeyStrip lettering too small to read.

## Seen once
"Too many documents"; "'System Font' text cannot be converted to a path"; interpolate count (38 gave 36); resize of a rectangle by dragging its corner in Edit mode; mask with the top object as mask.

## To retry
Text to path, Merge paths, Skeleton, Draw load, Tab line break with Multi-line text ticked.

## Files
No saved drawings and so no reader (`format.md`); nothing to run it on. `testdata/README.md` describes import files only and is unchanged.
