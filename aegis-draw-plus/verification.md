# Verification

The floppy booted Workbench. The program launched from the copied
extraction on the private Data volume and identified itself as
Aegis DRAW Plus V2.01. The first test saved LINE, exited the emulator,
rebooted the Amiga, launched the application and reopened LINE.
The magenta segment appeared at the same two ruler positions.
A subsequent emulator restart was used to open all ten native drawings.
The fixture set includes an IFF image and an HP-GL plot for each drawing.

The group was exported as a standalone part and loaded with
**Project > Open > Parts** in a fresh emulator. It appeared in
**Parts In Stock** with the name CLIP. GROUPED and PLACED
use the same part definition. PLACED contains two instances.

The bitmap exporter took about twenty seconds to write a full
640 × 200 image in this setup. The menu may be visible during
redraw even while the drawing is busy. One early attempt to open
the bitmap save menu while MARKS was redrawing was ignored.
Waiting for redraw and repeating the command produced the file.
The HP-GL exporter likewise needed time to finish the trailer
on the larger drawings.

DRAW Plus can reopen the native drawing and standalone part.
Its Open menu does not offer IFF, plot or part-list import.
The fixture audit checks native object counts, names and part
references, then decodes all 800 compressed ILBM plane rows per
image and validates plot instructions. It also checks the text
of the grouped drawing's part inventory. FFmpeg independently
decoded the bitmaps.

~~~sh
python3 -B -I notes/tools/check-fixtures.py testdata
~~~

## Guide expansion

The menu inventory, About credits, format requesters and Fast Menu
were checked in Draw Plus 2.01 on an A500 in FS-UAE. The guide's
setup and file instructions use the running program and extracted
disk files. The contemporary packaging and user reports are identified
in the guide. The printed manual was unavailable.

The expanded drawing set adds EDITBASE, ARRAYED, NUMEDIT, SHEET,
ROWONE, COPYBOX, REFLECT, PARTFORM and CURVES. Each was reopened in
DRAW Plus and captured at 640 × 200. Each has an ILBM bitmap and HP
7475A fit export. EDITBASE also exported at 640 × 400 and through
three other plotter profiles. The audit decodes the extra ILBM plane
rows and checks the plot streams' syntax and terminators. It verifies
the B1 layer number, the native scale and bounds, the part transform,
the reflection and the smoothing flag.

TINT.hcol loaded through Open > Colors. SETBASE and SETGRID loaded
through Open > Settings. At the EDITBASE view's scale, Grid Size
showed 5 × 5 and 10 × 7 respectively. The screenshots show the loaded
palette and the restored Grid Size fields.

The 2.01 executable also rendered the bundled PlotTest drawing,
smeagle from the Draw Plus 2.0 archive, and one DRAW 2000 1.0 line.
Use the vertical scroll bar on the 2.0 example to bring the original
geometry into view. These are compatibility checks, with the native
fixture set containing workshop-created geometry.
