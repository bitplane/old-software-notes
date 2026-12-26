# Menus and commands

Tested in the unregistered Windows 1.1.2 copy.

| Menu | Commands seen |
| --- | --- |
| File | New, Open, Save, Save As, Parameter Files, Print, Print Setup, Print to Bitmap, Parts List, Notes, Register, Exit |
| Edit | Undo, Redo, Cut, Copy, Paste, Delete, Tunnel, Select All, Import, Export, Turnout Designer, Structure Designer, Select Current Layer, Move To Current Layer |
| View | Redraw, Zoom In, Zoom Out, Tool Bar |
| Tools | Describe, Select, Straight, Curve, Circle, Turnout, Turntable, Parallel, Modify, Join, SplitTrack, Text, Draw, TableEdge, Note, Structure, Ruler |
| Options | Setup, Easements, Fonts, Grid, Sticky, Preferences, Colors |
| Macro | Record, Play Back |
| Window | Main, XTrkCad Map |
| Help | Contents, Search for Help on, How to Use Help, Demos, About |

Turnout Designer lists Regular Turnout, Curved Turnout, Wye Turnout, 3-way Turnout, Crossing, Single Slipswitch, Double Slipswitch, Right Crossover, Left Crossover, Double Crossover, Straight Section and Curved Section. Regular Turnout generated left and right definitions. The left was placed.

| Area | Tried |
| --- | --- |
| Track | Straight and curved flex track, joined and merely touching straights, split, turnout, turntable, Normal easements, Describe, selection |
| Draw | Line, box, circle, non-track arc, dark blue, width 3, Small text, rectangular structure with an extra sloping line |
| Layers | Current layer, move selected geometry to it, hide it, re-show it, reopen while hidden |
| Settings | English and Metric with coordinates unchanged on disk, N and HO layout scales, over-limit room, easement dialog |
| Files | Save As, reopen, import/export selection, load custom parameter library, bitmap print |
| Display | Map window, screen rulers and measured model coordinates from the rulers. The free ruler appears on screen and remains separate from the layout file |
| Unverified | Help use, printer output, keyboard macros, parts lists, grid snapping, custom fonts, 3D, hatching, persistent dimensions and editable elevations |

Circle track, Parallel, Tunnel and TableEdge were greyed out in the menu during inspection. A Draw Circle is an annotation, and was usable. The tool list displayed the same shortcut for Turntable and Note. The Turntable toolbar button was unambiguous. Attempts to attach a straight to the turntable with Join left the approach unattached. Typing in and closing File Notes crashed Wine.

The test confirms the 96 × 48 in room limit. The app displayed a Level 1 requirement for a width of 120 in while other settings were unchanged. Registration was untried.

## Guide expansion checks

The follow-up on hidden displays 801–803 used the original WinHelp compiled for this release, its matching demo scripts, the original distribution README and change logs, and the running editor. The program starts from a copy of the installed files and a private Wine prefix.

- Added turntable stalls in Modify, extended a straight with a new attached curve by right-dragging, disconnected an existing split joint with SplitTrack, and compared snapped endpoints against an identical pointer drag with snapping off.
- Loaded and placed supplied Peco and Kato compound pieces in original layouts. Made a three-way turnout, straight section and curved section in three designer dialogs, loaded the custom definitions, and joined the two sections to the centre branch by aligning their placements. Rotated the original Low shed during placement.
- Saved and reopened an empty positioned note. The marker appeared again. Text typed in its editor was absent, and a Parts List on a selected turnout plus two flex tracks left a blank viewer before a Wine fault. A layout-wide note from the supplied Cascade file leaked into a later save, even after New. The new drawings and selection checks used clean editing sessions with no supplied sample data.
- Opened both small and oversized VERSION 3 examples and the oversized VERSION 4 Cascade example in the unregistered copy. VERSION 12 showed the same rejection as in the earlier check.
- The vendor's public registration listed for its later 3.x distribution was rejected by Windows 1.1.2. Circle track, Parallel, Tunnel and TableEdge are covered from the bundled original Help and demos. No Level 1 native fixtures were made.

- Macro Record produced an original XTR file. Play Back opened it and returned to the previous canvas on leaving the replay. The Wine context Help pane was blank, Introduction faulted in its demo window and Print Setup reported no printers. The guide cites the bundled Help for those workflows.
