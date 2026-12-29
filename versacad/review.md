# VersaCAD 5.3: review notes for guide.md

How the guide was made: explore stages tried the program, a writer wrote the guide from the notes and the program's own text (``, not kept here)
without running it, then two checking passes ran it against a fresh install. Details per command are in `explored.md`
(`[x]` / `[h]` / `[ ]` marks and the "Open" lines of each stage); how to drive it is in `how-to.md`.

## What was tried

**Explore stages**

- 2D: every Add, Modify, Construct command; most of Group, Hatch, Inquire; Dimension with all Setup items; all
  Switches and Units; Window, Filer, Library, iNput mouse and keyboard; Specs, Create spl (HPGL and PostScript),
  colour tables; macros; CPL line; DXF, IGES, TWGES round trips.
- 3D: the four solids, Modify, part of Group, Filer, Inquire Object, views, camera, viewports, hidden/shade, export;
  object editor points, surfaces, sweep, extrude, import, transfer, examine.
- BOM: load, match table edit, labour and description tables, count, report spec, generate.
- Setup: ENVIRO screens, translators and utilities from DOS, one plot-to-spool through VPROMPT.

**Check 1** (fresh unpack of the disks, DOSBox-X with only the guide's settings plus `autolock=true`)

- Install to the end, ENVIRO device keys, 800x600 recipe with the exact ENVIRO.CFG lines, display-list recipe.
- All 2D walk-throughs (first drawing, typed line, modify, dimension, hatch, symbol, scaled plot with and without a
  named spec, LaserWriter spool, DXF / IGES / TWGES export), Escape behaviour, Group Move Attached and Copy prompt,
  Library Overlay and restore, keypad `*`.
- Corrected: the install command (`a:install c:` from C:), installer questions, mouse capture, DOSBox-X key bindings,
  when Escape erases dimensions, the Dimension walk-through, Hatch Pick, keyboard cursor step.

**Check 2** (a copy of check 1's install; work in `~/work/versacad/chk3`, guide before it is
`guide.before3d.md` there)

- Followed key by key: first 3D model, wedge, plan to walls, surface of revolution, bill of materials, DXF export
  through the Translators menu.
- Also run: all translator menus (F-keys match), Output Utilities and Customization menus (F-keys match); `dlink /v`,
  `ilink /d`, `vlink /d`, 3D and shade `ilink`/`vlink`, `vlink /x`; the `/?` or usage text of conv3d, vplot, vspool,
  crunch, ilink, vlink, dlink; `crunch /u`; `txtdmp`; editor F7 (Render, cLip plane menus); 3D macro record and save;
  Inquire at 1" and 0.1; group number 9 refused; new table with an empty maximum; both download links (the
  VPROMPT.EXE file still has the SHA-256 given).
- Corrected in guide.md:
  - Walk-throughs were missing menu levels: Q after Filer > Save and before Display / Export; Q Q after Add >
    Surfaces (F there is Front face); Q Q after the object save; how to place a transferred object at (0,0,0); BOM
    Edit, Add, Escape and Q steps and the "done" answers.
  - Sweep asks an object name only when an object, not a surface, is current.
  - A damaged VPROMPT.EXE does not "do nothing": choosing a job hangs the machine (seen with a Translators job; the
    other two menus run the same file).
  - `loadfix -64` removed: `ilink /d` and `crunch /u` ran without it.
  - F9 in 3D is macro recording (`D` on the status line); 3D macros go to `V3D\CUSTOM`.
  - Untried items now marked *(menu)* or *(help)*.

## In the guide from help, menu or message files or batch files only

Marked *(help)* or *(menu)* in part; unmarked ones are flagged here.

- 2D keys: Ctrl-F1, Ctrl-F2, Ctrl-F6, Ctrl-F8, F10+key; Ctrl-F5 Home/Redraw/Full descriptions; snap Object "Next".
- Add: Multiline Pivot/Join/Lock; Spline end types, Detach, Stream, Channel, Erase; symbol Outline/Global/Cut; text
  Ctrl-Q; Bezier Line removed by sKetch.
- Modify: rotate Abs/Rel menu; "text, points, dimensions cannot be exploded".
- Construct: ellipses in Extend; fence Move/Rotate/Scale/Place (unmarked).
- Group: Build by Lines/Dimension sub-menus, symbol library/number prompt, Z coord; most of the Move Attached list of
  what stretches; Scale options; Explode "N keeps originals"; View Angle.
- Hatch: Unpick/`<`/`>`/Next; HATCH.CMD recipes (read from the file, never run); line styles from V2D.PAT.
- Dimension: Detach remark; the meaning of "with extensions". Inquire: Dimension items.
- Switches: Outline, Reverse. Filer: Pause; Window: 20-view history.
- Library: symbol Delete, dRive; iNput Plotter, Overlay sub-items, Alt menu.
- Output: Plotter and pRinter actually printing; Specs Maximum; Output Units changes; Display Original/Default/Find.
- CPL function list (from files and the binary).
- 3D scene: Snap Grid/Object, REF/ORG, Ctrl-F2; Group Move/Scale/Image/Properties/Undelete/Rotate, Build other than
  Box and eXhibit; Inquire Group; Switches Keyboard and Hide lines; iNput; Transfer place options; Export with
  several viewports.
- Editor: Autofill, Planar, face sides, Erase, completing Move/Rotate/Scale/Image, Group operations, Filer
  Merge/Delete/List/dRive (Crunch was used), Import Merge and Sides effect, Transfer Get, Examine Choose, snap menu,
  what Render and cLip plane do; the meaning of rAnge.
- BOM: Print, Sort Numeric, Find Same, Jump, `<` `>`, Report Printer codes, sect Info changes, spec Delete/List,
  report Print/Delete/dRive, Filer Delete, List Drawings/Libraries.
- Utilities: the questions asked by Output F2-F7 and Customization (program strings), the Translators questions other
  than DXF, vspool's port list, the vplot and vspool actions beyond their help.
- reinstal.bat; the device list (ENVIRO.CFG / IODOS.CFG titles); the ENVIRO reference's workfile limits and fields
  (seen on screen by the explore stage, not re-checked).

## Not tried at all

Digitizer or tablet; a real plotter, printer or serial port; hardware pan/zoom; 3D Relative input and dRive items;
Export Delete/List/Ext list; macros in BOM, executing a 3D macro; editor Detach and Handle; BOM with a large library;
screens other than 640x480 (installer choice, not run afterwards) and 800x600; `prelink` in check 2; printing a
report.

## Seen only once or unclear

- Spline: after Detach, two more points and Quit drew nothing (not in the guide).
- Hatch Partial: the side taken varied (guide says "unreliable").
- Ctrl-F5 > Full jumping to a tiny window; Ctrl-F5 Scroll.
- 3D Inquire at increment .01 gave no Volume answer.
- Transfer failing after delete + crunch in the editor (twice in one session), and once an empty scene.
- Viewport Remove refusing some viewports.
- DXF round trip changed rectangle colour and view.
- Line-and-circle Extend: how the click and the blinking piece combine.
- Ext list date columns blank (perhaps the 2026 clock); the guide only says "can show blank".

## What to retry, most important first

1. Hatch All on two objects making a hole, and the Partial advice (does Break/Explode avoid it?).
2. Snap: Grid with none set; Object Next; Equation. Symbol Outline with Switches > Outline.
3. The other 2D items check 1 did not reach: arc/circle/ellipse/spline/multiline options, Construct, Group
   Rotate/Scale/View, Window, Filer Merge/Save Group/Delete, Inquire, Properties, Switches, Units, macros/CPL.
4. Editor Move/Rotate/Scale/Image and Group operations to completion.
5. The install recipe and main-menu jobs on real DOS or another emulator (all checks were in DOSBox-X).

## Where the notes differ from the guide

- `explored.md` is a log: its `[x]/[h]/[ ]` lists are stale for some stages (follow the "results" sections), and it
  still says to use `loadfix` and leaves 3D F9 open.
- Status line place 7 is `C`/`L` (keypad cursor or pan), left "open" by one stage.
- Help says Dimension Chain/Baseline have Detach; no menu shows it. Help describes arc Radius as Three-pts only; both
  arc menus showed it.

## Test data

- Every file in `testdata/` is named in its README. Every drawing, scene and export has a picture except `REF1.LST`
  (no command reads a display list back). `MYREP.png` is the report text drawn by a script; the spool pictures are
  drawn from the files, as the README says.
- Check 2 added pictures of the BOM tables and spec (listed or loaded after a restart) and replaced `YELLOW.LUT` (the
  program's own colour table with one entry changed) with `OWNCOL.LUT`, all our own colours, saved by the program.
- Checked: no names, accounts or home paths in any file; no file is identical to one on the disks or in the install;
  the readers run with `python3 -I` on all `.2D`, `.2DL`, `.3D`, `.3DO` and `.SHD` files without errors.
- `SYMBOL*.2D` use symbols from the program's DEMOLIB inside our drawings (no library file is copied).
