# Review notes: Drawing Board guide

## Tried in the running program (Wine 11)
Guide's first job followed as written (New from template, delete border, rectangle, dimension line, Zoom To Fit All, text, save, quit, restart, open): works. All Draw tools, Open, Save, Export (all six types), DXF import, sheets, layers, group, ungroup, rotate, Bring to Front, Send to Back, Bring Forward, Send Backward, Free Rotate, Flip Horizontal and Vertical, Font submenu (looked at), colours, line style and width, Undo window, Print Preview, settings dialogs (looked at), right-click menus, every View command except Select Objects by menu, every Window command, every Help item (Read Me and Getting Started in an earlier session). Ductsize: sample project, its plan, Save Copy as Template, copy and paste into Drawing Board.

## Catalog objects: not placeable here
- Wine: slow drag with `GrabPointer`=`N`, quick drag, double click, Enter, toolbar Copy then Edit > Paste / Ctrl+V: nothing. Right-click Copy is greyed in the supplied catalog.
- Windows 98 SE (QEMU): see `explored.md`. No run of 2011 or 2005 release. So no plan of our own with catalog objects, and nothing of the kind is in `testdata/`.

## Only from the help or the program's texts
Everything about placing and behaviour of rooms, walls, windows, doors, north arrow, floor, roof, skylight and ducts (property names were seen); right-click commands of those objects; Edit Object and point editing; Shift/Ctrl drawing and selecting keys; DXF guide options beyond units; Page Setup tiling; TaskBar, StatusBar, Toolbars; the Rhvac-to-Ductsize tutorial; catalog toolbar buttons; setting explanations; mouse wheel (Readme.doc).

## Not tried
Save Copy As Template from the stand-alone File menu, Print Setup, Customize Toolbars, Cut, Ctrl+drag, Ductsize's own reports and exports. Rhvac and Chvac are not installed.

## Seen only once
- Toolbar Paste worked (pasting from a Ductsize plan) where Ctrl+V a moment earlier showed nothing.
- Rotated group lost its text and dimension figure on screen.
- Pasted room background reported "Polygon", not "Room".

## For a reviewer
Best retry for catalog drag: real Windows XP or 7.
