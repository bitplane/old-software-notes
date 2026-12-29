# CoCreate ME10 11.00: explored, part 2 (parts, info/layers, dimensions, text, symbols, files, plot, macros, settings)

Second of two explorers (display 200, work folder `oc-try-cocreate-drafting-2`). Screen, geometry, editing, zoom, measure: see `explored.md`.
Everything typed on the command line (bottom right field). `[x]` tried to completion, `[ ]` open, "(help)" = from `locale\en\me_help\`, not tried.
Coordinates in mm. A point typed on an element picks that element. `END` finishes a command that repeats.
Screenshots are `shots2/*.png` in the work folder; a picture of each test drawing is in `testdata/`.

## For the writer
**Open, most useful first**
1. Save As: find another way if one is wanted in the guide (the command line `STORE` works; toolbar Save works for a drawing that already has a name).
2. Macros through the menus (File > Import/Export > Macro), the editor, `Edit Environment`, saving settings.
3. PRINT to a real printer (none in this setup); `File > Print...` not opened.
4. `UNSHARE_PART`, `REFLINE`, `CHANGE_DIM_*`, `TEXT SCREEN`/fonts, `CREATE_SUBPART`, `SYMBOL_PART`, show/hide part.
5. Help window (Help > Contents etc.) and About box not opened; the HTML in `locale\en\me_help\` reads fine as files.

**Traps**
- ME Symbols (surface, weld, geometric tolerance) is refused in evaluation mode: `'No license for ME Symbols'  Click OK to continue`.
- File > Save As: `*** SIGNAL RECEIVED: Segmentation violation`, no dialog; the program goes on.
- `STORE` without `MI` writes a compressed file, also under the name `.mi`. `STORE` needs `DEL_OLD` to overwrite (help; all our scripts used it).
- A wrong or unfinished command shows nothing lasting; end repeating commands with `END`.
- `UNITS INCHES` changes what you type and what is stored, not the dimension unit.
- After loading a sheet (`format.a4`) into an empty drawing, the top part takes its name and stays a symbol part even after `DELETE ALL`; a dimension drawn then did not appear (once). Restart for a clean top part.
- Test files: `testdata/README-2.md` (join with `README.md`).

## Parts and assemblies (side menu "Parts")
- [x] `INIT_PART "plate"`: new empty part under Top, made active; what you draw goes into it. `EDIT_PART TOP` goes back. `INIT_SUBPART "boss"`: empty part inside the active one.
- [x] `EDIT_PART "plate"` makes that part active. With several copies of the same name it took the newest one (the first in the tree). `END_PART` = `EDIT_PART PARENT` (help).
- [x] Seen from another part, a part's geometry is drawn magenta, dotted or thin; the active part's own is in its own colour.
- [x] `PARTS_LIST SCREEN` opens Notepad with `  1   plate` (count, name). After closing it with Alt+F4 ME10 took no more typing in this setup, until X server and program were restarted (once; use a file instead).
- [x] `PARTS_LIST DEL_OLD "C:\work\l.txt"`: `  2   plate`. `ALL` gave the same here; `COUNT_TREE` gave `1 Top / 1 boss / 1 plate` (one plate copy then).
- [x] `PARTS_LIST TREE DEL_OLD "file"`: indented tree, `[*] Top [~1][1:1]`, `plate [~2] [shared #1][1:1]`, `boss [~3] [shared in shared #2][1:1]`: name, part number, sharing group, part scale. `[*]` = active.
- [x] `SHARE_PART "plate"` then `END`: tree shows `[shared #1]`; its subpart `[shared in shared #2]`.
- [x] `MODIFY PARTS "plate" MOVE COPY 0,0 80,0` then `END`: second copy 80 to the right, sharing geometry. `GATHER COPY "plate" 0,0 80,0` (and with `PART`) did nothing when the part was already in the active part: GATHER only brings things from another part.
- [x] Shared copies: a line drawn while one copy is active appears in every copy. It lands relative to that copy's position.
- [x] `UNSHARE_PART "plate"`: tried twice (with END, with CONFIRM), the tree still said `[shared #1]`. Open: try picking a point on the part.
- [x] `RENAME_PART "lid"` (renames the active part): both copies renamed.
- [x] `SMASH_SUBPART PARTS "lid"` `END` `CONFIRM`: one copy dissolved, its lines and circle now belong to Top; its subpart `boss` moved up to Top, still shared.
- [x] `PART_DRW_SCALE "plate" 2` `END`: tree shows `[2:1]` on both copies and the subpart, geometry twice as big on screen. (After renaming, the old name did nothing.)
- [x] `DELETE ALL` `CONFIRM` in Top removes parts too.
- [x] `STORE MI "plate" DEL_OLD "file"` stores one part.
- [x] `LOAD "file"` into an empty Top replaces Top (part numbers are renumbered). `LOAD "file" 0,60` into a drawing with contents: added as a subpart, its reference point (lower left) at 0,60.
- [ ] (help) `CREATE_SUBPART "name" select` (part from existing elements), `CHANGE_PART_REF_PT point`, `SYMBOL_PART` (part that keeps its paper size), `SHOW_PART`/`HIDE_PART`, `PART_DRW_SCALE_REF CENTER|PART_ORIGIN|REF_PNT`, `PART_NUMBER_OFFSET`, `RESET_PART_NUMBER`, `PARTS_LIST_FORMAT STANDARD|ENHANCED|ANISOTROPIC` (default ANISOTROPIC).

## Layers and info texts (side menu "Infos")
- [x] A layer is only an info text `LAYER: n` on an element (help); new elements get `LAYER: 1` (defaults.m).
- [x] `CHANGE_CURRENT_INFO 'LAYER: 1' 'LAYER: 2'`: what is drawn from now on is on layer 2; change it back the same way.
- [x] `SHOW INFOS 'LAYER: 2' OFF` hid the layer-2 circle, `... ON` brings it back (testdata PLAY2).
- [x] `ADD_ELEM_INFO 'material steel' 30,0`: info text on the line picked; nothing to see on screen (PINFO).
- [ ] (help) `ADD_CURRENT_INFO`, `DELETE_CURRENT_INFO`, `CHANGE_ELEM_INFO old new select` (moves elements between layers), `DELETE_ELEM_INFO`, `LIST_GLOBAL_INFO`, `EDIT_ELEM_INFO`, namespaces (`INFO_NAMESPACE`), `SELECT ... INFOS 'string'`.

## Dimensions (side menu "Dimension"); each in testdata, picture there
Defaults seen: standard `COMPANY` (status bar), yellow, text 3.5 high, mm, angle two decimals.
- [x] `DIM_LINE HORIZONTAL 0,0 60,0 30,-12` (two vertices, text place): `60` (PDHOR). `DIM_LINE VERTICAL 60,0 60,40 75,20`: `40` (PDVER).
- [x] `DIM_DIAMETER 30,20 40,35` (point on circle, text place): `20`, no diameter sign (PDDIA). `DIM_RADIUS` same way: `R10` (PDRAD).
- [x] `DIM_ANGLE 20,0 20,15 35,12` (a point on each line, text place): `36.87°` (PDANG).
- [x] `DIM_ARC 30,0 0,30 30,30` (both arc ends): arc length `47.12` (PDARC).
- [x] `CHAMFER DIST_DIST 8 8 30,0 60,20` then `DIM_CHAMFER 56,4 72,-8`: `C8` (PDCHM).
- [x] `DIM_COORD HORIZONTAL 0,0 30,20 30,-12 60,0`: `30` `60` without arrows (PDCRD). `DIM_DATUM_LONG`, same points: stacked `30` and `60` from one side (PDDAT). `DIM_CHAIN`, same: `30` `30` end to end (PDCHN). The first pair of points must be on elements (vertex, centre); extra points follow the text place.
- [x] `ADD_DIM_TOLERANCE PLUS_MINUS 0.1 30,-12`: `60 ±0.1` (PDTOL). `ADD_DIM_PREFIX '2x ' 30,-12`: `2x 60` (PDPRE). Point = the dimension text.
- [ ] (help) `DIM_TOLERANCE LIMIT|UPPER_LOWER|PLUS_MINUS` (default for new ones), `DIM_PREFIX/POSTFIX/SUPERFIX/SUBFIX`, `ADD_DIM_POSTFIX`, `CHANGE_DIM_*` (arrow, colour, format, frame BOXED/BALLOONED, texts, location, orientation, vertex, offsets, units), `DIM_FORMAT`, `DIM_STAGGER`, `DIM_BROKEN`, `DIM_DATUM_SHORT/STEP`, `DIM_TAN`, `CURRENT_DIM_UNITS`, `CONVERT_DIM_UNITS`, `DIM_UPDATE`, standards ANSI/ISO/DIN/JIS (`ansi.m`, `din.m`, `jis.m` in the program folder).

## Text, leaders, reference lines (side menu "Text")
- [x] `TEXT "Plain drawing 123" 10,10`: one stroke-font line, lower left at the point, 3.5 mm (PTEXT1). `TEXT_SIZE 7` `END`: bigger (PTEXT2). `TEXT_ANGLE 30` `END` (PTEXT3).
- [x] `LEADER_LINE 8,0 25,15 45,15` `END` `END`: line with arrow at the last point, none at the first (PLEAD).
- [ ] (help) `TEXT SCREEN` (opens editor, several lines), `TEXT INPLACE`, `TEXT_FONT`, `TEXT_RATIO/SLANT/FILL/FRAME/LINESPACE/ADJUST`, `CHANGE_TEXT*`, `LEADER_ARROW type`, `REFLINE` (line from a text to a place).

## Files: load, store, import, export
- [x] `STORE MI ALL DEL_OLD "C:\work\a.mi"` plain; `STORE ALL ...` compressed; both load the same (28 pairs, pixel-identical after restart).
- [x] `STORE DXF|DWG|IGES|DWF|VRML ALL DEL_OLD "file"`: all write (PMIX.*). IGES also writes a `.log` next to it (holds the full path: don't pass it on).
- [x] `STORE_250|260|270 MI DEL_OLD "file"` `CONFIRM`: MI 2.50/2.60/2.70 text; the prompt warns "This irreversible command destroys datastructures unknown in target MI format. Click CONFIRM to continue" (text from the exe). Differences: `format-2.md`.
- [x] `LOAD` of plain, compressed, 2.50-2.70, DXF, DWG, IGES: all come back. DXF/DWG: dimension line runs through the number.
- [x] `BITMAP_TO_FILE BMP DEL_OLD "file"`: the whole screen; `TIFF` (default), `JPEG`, `PORT`, `BOX` (help).
- [x] `STORE MI "plate" DEL_OLD "file"`: one part.
- [x] Toolbar Save (disk icon) on a changed drawing that has a name: rewrote the file silently (the name was a compressed file from `STORE`). Unchanged drawing: same time stamp.
- [x] File menu seen: New..., Open... (Ctrl+O), Save (Ctrl+S), Save As..., Load File..., Store Part..., Import, Export, Print..., recent files, Close.
- [x] File > Save As: tried 4 times (twice by the save test: one segmentation violation, one hang; twice here: segmentation violation both times, once with Wine set to Windows XP for `ME10F.exe`). The signal comes before any dialog. Cause not found; Open's dialog works. Guess only: the Windows save dialog call with its filter list under Wine.
- [ ] Import: Macro, Font, Picture, HPGL; Export: Macro, Font, Bitmap (menu; from the save test).

## Plot
- [x] `PLOT_DESTINATION DEL_OLD "C:\work\a.plt"` then `PLOT ALL NORM_VIDEO`: HPGL/2 file (`IN;IM33,0 ... PU;SP1;`), PINCH.plt. `PLOT ALL` alone stayed at "Enter plot options or select elements to plot".
- [x] `BITMAP_TO_FILE`: see above.
- [ ] (help) On Windows `PLOT` goes to the Print Manager or the clipboard; an empty destination `''` sends to the printer. Options: offset point, rotation, `AS_DISPLAYED`, `ALL`/`CURRENT_WINDOW`/selection/`TWO_PTS`, `REVERSE_VIDEO`; `PLOT_SCALE`, `PLOT_CENTER`, `PLOT_TRANSFORMATION`; pens/resolution in the `plotdefs` file.

## Symbols, sheets, libraries
- [x] Side menu Symbols: `Create...`, `Edit`, `Spec Char...`. `Load_sym 'Tolerance'` gave `'No license for ME Symbols'`. Library files: `symbols\pool\surf_sym.sfs`, `weld_sym.wls`.
- [x] Sheets `format.a0` ... `a4`, `format.a` ... `e` in the program folder are compressed MI: `LOAD "C:\Program Files (x86)\CoCreate\ME10\format.a4"`. A4: two dashed borders 297 x 210 and 5 in; no title block (PFRAME).
- [ ] Spec Char..., Font Editor (Tools menu).

## Macros
- [x] A text file `DEFINE Box_mm` / `PARAMETER Width` / `PARAMETER Height` / `LINE RECTANGLE 0,0 (PNT_XY Width Height)` / `END` / `END_DEFINE`, read with `INPUT "C:\work\pbox.mac"`; then `Box_mm 30 20` draws it.
- [x] `SAVE_MACRO Box_mm DEL_OLD "file"` writes it back (PMACRO.mac). `ALL` = every macro (help).
- [x] Recording: `TRACE DEL_OLD "file"` ... `TRACE OFF` writes what was processed (`LINE TWO_PTS 0,0 5,5` / `END` / `TRACE`). The help says such files can rarely be read back with `INPUT` when macros or expressions were used.

## Settings, units, defaults
- [x] `UNITS INCHES` / `UNITS MM`: typed coordinates are then inches; dimension still `50.8` (change with `CURRENT_DIM_UNITS`, help).
- [x] `TEXT_SIZE`, `TEXT_ANGLE`: stay until changed.
- [x] Setup menu seen: Edit Environment, Show..., Viewport, Grid, Keys..., Splitting. Tools: Measure, Properties, Area Properties..., Font Editor, Calculator..., Customize.
- [ ] Files in the program folder read at start (not edited): `startup.m`, `defaults.m` (units, layer 1, standards), `customize.m`, `pd_defaults.m`, `passwords.m`; `ansi.m`, `din.m`, `jis.m`, `me10anno.m`; `me10.ini`. (help) `SAVE_ENVIRONMENT` saves settings.

## Modules and evaluation mode
- [x] Title bar ends `EVALUATION MODE`. Drawing, parts, dimensions, all STORE formats, PLOT to file and macros worked without a licence.
- [x] ME Symbols: `'No license for ME Symbols'`.
- [x] Modules > Design Data Mgmt: `'WMDT is not available'`. Modules > Dynamic Modeling: `'*** Cannot DDE connect to SolidDesigner'`. Modules > Annotation: opens a panel on the left (Drawing, Hide Geometry, Unhide Geometry, Show as Annotation, Store Annotation).
- [ ] From the program's own strings, never seen: `Evaluation version is expired`, `Evaluation version will be terminated`, `Drawing will be saved in '{1}'`, and Save, Store and Plot "not supported if evaluation version is expired". So some evaluation copies had a time limit; this install showed none on 29 December 2026.
- [ ] Help menu: Contents, CoCreate on the Web, Readme, Explore ME10, About ME10...
