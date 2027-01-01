import os, sys
out = sys.argv[1]
fine = os.path.join(out, "fine")
pb, db, mb = "point-base", "drill-base", "marker-base"
# name, contents, pair, what differs
G = []
def group(title, rows): G.append((title, rows))
group("Points (height = the label beside the point)", [
 ("empty", "New project saved straight after the program started: 0 records (the file still carries 44 zero bytes)", "", ""),
 (pb, "one point X 60, Y 60, height 20", "empty", "one point"),
 ("point-x", "one point (120,60) h 20", pb, "X"),
 ("point-y", "one point (60,120) h 20", pb, "Y"),
 ("point-z", "(60,60) h 21", pb, "height"),
 ("point-z0", "(60,60) h 0", pb, "height 0"),
 ("point-z-decimal", "(60,60) h 20.5 (decimal box, through Edit Point)", pb, "fraction"),
 ("point-z-5000", "5000 typed; the program keeps 200 (Max Height)", pb, "clamped"),
 ("point-z-negative", "-5 typed with Min Height 0; the program keeps -1", pb, "below Min Height"),
 ("point-z-negative-min", "Min Height -100, then -5: kept as -5", "point-z-negative", "Min Height"),
 ("point-far", "(399,298) h 20, near the far corner", pb, "X, Y"),
 ("points-two", "(60,60) h 20, (120,60) h 40", pb, "a second point"),
 ("points-two-reversed", "the same two, (120,60) entered first", "points-two", "order"),
 ("point-moved", "the base point dragged to (120,120) with Move Point", pb, "moved"),
 ("point-edited", "the base point's height changed to 35 with Edit Point", pb, "height"),
 ("point-erased", "points-two with (120,60) erased", "points-two", "1 record left"),
 ("points-undo", "points-two after UNDO: the last point gone", "points-two", "1 record left"),
 ("points-all-erased", "the base point erased: 0 records, but its 44 bytes are still written", pb, "count 0"),
 ("many-100", "Max points 300; 100 points, rows of 20: X = 18, 36 ... 360; Y = 24, 52, 78, 106, 132; h = 10 + ((7k + 11j) mod 90), k = column, j = row, from 0. Rows in order. The header still has background-map's picture path (line 1 = 0: not used)", "", ""),
 ("many-200", "the same with 10 rows: Y = 24, 52, 78, 106, 132, 160, 186, 214, 240, 268", "many-100", "100 more points"),
])
group("Markers (no height; Z = 0)", [
 (mb, "marker at (60,60) with the name offered, `Marco #1`", "empty", "one marker"),
 ("marker-x", "marker at (120,60)", mb, "X"),
 ("marker-name", "marker (60,60) named `Station A`", mb, "name"),
 ("marker-name-long", "44 characters typed; the gadget keeps `ABCDEFGHIJKL` (12)", "marker-name", "longest name"),
 ("marker-name-empty", "name cleared", "marker-name", "empty name"),
 ("markers-two", "`A` (60,60), `B` (120,60)", mb, "two"),
 ("marker-erased", "markers-two with `A` erased", "markers-two", "1 left"),
 ("marker-moved", "marker-name dragged to (120,120)", "marker-name", "moved"),
 ("marker-then-point", "marker `A` (60,60), then point (120,60) h 20", "", ""),
 ("point-then-marker", "the same two, point entered first", "marker-then-point", "order"),
])
group("Drill holes (at (240,180) unless said)", [
 ("drill-nosample", "drill hole, name S-00, no sample", "empty", "one hole"),
 (db, "S-00, one sample: 150 cm, `Sand`", "drill-nosample", "a sample"),
 ("drill-depth", "sample at 250 cm", db, "depth"),
 ("drill-description", "sample `Clay`", db, "description"),
 ("drill-name", "hole named `BH-7`", db, "name"),
 ("drill-cota", "ground height (Cota) 12", db, "Cota"),
 ("drill-two-samples", "150 `Sand`, 300 `Clay`", db, "two samples"),
 ("drill-three-samples", "150 `Sand`, 300 `Clay`, 450 `Rock`", "drill-two-samples", "three"),
 ("drill-type", "sample type set to `Rocha` (rock) instead of `Solo`: **not stored**, only addresses differ", db, "type"),
 ("drill-weathering", "weathering W3 and fracturing F2 set: **not stored**", db, "W, F"),
 ("drills-two", "S-00 (240,180) 150 `Sand`, and S-01 (120,90) 200 `Peat`", db, "a second hole"),
])
group("Project settings (the base point, one setting changed in Settings > Project)", [
 ("set-surveyby", "Survey by `Surveyor`", pb, "header line 7"),
 ("set-comment", "Comment `Test comment`", pb, "line 8"),
 ("set-comment-long", "comment typed as `0123456789 a..z A..Z 0123456789` (73 characters, all kept)", "set-comment", "length"),
 ("set-begin-x", "Begin X 100", pb, "line 19"),
 ("set-begin-y", "Begin Y 50", pb, "line 21"),
 ("set-dist-x", "Dist. X 800", pb, "line 20"),
 ("set-dist-y", "Dist. Y 600", pb, "line 22"),
 ("set-cols", "Cols 20", pb, "line 15"),
 ("set-rows", "Rows 15", pb, "line 14"),
 ("set-max-height", "Max Height 500", pb, "line 17"),
 ("set-min-height", "Min Height -100", pb, "line 18"),
 ("set-max-points", "Taq.pts. 300", pb, "line 11"),
 ("set-scale", "Scale 1: 500", pb, "line 3"),
 ("set-scale-decimal", "Scale 1: 1.5", pb, "line 3"),
 ("set-units", "Units `Cmts` (one step from `Mts`)", pb, "line 9 = 2"),
 ("set-show", "Show: one step from `Heights`", pb, "line 10 = 2"),
 ("set-show-2", "Show: two steps", pb, "line 10 = 3"),
 ("empty-after-settings", "New after the settings above: defaults again, 0 records, the last loaded point's 44 bytes still written", "empty", "stale record"),
 ("colour-points-red", "Points set to red in Item Colours: **not stored**, byte-identical to point-base", pb, "nothing"),
])
group("Origin, scale, background picture", [
 ("begin-x-point", "set-begin-x (Begin X 100) plus a point clicked where the rulers read 160, 120: stored as (60,120)", "set-begin-x", "coordinates are relative to Begin"),
 ("begin-negative-point", "Begin X -100, Begin Y -50, point clicked at ruler (-40,10): stored (60,60)", pb, "negative origin"),
 ("scale-150-point", "Scale 1:150; the point where the rulers read about 42000, 9000 is stored (280,60), h 25", "set-scale", "stored values are before scaling"),
 ("background-map", "Import > Ilbm Map of our own 160x120 picture `scan.iff` at 50 dpi, then a point (60,60) h 20. Line 1 = -1, line 2 = the picture's path, line 3 = .0005", pb, "background picture"),
])
group("Everything at once", [
 ("everything", "Place `Test hill`, Survey by `Surveyor`, Comment `A bit of everything`, Taq.pts. 100, Max Height 160. Points (60,60) 20, (330,60) 40, (180,150) 150, (60,240) 30, (330,240) 20, (120,120) 75.5; markers `Station A` (150,60), `BM 1` (270,180); S-01 (240,120) ground 65.5, 150 `Sand`, 420 `Blue clay`; S-02 (120,210) ground 28.5, 200 `Rock`. (Cota was typed as 65 and 28: the decimal box still held the 5 of 75.5). `image` path left over from background-map, line 1 = 0", "", ""),
])
exported = sorted({f[:-4] for f in os.listdir(fine) if f.endswith(".bin")})
have = {f[:-4] for f in os.listdir(fine) if f.endswith(".Taq")}
listed = [r[0] for _, rows in G for r in rows]
assert set(listed) == have, (sorted(have - set(listed)), sorted(set(listed) - have))
pics = os.listdir(os.path.join(fine, "pictures"))
t = ["""# AGeo-CAD 0.78b: finer test drawings

AGeo-CAD is by João Pedro Falcão Ralha (1996-2000), an Amiga program that turns surveyed points into a terrain grid.
All files were made by us in version 0.78b (FS-UAE, A1200, Kickstart 3.1): points placed by clicking at known map
positions, heights, names and settings typed, then Project > Save. Positions are map metres with Y running downwards,
heights in metres. `scan.iff` is our own picture, used by `background-map`.

The scripts that drove the program are in ../../notes/tools/data/. Each `.Taq` was loaded again after a restart of the program; `pictures/NAME.png` is the screen then (the title bar
names the file). `pictures/NAME-log.png` (and `-log-b`) is a drill hole's log, opened after reloading with Edit Point.
The map shows only positions, heights and marker names, so files that differ in something else (settings, drill
samples) look the same. The ruler and label lettering is a stand-in font (the program wants MagicWB's XEN).

""" % ()]
for title, rows in G:
    t.append(f"## {title}\n\n| File (`.Taq`) | What is in it | Pair of | Differs in | Pictures | Reopened |\n|---|---|---|---|---|---|\n")
    for n, what, pair, diff in rows:
        p = [f"[map](pictures/{n}.png)"] if f"{n}.png" in pics else []
        p += [f"[log](pictures/{f})" for f in sorted(pics) if f in (f"{n}-log.png", f"{n}-log-b.png")]
        t.append(f"| `{n}` | {what} | {pair} | {diff} | {' '.join(p)} | {'yes' if p else 'no'} |\n")
    t.append("\n")
t.append("""## Exports

After Operations > Interpolation, Project > Export of these drawings gives `NAME.bin` (Binary Array: Rows x Cols
32-bit big-endian), `NAME.asc` (Ascii Array, faulty: see ../../notes/format.md) and `NAME.iff` (Colour Ilbm, one pixel
per cell): """ + ", ".join(f"`{n}`" for n in exported) + """. Grids are 40 x 30 except `set-cols` (20 x 30) and
`set-rows` (40 x 15). In some (`point-base`, `point-z-negative-min`, `set-cols`) the first four cells of row 0 hold nonsense. The exports were not loaded back into the program (its imports do not read them faithfully).

## What is not here

- **Lines, groups (Add Element), layers:** 0.78b draws no lines and saves no groups (../seven-points.Taq). Choosing
  Add Element right after New and drill holes ended the program twice ("Uninitialized Window").
- **Text objects, circles, arcs, dimensions, colours, line styles:** the program has none of these in its files.
- **Not stored in the `.Taq`,** each saved and byte-identical to `point-base` (so only `colour-points-red` is kept):
  Item Colours (also the AutoCAD set), zoom 200 %, the screen grid switched off, Grid Div. 40.
- **Accented names:** the keys could not be typed in this set-up.
- **Vista DEM export** ends the program; **Gray Ilbm, Save as GDEM / GDSM** answer "Not Implemented yet".
- Begin or Dist values beyond a few thousand: the Dist. fields did not take 60000, so no coordinate reaches the
  16.16 limit of 32767.
""")
open(os.path.join(fine, "README.md"), "w").write("".join(t))
print("rows", len(listed), "exports", len(exported), "pictures", len(pics))
