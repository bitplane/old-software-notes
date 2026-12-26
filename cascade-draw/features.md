# Cascade DRAW feature notes

Commands use two digits. The master options stay on the right, and the current command's choices appear on the left. The prompt at the top changes after each point. Esc flips between the settings and the work.

| Master command | What was seen |
| --- | --- |
| 27 Line | Multiple connected steps, four styles, Close, Solid fill and MoveToPnt. The latter leaves a gap and keeps the next segment connected to the hidden point. |
| 28 Rectangle | Two corners give a closed polyline. Solid fill changes its appearance and one object flag. The angle field is available. |
| 29 Arc | Three-point, start-centre-end, and start-end-radius entries are on the menu. The fixture uses start-centre-end with both directions. |
| 30 Circle | Centre and radius point worked. Three-point and concentric are also on the menu. |
| 31 Ellipse | Full and half shapes worked from major and minor picks. The native file keeps the line segments. |
| 32 Arrows | Free picks gave filled arrows. Other options on the menu apply the arrow to a line, change placement or reverse it. |
| 33 Points | Plus, cross, star and dot. Marks are small on a full sheet. |
| 34 Move, 35 Copy, 36 Delete | Options appear for an object or a rectangle. |
| 37 Rotate, 38 Scale, 39 Mirror | Options include rotation with repeat, separate X and Y scale, and axis selection for mirror. |
| 41 Group, 42 Unnest, 43 MoveOrigin | A picked line and circle formed a group. Unnest and origin controls are separate. |
| 51 Text | One line per placement. Size, step, angle, slant and font fields are on the menu. Font 0 worked both upright and turned. |
| 64 ATTR Edit, 65 LINE Edit | Menus for properties and line changes. |
| 88 Zoom, 89 Pan, 90 FullWindow, 99 Redraw | View commands. FullWindow fits the sheet. Redraw applies changes to level visibility. |
| 94 Save/Exit | Save, Pack, Name, Path, Exit, Exit to DOS and Delay Factor. Exit from a reopened sheet can ask for a second 16 even when opened only to look. |
| 97 PrintPlot | Standard and Rotated output, with four dot-matrix printer choices. No drawing format choices appeared. |
| 98 DrawDefs | Menu for drawing defaults. |

Each object can carry a level, pen, indexed colour and intensity. The tested palette has white, aqua, blue, green, magenta, red and yellow. The same single-line fixture was saved with changes to pen, intensity, colour or level. The layer visibility flag persisted through reopening. A change of pen from 1 to 4 left the displayed stroke width the same in the tested VGA screen.

The tested menus have no dedicated commands for dimensions, hatch-pattern selection, imported symbols, splines, or 3D. The supplied manual describes automatic dimensioning, hatching, plotting, DXF and symbol libraries as features of other products in the range. This copy handled a simple Solid fill and groups. The menu offered one native save operation.

## Practice

JIG is a clipped drill jig plate with three holes of different radii. The outline uses absolute and relative keyboard points and Close. The radii use polar picks from the centres. The first hole is larger, the chamfer is on the right, and the small label is above the outline's lower row of holes. This makes a flipped view easy to detect. See the [drawing and picture list](../testdata/README.md).

The line command continues from its latest point. Start it again when changing to a separate object. While in Text, a normal two-digit entry can become literal text. Put a caret after the command number. The prompt on the text screen is the easiest way to check which entry DRAW wants. The practice piece kept the small default label, which was hard to read at full-sheet zoom.

The menu pass reached all 26 master commands. A disposable line drawing was used for an editing pass. Move entered its Drag Object stage, and Copy added an object. The editing pass ended with a visibly turned and shortened line. The printer command was tried with the virtual port disabled, so physical or captured output remains unverified. The keyboard-driven graphics screen was unchanged by a host mouse click.
