# MINOS for Windows 2.2: raw notes

By Régis Le Boité, 1989 to 1998, 32-bit Windows, in English or French. A solid modeller. Run under Wine 11 on a hidden 1152x864 screen, without a Wine desktop. Everything here was seen in the program unless it is marked *(read)* or *(not tried)*. Positions are pixels of that screen, with the window at its largest.

## Terms

- The maker's archived pages say "Full freeware" and "Because it's FREE!" *(read)*. Each VRML file it writes says "MINOS is a freeware package".
- The package has no licence text. Its About box says "All rights reserved".
- No key, no time limit, nothing switched off that we noticed. Nothing was changed in the program, and it wasn't taken apart.

`mfw22.zip`, sha256 `5198b2378b0de958adf4e327cff561eb2d5571c93a42c9cdaeeb73a7f024706d`. From DiscMaster item 12772, `11000.zip/AOLDLs/WIN_ CAD & Tech Drawing/MINOS_ V2.2 Solid Modeling CAD/mfw22.zip`. The Wayback Machine has it too, as `perso.wanadoo.fr:80/rleboite/binaries/mfw22.zip` (20051124045907), and a manual at `.../binaries/manual.doc` (20050319092624). Version 2.0 is there as well, `mfw20.zip`, sha256 `e9d7a7bebad2cf4fbd60a349122af359cd92f69afeb52777bd92eee37a07fc11`. We didn't use it.

## Running it

- Start it in its own folder, or it doesn't find its menus.
- It has no menu bar. The icons on the left are the menu, and the logo at 75,28 goes back to the main one.
- It comes with an installer, which works in Wine.
- No Wine desktop, just a plain window manager. Make the window as large as it goes, so that the bar at the bottom shows.
- It writes the date of saving into each file. `clock.c` sets the clock back to 1 June 1999.
- Settings are in the registry under `Software\Minos`: language, tolerance 0.001, unit 1.0, folders, list of libraries, 32 pieces to a circle.

`tools/make NAME WORDS` starts it empty, does the words, and saves everything as NAME.ids. `tools/m` lists the words. `tools/sets/` has the words for each test drawing. In them, `T:` is a click in the large top view, `N:` in the front view, `A:`, `B:` and `C:` in the four small ones, all in the drawing's own units.

## How a command goes

1. Click icons until the command's own box opens at the top left, or type `-` and its code of four letters, then Return.
2. The box has a line for each thing it wants. The white line is the current one. Click a line to go back to it, or to change a setting such as SOLID to SURFACE.
3. Answer: click an object, or type.
4. Return is OK. If a line takes several objects, the first Return ends the picking and the second is OK.
5. The box stays open for the next one. Escape closes it.

**A point** can be typed: `n`, then `X10,Y20,Z0` and Return, then the next one, and an empty Return at the end. `DX`, `DY`, `DZ` count from the last point. The bar at the bottom has buttons for ends, middles, centres and crossings *(read in their tips)*.

Traps:

- If the first line of a box is a number, Escape doesn't close it. Press Return on the empty line first.
- Typed letters outside a box are commands too. A list of coordinates that went to a box that wasn't open emptied our drawing.
- `n` is typed once for a row of points. A second one gives "Syntax error".
- The top view has x going down and y to the right.
- There is no undo that we found. RECO gives a list of the deleted objects, to bring one back.

## The codes

| Menu | Codes |
|---|---|
| Files | SAVE, REST (open), NET (the globe, not tried), IGES with `>IGS` (out) and `IGS>` (in), BYE |
| Lines | POLY polyline, SHAP closed shape, RECT rectangle, SEG2 endless line, HAP polyline to shape, HOLE face with holes, STR several lines as one, CONT contour, LIMI, REVR other direction |
| Curves | CDES by control points, CPAS through points, LIMC part of a curve |
| Circles and arcs | CTR centre and radius, CIR2, CIR3 through points, ARC3 through points, FILT rounding, and kinds that touch other lines |
| Solids | BOX, CCYL round bar, CONE, CYL pull an outline, REVO turn, RULE between lines, PIPE along a path, EVVO, CUT, FUSE join, COMM common part |
| Patches | PATD from rows of points, LIMP, POLD to flat faces, PAST faces to a solid, MESH triangles |
| Tree | BEGT, DGRF, REPL, GDEL, CPUT, DBRP, ENDG |
| Measuring | COOR, DIST, ANGL, AREA, PERI, GRAV, VOLU, RAD, ANAL |
| Copies | MOVE, ROTA, SYM mirror, SCAL, DPLA, SAME, COMB |
| Sets of parts | ASSY make, OASS open, CASS close, DROP take apart |
| Showing | DISP, DALL all, ERA hide, DEST destroy, RECO, NAME |
| Views | TOP, FRON, LEFT, RIGH, BOT, DOS (back), AXO, PERS, 2D, MU4 four at once, DSPM settings |
| Pictures | SHAD, LAMP, VRML |
| Libraries | CRED make, CNLB choose, STOR, RETR copy, XRET link, UNLK copy from link, LSLB list, PKLB pack |
| Drafting | TEXT, HTCH, DSGN flat drawing from a solid, PLOT |

"BRANCH NOT FOUND" means that the maker hasn't written that part yet *(read)*. We got it from FILT with a polyline, LIMP with a patch, REPL with a round bar for a box, AREA with a shape and GRAV with a cut solid.

## Working with it

- **An outline is hidden once it is used**, and so is a tool after a cut. DALL and opening the file bring them back, and then a click often takes the outline instead of the solid. In the corner view, click an edge that the solid doesn't share with it. The box shows what you got: `$SHAP_2` or `$CUT_2`.
- So don't use DALL while working. To use a tool in two cuts, draw it twice.
- Messages: "Result is correct" after a cut that worked.
- Saving under a name that is there already asks first. A script that doesn't answer has not saved.
- Click the save box's line to ALL. Otherwise only one object is saved.
- Opening adds to what is there, with its views too. We found no command that empties the drawing, so leave and start again.

## Does our reader see the same?

`tools/minos.py -p` draws each file as the program shows it after opening, and `tools/match.py` compares the two pictures. See `drawings/list.md` for the outcome.

## IGES and VRML

IGES out, by kind of object:

| Object | IGES entities |
|---|---|
| Open line | 106, form 12 |
| Shape | 110 for each side, 102, 108 |
| Circle, arc | 124, 100 |
| Curve | 126, weights 1 |
| Box, and whatever POLD made flat | the entities of a shape for each face, 402 |
| Pulled, turned, cut and other solids, one patch | nothing: a file of 411 bytes with an empty body |
| Text, surface of several patches | can't be picked |

The setting for solids, PRIMITIVES, CSG or POLYEDRON, made no difference to that.

The corners in IGES and VRML are the same as in the `.IDS` file, to the last digit shown. `tools/compare.py` checks it.

IGES in: lines, shapes, circles, arcs and curves come back as they were. A solid comes back as a set of loose faces.

VRML 2.0: one `IndexedFaceSet` for each object, grey, all triangles. A patch gets 8 x 8 squares, cut in two.

## Pictures

In `pictures/`: the four views of the start with a cut solid, the settings, the tree of steps, and both practice pieces as lines and shaded.
