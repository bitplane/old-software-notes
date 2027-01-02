# MaxonCAD 2.5 full release

The title box shows version 2.5, dated 30 April 1994. The menus are in German.
The executable on disk 1 ran under FS-UAE with the A1200 profile, Kickstart 3.1,
a Workbench hard disk and 8 MiB of fast memory. It reached the editor without
asking for a key or a dongle.

Both ADFs matched the copies in the checked ZIPs. Disk 1 contains the program,
fonts, symbol libraries and installer. Disk 2 contains sample drawings,
sheet frames and tablet drivers. Those are disk contents read on the host.
The bundled readme says disk 1 needs an already booted Workbench. The
first launch had both disks mounted. The save and restart trials used a
directory installation of disk 1 and a separate writable Work: volume.

Use the normal Workbench startup. In the test setup, the following assigns
point to the copied program directory and its resources.

```
Assign CAD: System:MaxonCAD
Assign CADFonts: CAD:CADFonts
Assign BIB: CAD:BIB
Assign NOR: CAD:NOR
CD CAD:
CAD:MaxonCAD
```

The test setup had an empty NOR drawer. The installer was read to check its
assigns. Its interactive workflow was not tested. Click **OK** in the title
box. If the Workbench screen opens a request to reset itself, dismiss that
request and bring the MaxonCAD screen to the front with the screen depth gadget.

## First drawing

- Hold the right mouse button for the menus. Choose **Zeichnung > Neue
  Zeichnung** and type a short name. The title of the new window also
  shows the active layer name.
- The first tool draws lines. Click the start and the end of each separate
  line. Watch the prompt at the right end of the coordinate fields.
  Coordinates are in millimetres with Y up.
- Choose **Zeichnung > Zeichnung speichern als**. Enter a volume or drawer in
  **Pfad**, press Return to show it, enter the file name under **Name**, then
  click **Speichern**. The format buttons are **MaxonCAD 2.0**, **MaxonCAD 1.x**
  and **DXF-Format**. **Alle Ebenen** saves all layers.
- The save requester starts with a relative drawer. A complete volume such
  as `Work:` makes the destination explicit. The native save also writes
  a Workbench `.info` icon. The drawing data are in the main file.
- **Zeichnung > Zeichnung laden** opens the load requester. Its path and name
  fields sit farther right than the fields in Save As. Use **Laden** to open
  the file. Use **Zeichnung > Statistik** to count what came in.

## Output and counts

With the pointer over a drawing, type `si` for **Statistik**. The
dialog counts visible and hidden objects. The two-line test had two
visible lines and zero objects of the other kinds.

The full release has active PostScript, IFF/TIFF, printer and plotter
dialogs under **Zeichnung > Zeichnung ausgeben**. The EPS button in the
PostScript dialog wrote a file when the output field named a place on
`Work:`. Set the output field before choosing the matching button.
The file contains vector strokes, and the default 1:1 scale preserved
the line lengths. The IFF/TIFF command instead makes a page-sized raster
at a selectable DPI.

## Exact points, layers and text

For an exact point, click the X field and enter a value, then do the
same in Y and press Return. The line-pair fixtures use typed points.
The mouse is quicker for a rough layout.

Create a layer with **Ebene > Neue Ebene**. Open **Ebene >
Ebenenaktivität** and click the new layer's name to make it active.
The drawing title then names that layer. The `layers` drawing has a
line on each layer and a short label on the second one.

To enter text, type `tl` over the drawing, click the starting point,
type the text and press Return to commit that line. Click the line
tool to continue drafting. Shortcut letters typed while text entry
is active can land in the text.

For a hatch by corners, type `sg`, click the vertices in order,
and click the first vertex again to close the boundary. Type `ss`
and click inside. Wait for the progress counter to finish before
saving.

## Symbols with a portable library reference

Use **Symbole > Neue Bibliothek** to name a library. Draw the symbol,
then type `sd`, pick its object, and click a fixed point. Name it in the
right-hand field and click **definieren**. **Symbole > Bibliothek
speichern** writes the library separately from the drawing.

To verify a portable reference, place the library in the program's
current drawer. In **Symbole > Bibliothek laden** clear the **Pfad**
field, press Return, and load the library by its filename. Type `sy`,
click the library and symbol names, then click the placement in the
drawing. The native drawing stores the library filename, the selected
symbol ID and the placement. Clearing the path kept the path field
empty in the saved drawing. Keep the library with the drawing or in
the program's current drawer when reopening.

**Plotter** can write a disk file. In **Plotterparameter**, replace
`SER:` in **Gerät** with a name such as `Work:plot.hpgl`. Keep the
default 0.025 mm resolution, accept the dialog, and choose **Plotten**.
The tested output was HP-GL. The plot settings also offer a lower-left
or centred origin and pen mapping by width or colour.
