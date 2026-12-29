# DynaCADD 2.04 Amiga demo guide: what stands behind it

**Followed as written in a freshly started demo:** worked example 1, all steps (the text at step 6 was lost once when
the position was typed 3 s after Ctrl+Return; with 5 s it appeared; plate.PFL written). Worked example 2, steps 2-6
(open box, hidden lines removed). Step 1 (activating) was done in the fresh start for PLATE; for the second part the
scripted waits were too short and INIT3D was lost, so the second-part sequence was not re-checked end to end.
The plot of example 1 was not rendered; an earlier plot of a like sheet was.

**Tried on the demo:** see explored.md "Round 2 findings" and "Round 3".

**Only from the help (`[help]` in the guide):** F-keys, curves, hatching, figures, groups, pictures, macros, GCP
definition, most EDITVIEW words, layer commands beyond SELLAYER and LAYERON, INFORM reports, many TRIM / OFFSET /
MODIFY words, sweep's meaning, REVANG / REVNMESH, FACE. Zoom button words and File item descriptions come from the
Atari guide and are marked there or here as such; the File item texts other than Save Part and Quit were never opened.

**Not tried:** Save Part As, Save Default, Merge, Clear, Restore, Database Sort, Memory Status, Background Output;
export buttons other than DEF 3.0; SAVE in the Quit box; Preferences, Track/Grid/Axis, Color Palette, Paper Color;
UNDO; IMG and printer drivers other than ILBM072; FontEdit and MakePlot beyond starting; InstallHD; the 68881 build.

**Seen once, retry:** point file; printer ILBM output and its quarter turn; revolve; HIDEFACE on a revolved body
(not tried); fillet on meeting lines; Tutor3D views; DELETE BYALL leaving a box in 3D.

**Failed:** LINE TANPOINT, DIMLEADER, SWEEP (circle + upright line). CREATE POINTFILE (help's name) asked no file.

**Reader:** there is no native file to read (the demo saves nothing); hpgl2svg.py ran on testdata/sheet-plot.PFL.
