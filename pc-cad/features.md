# PC-CAD 3.31 features

The original screening results follow. The expanded [guide](../guide.md) covers the later probes, and the [fixture index](../testdata/README.md#editing-and-dxf-import) records the resulting edits, polygon lettering, CP932 text and R12 DXF conversion.

## Used in the editor

- File and cell creation, close-and-save, close without changes, reopening, stream export and stream import.
- Exact signed decimal coordinates, temporary placement and commit. Screen dot toggle, full-cell fit, a window by two points and redraw.
- Independent numbered layers. A separate active layer sets where each shape is stored. Display styles and hatching are layer settings. Short layer names may leak bytes in the saved name table.
- Rectangles, closed areas, open paths, path width and endpoint extension. An ARC tool builds coordinates for both circular and elliptical arcs. The editor saves the resulting paths.
- Text with a short stored string, anchor, magnification and rotation. The black canvas shows an anchor mark at the placement point.
- Cell reference, reflected and rotated cell reference, array with independent row and column pitch, and nested references. The editor draws reflected and rotated geometry with its dependent cell kept separately.
- `LISTCELLS` opened the cell-name selector. Clicks on the 12 command boxes moved the DOS pointer, but opened no menu in this setup. `OPENFILE 0` returned to the file-name prompt here.
- Command macros. `RUN` can supply command and prompt lines from a DOS text file. See the original fixture macros in [tools](tools/).

## In the supplied command list

The list has 117 numbered entries. Some call optional macro files. The counts below follow the supplied groups. This is a reading of the command list.

| Numbers | Area | Commands or settings |
| --- | --- | --- |
| 1–14 | File and cell | Exit, new, open and close. Cell create, open, copy, rename, delete, restore, list, tree and copy between files. |
| 15–21 | View | Clear command area, fit, frame, zoom, repaint, centre and centring position. |
| 22–41 | Appearance | Visible, selectable and filled layers. Left and right hatches, fill spacing and tables, solid, dash, dot and two chain patterns. |
| 42–55 | Palette | Seven named bright colours and seven darker variants. |
| 56–78 | Display and coordinates | Reference and array display, base markers, depth and geometry filters, grid snap and dots, text base height, path corners, key assignments, layer names, marks, absolute and relative coordinates, point interrogation, line intersection and command list. |
| 79–108 | Draw and edit | Element type, width, endpoint extension, text string, target name, reflection, rotation, scale, array pitches, temporary geometry, clear/back/put/get, undo get, stretch, move, variation and copy, lettering as shapes, arc generation, insert, boolean joint, optimize, reverse, angle lock, commit into a named cell and change element type. |
| 109–117 | Print, macros and exchange | Print, run macro, symbols, GDSII in/out, DXF in, and three optional macro shortcuts. |

Bundled documentation describes a display depth of eleven levels for cell references, a 32-bit coordinate range, undefined physical units and a maximum of 200 temporary vertices. Deep nesting, Japanese strings and the limits were outside the verified cases. No dedicated dimension or 3D entity appeared in the command list. Stroke lettering, complex edits, boolean operations and printer output were outside the fixture work.
