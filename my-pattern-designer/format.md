# My Pattern Designer 1.05 file formats

Reader: `python3 -I tools/mpdread.py FILE...` (`--all` shows zero fields, `--lines` every printed segment).
"Source" = read from the program's own HTML/JavaScript pages; "seen" = in files we made; "inferred" = not proven.

## .mea: measurement set (seen + source)
Plain 8-bit text, CRLF. One line `Records=` + fields joined by `:`, ending in a run of colons (`:0::`; source adds a
colon per field when it rewrites, so the count of trailing colons can vary). 114 fields.

- Field 0: set name. Save replaces it with the file name chosen in the Windows dialog.
- Fields 1-62: measurements, **always inches** (cm display writes identical bytes), as JavaScript numbers
  (`18.318749999999998`). Field 28 is the body type flag. Girths are split front/back (bust 37 = fields 15 + 16).
- Field 63: date, `January 15 of 2007`.
- Fields 64-113: what was typed or adjusted, 0 = not entered (68/69 top/bottom size index, 70 size standard, 71 size
  chart, 74/76 waist/hip entered, -1 for bra band/cup = N/A, ...).

Full index-to-name table: the `MEA` list at the top of `tools/mpdread.py` (source: CatSizeChart.htm comment "UserMeas
Table", Catalog.htm `updateMeasurements()`, `NUM_USER_MEAS = 63`).

Seen: changing only Shoulder to Wrist changes fields 0, 26, 34 and 84. Changing only Bust changes 30 fields.

**Several records in one file.** Size > Import Measurements (meant for Livingsoft's Dress Shop) splits its input on
`,` and, for each record, appends every field again to the record before saving (source: `ImportMeasurements()`).
With no Dress Shop installed it read the current set and left that file holding the record twice, joined directly:
`...:0:Test Set A:6:...` (seen). The reader splits on a repeated name + date.

## MPDMeasurements.mea and MPDSettings.txt (seen), on the Windows desktop
`MPDMeasurements.mea`: the current set, lines `UserLogin=`, `UserPassword=`, `Records=`.
`MPDSettings.txt`: CRLF `key=value`: `UserLogin`, `UserPassword`, `Root` (Dress Shop folder), `Date`, `version`, `DPI`
(96/120), `metric` (1 = inches, 2.54 = cm), `Decimal` (1 = decimals, inferred), `internet`, `LeftRight`, `darkSeams`,
`noSeamAllowances`, `printByCols`, `BWFlag`, `Grid`, `Sloper`, `SloperType`, `refLines`, `plotterPrint`, `longNames`,
`compChart`, `Demo` (intro demo counter). Values 0/1 (-1 = never set).

## .pat: saved pattern (source and shipped samples only; inferred, we could not make one)
The demo greys Load, Import and Save Pattern. 95 samples are installed in `MPD\mypatterns\` (5 in
`Fit Test Garments\`). One line `Pattern=` + about 395 `:`-separated fields, e.g. `Pattern=sloper:0.625:0:1:...`.
A .pat holds design choices (class, seam, lengths, widths, eases, option indexes, pictures), no coordinates: the
program redrafts the pieces from it and the current measurement set. Index to name (the `PAT` table in the reader)
comes from the `pRec[]` assignments in CatMain.htm; it has not been checked by changing a setting and saving.
Field 0 is `standard`, `pro`, `sloper` or `%name`; field 1 the seam allowance in inches.
Also installed, not examined: `MPDAlias.txt` (`jeans=1325x2M08V04...`) and `myfabrics\`.

## Printed PostScript (seen): the only vector output
Windows 98 PSCRIPT.DRV 4.0, DSC comments, `%%Title: MPD`, no `%%For`. Units are 600 dpi printer pixels, origin top
left, y down; `/mysetup [0.12 0 0 -0.12 15 769]` maps to points.

- Line: `x y N M dx dy - [w Lw 1 Lc 1 Lj solid] r g b sco K` (`N` newpath, `M` moveto, `-` rlineto, `K` stroke).
  Width and colour stay in force until changed. Curves of the pattern arrive as short straight segments.
- Coordinates are 16 bit: grid and page lines running to 36000 appear as -29536; add 65536.
- Text: `r g b sco F0_95 Ji x y M -1.000 0 (string)A`, Courier; `\251` = (c).
- **Pattern inches = device units / 600 / print scale** (25% print: 150 units = 1 inch; checked against the caption
  "Total fabric width = 12", height = 29"").
- Captions carry garment, piece, set name, fabric size, neckline, scale, program build and date/time. Sleeves add cap
  height and width, ease, armhole and cap lengths. Multi-page prints add registration circles and `Page A1`.
- Each line is a separate stroke: there are no pieces or layers in the file; group by colour and position.
- The Fabric Layout tool's print is a bitmap (`imagemask`). The Wizard's Print is Internet Explorer printing the page.

Reader limits: ignores clipping, fills and bitmaps.
