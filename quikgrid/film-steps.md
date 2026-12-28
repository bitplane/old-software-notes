# Recording steps

Use [setup.md](setup.md) to stage the files and get the capture size. Each cue has matching lines in [script.txt](script.txt). The coordinates below are optional mouse targets on the rehearsed 1024 × 768 display. Use the menu names and field labels if the window manager put a dialog somewhere else.

## 01 · The clay pit · 0:00–0:30

Start on the preloaded 3D surface from `D:\terrain.qcf`. Walk the pointer from the left blue hollow to the right blue hollow, then up onto the lighter strip in the middle. Hold the terrain while the narrator gives the version, platform and year. Cut to a fresh empty QuikGrid window.

## 02 · Bring in the readings · 0:30–1:00

In **File → Input scattered data points → Input metric data points**, type `D:\pit.xyz` in **File name** and press **Enter**. Wait for the top-down grid to draw. The default grid in rehearsal used 19 X lines and 18 Y lines. Let that first picture settle before opening the next dialog.

## 03 · Set the grid and read the saddle · 1:00–2:00

1. Choose **Edit → Grid Line Coordinates**. Set **Start**, **Increment**, **End** to `0`, `5`, `160` for X and `0`, `5`, `100` for Y. To replace the contents of an edit box, press **Home**, then **Shift+End**, then type the new value. Click **Show # lines required for Start,Increment,End** to see 33 X and 21 Y. Hold the view on both counts, then click **OK**. The grid generates automatically. [Dialog reference](rehearsal/grid-coordinates.png)
2. Open **View → Edit all view options**. Keep **2d from above**, **Contour lines** and **Label contour lines** on. Clear **Axes**, select **No grid**, check **Data points** and set **Size of Text** to `175`. Click **OK**. Under **Edit → Title** enter `Clay pit - elevations in feet`. This leaves red survey crosses and the interpolated contour lines. [Survey view](rehearsal/02-survey-and-grid.png)
3. Right-click the central red cross near screen **(516, 413)**. Use the true map center and check the result in the dialog. The correct **Information for** box shows **Data Point 50**, **x 80**, **y 50**, **z 104**. Hold a close crop on `104` and then click **Cancel**. Use **z** for the reading. The lower text in the dialog gives a contour elevation. [Point reference](rehearsal/03-saddle.png)

## 04 · Turn up the surface · 2:00–2:44

1. Open **View → Edit all view options**. Select **3d surface** and **Coloured hidden surface grid**. Check **Include colour legend**, leave **Include gridlines on coloured grid** clear, and clear **Contour lines** and **Data points**. Click **OK**. Keep the pointer on the legend while the narrator explains the colors.
2. Under **Edit → Angle**, enter **Angle Above Grid** `48`, **Angle About Grid** `8`, and **Perspective Projection** `0`. Click **OK**. Under **Edit → Vertical Scale Factor**, enter `32` and click **OK**. The scale changes the relief in the picture. Give the hollows and the saddle a slow pass with the pointer. [3D view from the working take](rehearsal/terrain-from-points.png)

## 05 · Compare two water lines · 2:44–3:42

1. Choose **File → Process command file**, type `D:\levels.qcf` and press **Enter**. It switches to overhead, turns off the mesh, and adds the two named contours to the grid you just made. The labels are in feet. Let the redraw finish. [Comparison map](rehearsal/04-water-levels.png)
2. Trace the left blue loop, then the right blue loop. The text gaps are label space in each loop. Point to a `103` label as you name the elevation. At `105`, follow the brown outline through the narrow waist between the hollows and around the far side. The crossing is near screen **(516, 415)** between the brown edges. Point there when you say where to check the ground.
3. Keep the result at approximately 104 feet for this example. The checked source point is 104.00 feet. The computer estimates heights between point readings, and the contour pair shows the change between 103 and 105 feet.

## 06 · Save and come back · 3:42–4:27

1. Choose **File → Save the current grid → Save the grid in the QuikGrid format**. Type `D:\pit.qg`, press **Enter**, and capture the save. Close QuikGrid with **Alt+F4** and start a fresh process. Cut the relaunch out of the film.
2. In the fresh editor, choose **File → Input a grid → Load a QuikGrid grid from file**. Type `D:\pit.qg`, press **Enter**, and hold on the ordinary contours. The viewer starts with its default contour intervals. [Grid reopened in a fresh process](rehearsal/05-reopened-qg.png)
3. Run **File → Process command file** on `D:\levels.qcf` once. The two levels return. Finish with the pointer moving from the blue labels to the narrow waist of the brown outline. [Restored view](rehearsal/06-restored-levels.png)

Run the level file once per load. If several custom contour commands feature in a retake, start a fresh editor and use the saved grid as the input. That clears the previous custom labels.

## Finish the drawing files off camera

The filenames below are Windows paths under D: and appear on the host in the runtime `files/` directory. The rehearsal used the same 33 × 21 grid for all exports. Save each file used in the film, open it again for a picture, and identify the form of the data in the film test-data README.

| File | How to write it | How to check it |
| --- | --- | --- |
| `pit.qg` | Cue 06. | Reopen from **File → Input a grid** and apply the two-level command file for the comparison picture. |
| `pit.xyz`, `pit-points.xyz` | Use the supplied readings as `pit.xyz`. With the original survey still loaded, **File → Save data points to a file** writes `D:\pit-points.xyz`. | Both contain 99 readings. Reopen via **Input metric data points** and use **View → with data points**. |
| `pit-nodes.xyz` | **File → Save the current grid → Save the grid as x,y,z triplets**. | This is the interpolated array of 693 nodes. Read its triples, or open as metric point data for a new grid. |
| `levels.dxf` | On the clean two-level overhead map use **File → Export a DXF file** and enter `D:\levels.dxf`. Keep the default line and label options. | Read as geometry. It has separate `CONTOUR103` and `CONTOUR105` layers, with text. QuikGrid's DXF input is for scattered points. |
| `pit.grd` | **File → Save the current grid → Save the grid in the Surfer GRD format**. | Read as DSAA ASCII, 33 × 21 and 693 elevations. |
| `pit.ers` and `pit` | **File → Save the current grid → Save the grid in the ER Mapper format**. Enter `D:\pit.ers` and keep the extensionless raster alongside the header. | Open **File → Input a grid → Load an ER Mapper raster file** or decode the pair. The exact minimum becomes 0 in this export, so use the QG for the comparison on screen. |
| `pit.3df`, `pit.wrl` | Copy `inputs/mesh-exports.qcf` to D:. With `pit.qg` loaded, run **File → Process command file** on `D:\mesh-exports.qcf`. It switches to colored 3D, clears contours, sets vertical scale to zero, then writes DXF 3D faces and VRML 1.0. | Read DXF faces and a VRML 1.0 triangle mesh. The VRML output puts the minimum at zero. |

The workshop's `programs/quikgrid/new/notes/read_quikgrid.py` can decode the native grid and these raster, text and geometry formats for the export checks. Keep the native grid and the restored comparison screenshot. Keep `levels.qcf` with them so the exact contour selection can be reproduced.
