# Commands and observations

| Area | Observed |
| --- | --- |
| File | New, Open, Close, Save, Save As, Print, Print Preview, Print Setup and Exit. Saved and reopened native .2d. |
| Edit | Undo, Delete All, Move Forward and Go Backward. Undo removed the last line. Last Step showed the line and rectangle after reopening. |
| View | Toolbar, Status Bar, Color, Free Motion Grid, Centre, Refresh Screen, InvertX and InvertY. Tested colour selection and redraw. |
| Tools | Thirteen entries from Line through Filled Pie. Drew examples of each. |
| Lines | Single, Double, Triple, Centric Lines, End Connected Line, Measured Line and Parallel Line. Double and Triple were disabled in the observed menu state. Tested Single and Measured Line. |
| Fill Styles | Fourteen choices including solid, hatches and bitmap patterns. Tested Solid Fill and Diagonal Cross. |
| PenStyles | Five choices. Tested Solid Pen and Dash. |
| Options | Units, refresh commands for centric and end lines, Concentric Mode, Modify Options, Set Font and Knuckle Joint. Inspected the unit menu and ran Knuckle Joint. |
| Help | Tip of the Day and About. Used both. |
| Other toolbar controls | Grid sizes, text, history playback, zoom, worksheet copy, rubber and curve tools. Tested text, Bézier, sine-like curves and history step controls. |

Knuckle Joint prompted for a load and three stresses. Values of 10,
50, 30 and 80 in the fields produced an outline with red centre lines.
The check covered the ability to generate the drawing. Accuracy of
the engineering calculation was outside the test.

In 3.0 under Wine, the test text was visible on placement. The native
file retained its location and characters after save. The measured
line was visible in the reopened Last Step view, while the small
standalone text was absent in that view. A sample drawing showed
standalone lettering on reopen. The cause was unresolved.

No dedicated layers, reusable block workflow or 3D drawing tools
appeared in the menus inspected. Printing, bitmap transfer to another
Windows program, zoom scale changes and most alternate line modes
were outside the check.

## Guide follow-up

The expanded guide checks the 3.0 HTML manual and tips against the
running menu, dialogs, both toolbar rows and their tooltips. Double and
Triple were disabled. Screen Pixels appears in the static menu resource
and original help. The live Units menu offers the five other mappings.

After a fresh launch under Wine, Last Step rendered the standalone
text in `labels.2d` oversized and partly offscreen. The distance label
stayed readable. Selecting a new font after opening did not resize the
existing standalone text. Print and Print Preview could not proceed
without a configured printer. Copy to Clipboard advertised Windows
bitmap formats, but attempts to retrieve usable pixels via Wine failed.
The solid and red Fill Brush tests saved different brush colours while
displaying the unfilled interior under Wine.

Native files were reopened after restarting Thinking2D. The fixture
README lists the additional line modes, fill swatches, pen styles,
radial and concentric modifiers, threads, freehand, Fill Brush, Rubber,
capture and drag, joint generation, two reflections and a magnified
drawing. InvertX, InvertY and Zoom In changed persisted coordinates. A
right-drag pan and a change from High Metric to Low Metric preserved the
native bytes in separate Save As comparisons.
