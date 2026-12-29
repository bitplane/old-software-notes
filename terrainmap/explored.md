# TerrainMap 2.0 (shareware): what was explored

## For the writer
The guide is written (`../guide.md`); `review.md` says what was tried. Corrections to the checklist below, from the writing stage:
- Break Lines: the line shows after View > Fit without ticking anything; the window was only not redrawn.
- Save boxes add no extension and do not warn before overwriting; Close and Exit never ask.
- Heights of 0 are left out of MinZ only (0.001 and negative values are used). Levels below the next lowest height are missing.
- Imported contours: File > Save (TGC) keeps them and reloads visible; only CTO reloads blank.
- Contour To Grid, Smooth 5x5 / 15x15, all three Flaps, Voronoi on the hill, hidden line removal (grid), a colour change and ELEV5040.XYZ were completed.

## Checklist
`[x]` tried, `[ ]` open. Screenshot names are in `~/work/terrainmap/shots/` (not kept). Quotes are the status line or screen text.

### Start-up
- [x] "Shareware Legal Note": ACCEPT / REJECT (REJECT not tried). (a0)
- [x] "Getting Started...": four recipes (Triangulation Review, TINs-To-Contours, TINs-To-Grid, Display Manipulation). (a1) Its step 1 names 2520.xyz, which is not in the zip.
- [x] Scrolling advertising line at the top of each window; status bar right: "Shareware edition"; cursor X, Y (and Z over a TIN). Middle box shows a stray character until the mouse moves.

### File
- [x] New: empty window "Untitled". "Drafting Pad" once points are added. (a4, a6)
- [x] Open (TGC). (pictures/*_TGC)
- [x] Save: "Save As TGC File". (b10)
- [ ] Close
- [x] Close All: all windows and both toolbars go. (h0, h1)
- [x] Print: "Print Setup" (printer, paper, orientation). With a PostScript printer "Laser" on FILE:, OK closed it and nothing happened, no file (g2-g5). The save test saw "Print to File" but no file either; with no printer it asks to install one (see `../try.md`).
- [ ] Exit

### View (status text in quotes)
- [x] Fit "fit model to window size". (e5)
- [x] Move "press down left mouse button, drag and release": dragged, model followed. (e1)
- [x] Zoom In / Zoom Out "click left mouse button to zoom in/out": one click each. (e2, e3)
- [x] Zoom By Region: drag a box. (e4)
- [x] 2D View / 3D View. (a18, b1)
- [x] 3D Setting: dialog "3D Setting": RatioZ (20), Rotations X, Y, Z in degrees (0), "Hidden line removal". X -60, Y 30, RatioZ 1 gave an oblique view of the pyramid (a23). [ ] hidden line removal.
- [x] Display Setting: "Display Settings": colour squares and Show/Hide for Background, Triangles, Contours, Grids, Voronoi, Points, Contour Label, Shading, Point Label, Slope Map, Break Lines. Boxes are greyed until the thing exists. Point Label writes [x,y,z] at each point (a16); Contour Label writes the level on an index contour (c16). [ ] colours.
- [ ] Auto Redraw (ticked at start), Force Redraw.

### TIN
- [x] Load TIN. (pictures/*_TIN)
- [x] Save TIN.
- [x] XYZ To TIN: pick a .XYZ; triangles drawn at once, window takes the file's path as title. (a11)
- [x] TIN To Contour: "Input Elevation and IntervalZ" shows Min/Max X, Y, Z; StartZ (0), Interval (2; the last values stay). Contours replace the triangles on screen. Every 5th level from StartZ is red (index), others blue. HILL81 StartZ 100, Interval 5 then 10. (b4, b5, c12, c14)
- [x] TIN To Grid: "Grid Property": Cols, Rows (100 x 100), shows MaxWidth, MaxHeight, GridWidth, GridHeight. 5 x 5 gave cell 25. (b6-b8)
- [x] TIN To Voronoi: polygons in grey. (b9)

### Grid
- [x] Load Grid, Save Grid.
- [x] Grid To Contour: same dialog as TIN To Contour. (d3, d4)
- [x] Grid To TIN: two triangles per cell. (d5)
- [ ] Smooth: 3x3, 5x5, 7x7, 9x9, 11x11, 13x13, 15x15. Only 3x3 tried: on the 21 x 21 hill the top value went 159.116 -> 155.68, no dialog.
- [x] Flap: "Upper-Left as origin" reverses the order of the rows (GRID54 vs GRID54UL). [ ] "Upper-Right as origin", [ ] "Lower-Right as origin".

### Contour
- [x] Load Contour, Save Contour.
- [x] Contour To Grid: "Grid Property" dialog (opened on CONT3: MaxWidth 180, 100 x 100), then cancelled; [ ] result.
- [x] Contour To TIN: triangles through the contour corners. (d7)
- [x] Contour Setting: opens the same "Input Elevation and IntervalZ" dialog. [ ] effect of OK here.

### Analyses
- [x] Shaded-relief mapping: "Setup Light Sources": model Min/Max, light X, Y, Z (-200, -200, 350), brightness 300; "\"Add Source\" and \"Delete Current\" buttons are disabled for the shareware version." OK switched to a 3D view filled dark green (RatioZ 20, so only a slab showed). (c1, c5) [ ] with RatioZ 1.
- [x] Linear profile: "click left mouse button twice in diff locations"; red line, then "Profile" graph with Lo_Z, Hi_Z, P1/P2 X Y, RatioZ 20, Divisions 100; "\"Redraw\" and \"Export\" buttons are disabled". Curve runs off the graph at RatioZ 20. (c11)
- [x] Slope mapping analysis: six classes with Min/Max slope (0, .016667, .033333, .05, .066667, .083333, 1) and colours; "\"Draw Slope Map\" and \"Calculate Area\" buttons are disabled". (c9)
- [x] Area Calculator: "Surface Area Calculator", model and user bounding cube; "\"Calculate Area\" button is disabled". (c6)
- [x] Volume Calculator: same layout; "\"Calculate Volume\" button is disabled". (c7)

### Import (file dialog filter *.TXT except XYZ)
- [x] XYZ in ASCII (toolbar ImT): "Open As XYZ File" (*.XYZ); PYR150.XYZ gave the same TIN as TIN > XYZ To TIN. (imt, imt2)
- [x] Contours in ASCII: CONT3.TXT, three octagons drawn in red. (d6)
- [x] Grids in ASCII: GRID54.TXT, 5 x 4 grid drawn. (d1)
- [x] Breaklines in ASCII (needs a TIN): BRK1.TXT added its 3 points to the square's TIN (4 -> 7 points, 2 -> 8 triangles). Nothing shows until Break Lines is ticked in Display Settings; then a red line. (d11)

### Export
- [x] XYZ, Triangles, Contour, Grid, Voronoi in ASCII: all refused (save test; XYZ seen again, f0): "Shareware limitation" / "This function is not available for shareware version".

### Benchmarks
- [x] Add Point: "click mouse to add point"; each click adds a point and retriangulates. (a5-a7)
- [x] Waveform ("Math Waveform"), Hemisphere ("Math Sphere"), Spiral ("Math Spiral"): each opens a new window of triangles. (f1-f3)
- [x] Random 10,000 Triangles: window title "On this machine, 0.014 seconds is used to form 10,000 random triangles". (f4)
- [ ] 20,000, 40,000, 80,000 ("Traingles" in the menu), 1,000,000.
- [x] Benchmarks...: the author's figures (P5 120 MHz, NT 3.51: 10,000 in 1.442 s ... 80,000 in 14.491 s). (f5)

### Arrange
- [x] Cascade (f6). [x] Icons: nothing visible with no minimised window.

### Help
- [x] About...: "TerrainMap 2.0, October 1, 1996, Copyright (c) Yiping Song". (f8)
- [x] Shareware Note: the start-up legal note again. (g1)
- [x] You should know: "Legal Notice". (g0)
- [x] Getting Started...: as at start-up.

No keyboard shortcuts (no accelerator table) and no help file in the zip.
