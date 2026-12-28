# CADTERNS: what a reviewer needs to know

Job try-cadterns, 28 December 2026. Stages: start, explore A+B (version 5), explore C+D (4.0G,
AutoSketch, formats), write. Detail per command is in `explored.md`, running it in `how-to.md`,
formats in `format.md` (reader: `tools/cadterns.py`), pictures in `pictures/`.

## State

- 5.0.34 Limited Version runs (Wine); 4.0G LV runs (Wine and Windows 3.1); the AutoSketch 2 demo
  runs in Windows 3.1 only. 4.0G full and v5 Lite/Pro need serials we don't have.
- **The LV wrote no sloper or DXF file of ours in any set-up**, so saving is not confirmed and the
  guide says the LV does not save. Opening works for `.ctn` (v5), tried with a file v5 itself left
  behind (below), and `.dxf` imports into the AutoSketch demo.

## Why there are no .ctn / .pat / .dxf test files

The LV refuses to print or save any measurements but the tutorial's sample sheath, and even for that
sample Save As writes no file. `.dxf` is a Pro feature. The AutoSketch demo refuses Save, Save As,
Export and Part Clip. So `../testdata/` holds what can be written: eight drawings of ours made in the
AutoSketch demo, each as a macro (`.MCR`), PostScript and HPGL, with a picture of each replayed
after a restart and of each printout.

The program's error handler leaves a copy of the current sloper in `CADCurSloper.ctn`. One such
file (tutorial sample sheath, not ours) is the specimen behind the `.ctn` layout. Forcing the error
to get files of our own would be a way round the LV limit: not done, and left out of the guide.
The write stage's check of the Group-pieces crash left another such scratch copy; one byte was read
from it for `format.md` (Precise ease = 0) and it was not kept or used otherwise.

## Tried (observed in the program)

All ten sloper types to preview; Definition and Measurements fields, limits, number entry, unit
switching, reset questions; v5 menus, Options (all settings), print dialog and printouts of the demo
sheath (tiling, test squares), Delete, Window menu, About; 4.0G start box, demo slides, tutorial,
menus, Configure, Open, Print Setup, Load Sloper into AutoSketch; AutoSketch demo tools menus,
layers, typed points, measure, full-size printing, macros, Import, View Slide; the crashes and
messages in the guide's error table that don't carry *(program text)*.

## Only from help, Read Me or program strings

- Lite and Pro behaviour (saving, `.dxf` beside `.ctn`, `.pat` conversion, serial upgrade), Grade.
- Sloper descriptions, ease figures in the garment descriptions, "points used" per sloper,
  measuring instructions, naming convention, hardware requirements, install notes of the help.
- Messages marked *(program text)*; "User Name must consist of 5 or more letters".
- AutoSketch editing keys and command steps (sketch.txt); AutoCAD and AutoSketch 5-7 support in 4.0G.
- 4.0G Load Template and Test Rectangle (greyed in the LV); five recent files.

## Not tried

- Anything on real Windows 95/XP or later; v5 is Wine only, so Wine-only faults can't be told from
  program faults (1 Demo Error 53, tutorial Error 70, Alt+letter).
- The upgrade box (nothing entered); v4 full installer past its serial question.
- `.pat`: no specimen, layout unknown. Men's `.ctn` layout: no specimen.
- Contents/Search of v5 help in a real Windows Help viewer.
- AutoSketch Part Insert, Print Preview options beyond Current Sheet, the Group/Stretch route of the
  dart lesson exactly as the slides give it (we used a window Rotate).
- Test printing from 4.0G's Print box.

## Seen only once: worth retrying

- 4.0G "may stop responding" after the tutorial returns from AutoSketch (stages 1 and 2 notes).
- 4.0G new seam width showing only in a later window.
- Test squares measuring true (one printout).
- v5 setup folder deleted on first run (the folder is gone and the installer logged it as its
  temporary folder; not repeated with a fresh install).
- v5 Custom screen colours showing only in windows opened afterwards.
- Save/Save As not greyed once for own measurements (first New after a restart, `w18`); what
  choosing them does there was not tried. The guide says "normally greyed".

## Retried by the write stage

Missing name in v5 Open (0-byte file, seen twice before), "Folder already exists" (confirmed), ease
list, Precise index, Group crash (and its in-program cure), greyed Display boxes (cause found),
inch entry, no-printer error. The 4.0G Save As hang had been seen three times and was not repeated.

## For the owner

- `info.json` says "saves: not checked": for the LV the answer is no.
- A personal name, "Paul Lowe", sits in the v5 executable's setup strings. Nothing says what part
  they had, so the guide names only the company.
