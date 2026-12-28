# DeltaCad 2.4

The archive is dated August 1997. Its README describes 90-day shareware, with an authorization code to turn off registration reminders. The maker says DeltaCad has been discontinued. [DeltaCad website](https://www.deltacad.com/)

## Installation

Use a fresh, offline Wine 11 prefix on a hidden display. Remove the Wine `Z:` drive and check that the Windows user folders do not point at the host home directory.

Copy `SETUP.EXE` into the prefix. Set Wine to Windows 3.1 with `wine winecfg -v win31`. Run the installer and choose Continue. It installs to `C:\DELTACAD`. Close the folder window if it covers the completion prompt, then choose Restart Windows. Wine's default version reached the installer but gave a directory creation error. The Windows 3.1 setting let it copy the files.

Set Wine back to Windows 95 with `wine winecfg -v win95`, then run `DELTACAD.EXE` from its own directory. Press Enter at the registration reminder. The editor opens without an authorization code. The 90-day notice appeared at startup. Saving and reopening worked during this test.

## Save test

Start a blank sheet. In the Line tab choose the first tool and enter `0,0` and `2,1`. In Shapes choose the outline rectangle and enter `1.25,-0.5` and `4,-2`. Press Enter after each pair. The second pair for the rectangle is an offset. Its opposite corner is therefore at `5.25,-2.5`.

File → Save As writes a native `.DC` drawing or a text `.DXF` file. The third filter, Misc., is a wildcard. Choose DXF in the file-type list and confirm the extra prompt. The test DXF contains five LINE entities, one for the sloped line and four for the rectangle.

Both files reopened in fresh editor processes. The native file showed its name in the title bar. The DXF came in on a new sheet and showed the same line and box. The screenshot shows the reopened native file.

## What it does

Tested points, several kinds of line, rectangles, a triangle, circles, an arc, an ellipse, a spline, text, horizontal dimensions, layers, groups and a symbol library. The editor lays them out on a flat sheet. The guide covers the tested commands and the format notes describe the records found in our drawings.

The catalogue already has Windows 2D drafting programs such as CAD/DRAW and FastCAD. DeltaCad adds a separate native drawing and symbol format to document. It also counted a named group in a bill of materials and wrote that count to a text file. The native file retains objects such as a dimension that DXF breaks into simpler drawing entities.

File → Symbols also writes a `.SYM` symbol library from the clipboard. This is a separate command from Save As. Options → Extract Group Data writes a plain-text list, and the Ctrl+W print preview is listed in the File menu.

The collected set has 20 DC/DXF pairs. Each opened after an editor restart. The single-point sheet needed a view scale of 1 to see the point normally in both formats. The custom SYM was also reopened after restart, then copied and pasted onto a blank sheet.
