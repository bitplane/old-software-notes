# Review notes: ArchiCAD 6.0 R2 demo guide

## Tried in the running demo
Walkthrough from a fresh start (walls, window, door, zone with area in the stamp, rendering); units, scale; lists (all three); multiply,
resize, elevate, Find & Select; GDL object (typed, checked, 3D preview, save attempt); camera and fly-through Show; open DXF R12/R14,
DWG R12 (accepted) and R14, BMP; PlotMaker start, layout, Add Drawing up to the font prompt. From rounds 1-2 (explored.md): tools,
roofs, stories, layers, preferences, 3D/render/sun dialogs, edit commands, project save attempt.

## From menus, help or dialog texts only
Merge, Project Info, Load Libraries, Open Library Part, digitizer, plot and page setup; the Calculate definition commands; GDL commands
beyond ADDZ/ADDX/ADDY/DEL/BLOCK; PlotMaker's Edit, Tools, Options, Display, Window menus; placing a drawing in PlotMaker (from 5.0);
mesh; most of Tools menu (ordering, lock, magic wand, explode, fillet etc.); help menu contents.

## Not tried
Cut/Copy (grey), Paste, Clear, Mirror without copy, Click to Trim, Click Wall to Split, Trim to Roof, OpenGL rendering, More Sun,
cutting planes, sun study Show, Select Image Items, pre-set projections, 2dl/obj/GIF/TIFF/JPEG/EMF/WMF open, Merge, PlotMaker Plot.

## Seen only once, retry
- Project save dialog writes no file; library part save writes no file (checked for new files under drive C).
- DWG R14 offered "1.00 inches" while a DXF offered 1000.00 mm.
- "Files of type" sticking to the previous importer (cause inferred).
- Multiply spacing, Resize centre click, Find & Select count, fly-through playback.
- Worked example step 6 (roof) was not repeated after a fresh start; step 5's zone list area column was not read (the stamp was).
- DWG R14 drawing was only seen in the QuickViews preview.

## Proof round (third pass)
- Repeated by following the guide: units, scale, walls (rectangle), window, door, zone; zone list: column "Measured Area" 41.250.
- **Roof step NOT reproduced.** Roof tool, "to Story 1" = 3 worked; then multi-plane picked from the flyout (pick not confirmed by
  screenshot) and five corner clicks gave no PolyRoof Settings box and no roof in 3D. Cause unknown. The roof in the guide rests on round 2.
- b-r14.dwg (same bytes as testdata/import-r14.dwg) opened in the plan window; picture replaced. Unit box read 1.001 mm after typing.
- New after an import keeps the import's layers (seen once).
- **PlotMaker: placing a drawing on the sheet was not tried**; the sentence carried over from 5.0 is removed from the guide.
- The new dialog section of the guide is from the program's dialog texts only. Section-by-section comparison with the 5.0 guide
  was not completed (tool-call limit); settings of each tool were not rechecked.
