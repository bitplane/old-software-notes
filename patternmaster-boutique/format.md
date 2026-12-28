# PatternMaster Boutique 2.2 Demo: the design sheet DXF

From the sheets in `../testdata/` (tops, dresses, jumpsuits, sheaths, pants, skirts). Accessories
write no sheet (the program closes; see explored.md, M).
Reader: `tools/pmdxf.py` (standard library only):

    python3 -I pmdxf.py FILE.dxf                 version, layers, blocks, text lines
    python3 -I pmdxf.py FILE.dxf --svg OUT.svg   draw it
    python3 -I pmdxf.py A.dxf B.dxf --diff       settings and blocks that differ

`Sheet(path).settings()` gives the text lines as a dict, `.segments()` all geometry as polylines.

## The file

- ASCII DXF, `$ACADVER` `AC1009` (R11/R12), CR LF line ends. About 30 to 85 KB.
- Written as `DesignFile.dxf` in the program folder when "Print Design Sheet" is opened;
  overwritten each time. Written by the CAD control (`CADEngine.ocx`, `SaveDXF`).
- HEADER: a full R12 set. `$EXTMIN` / `$EXTMAX` were the same in the 13 top-garment files checked
  (-0.93969262,-0.98480775 to 13.0,12.98480775), so they do not describe the content.
  `$PLIMMAX` 12,9. `$HANDSEED` varies with the number of entities.
- TABLES: VPORT `*ACTIVE`; LTYPE `CONTINUOUS`, `CONTINUOUS2`, `DASHED`; LAYER `0` and `1`
  (both colour 12, continuous); STYLE `STANDARD`, `ANOTHERSTYLE`; APPID `ACAD`, `WILDGINGER`.
- Units: inches by all appearances (the sleeve, pocket and dart settings are inches), but the
  sketch is a picture at its own small scale (about 1.8 wide for the body), not full size.

## BLOCKS and ENTITIES

ENTITIES holds only INSERTs (the sketch) and TEXT (the settings). Each INSERT is at 0,0, scale 1,
no rotation: the blocks are already in place. Left and right are drawn inside the block (sleeve and
cuff blocks are inserted twice each).

Block names are the program's symbol names (from `Drawings\*Symbols.vcd`, Visual CADD drawings),
upper case in code 2, mixed case in code 3:

| Block | Entities | Present when |
|---|---|---|
| BLOUSE | LINE, POLYLINE, ARC | Blouses body |
| JACKET + SKIRT1 | LINE, POLYLINE / ARC, LINE | Coats and Jackets (body above and below the waist) |
| NECKSNG1 / NECKSNG2 | ARC, LINE, CIRCLE | single breasted front with Jewel / V-Neck (includes the buttons) |
| NECKDBL1 | | double breasted, Jewel |
| COLLARSNG1 | | straight collar, single breasted (replaces NECKSNG1) |
| DART1 / DART2 | ARC | Side/Waist / French darts |
| YOKE1 | | square yoke |
| FULL4, NOCUFF4, BARREL4 | POLYLINE, ARC, LINE, CIRCLE | full sleeve (bracelet), no cuff, barrel cuff |
| POCKET1 | LINE | upper patch pocket |

Entity types seen: LINE, POLYLINE (flag 66, VERTEX..SEQEND, no bulges), ARC, CIRCLE, INSERT, TEXT.
Geometry is colour 13 (code 62); INSERTs and TEXT colour 0. Block entities sit on layer 0 (body) or
layer 1 (neck, darts and the other details).

## Extended data

Every LINE, POLYLINE, ARC, CIRCLE, INSERT and TEXT carries application `WILDGINGER`
(VERTEX does not):

    1001 WILDGINGER
    1071 x 6        32-bit integers
    1010/1020/1030  ARC only: a point
    1070 x 3        16-bit integers

- The ARC point is one of the arc's two end points (start or end angle), to 1e-6 in the sample
  checked (16 of 16 arcs of `blouse-base`).
- The 1070 words were always 0. The first 1071 long is non-zero on some entities of the sleeve,
  cuff and pocket blocks (values 11429 to 12962, mostly consecutive); the other five were 0.
  Meaning unknown; perhaps the entity's number in the symbol drawing.

## The text lines

TEXT height 0.17, left aligned (72 = 76 in the file, an odd value; readers treat it as default).
Header block at x = -0.5, y = 4.0 downwards in steps of 0.2; settings at x = 2.0 from y = 2.8
downwards, one per line, `Name = value`. Lines that do not apply are left out and the rest move up,
so match by name, never by position.

| Line | From |
|---|---|
| `Pattern Master: Boutique v. 2.0`, `Wild Ginger Software, Inc.`, `Copyright: 1998-2001` | fixed |
| `Style Name: ` | empty in the demo |
| `Date: M/D/YYYY`, `Chart: Sample Measurements` | date, chart name |
| `Garment Type` | Blouse, Coat, Jacket |
| `Style` | Silhouette (Blouse, Darted Classic) |
| `Darts` | `Side/Waist Darts`, `French` |
| `Closure`, `Neckline` | Closures list, Necklines |
| `Yoke` | `No Yoke`, `Square`; Blouses only |
| `Finished Length` | CB/Neck to Hem Length |
| `Armhole Depth`, `Shoulder Pad`, `Button Size`, `Number of Buttons`, `Neckline Depth`, `Neckline Width` | Settings (the last is "Neck Width:" on screen) |
| `Sleeve Style`, `Sleeve Cap Height`, `Sleeve Length`, `Sleeve Cuff`, `Finished Cuff Width` | Sleeve panel, only with a sleeve (cuff lines only with a cuff) |
| `Upper Pocket Style`, `Upper Pocket Height`, `Upper Pocket Width` | Pocket panel, only with a pocket |
| `Collar Style` | `Collarless`, `Straight`, ... |
| `Collar Width`, `Collar Styleline`, `Collar Point Width`, `Collar Point Spread` | only with a collar |
| `Front Dart Length`, `Back Dart Length` | Dart Length |
| `Seam Allowance` | toolbar list, number only (inches) |
| `Hem Allowance` = 2, `Facing Width` = 2 | nothing on screen sets them |
| `Chest Ease`, `Waist Ease`, `Hip Ease`, `Fit Level` | Fit Options ("Hips Ease:" on screen) |

## The pairs, and what the sheet does not hold

See `../testdata/README.md` for every pair. In short:

- A style choice that changes the sketch swaps or adds a block **and** a text line.
- **Seam allowance and length change one text line only.** No geometry changes.
- **Nothing about the pattern pieces is in the file**: no outlines, no seam lines, no notches, no
  piece names. The pieces exist only on screen. Seam allowance shows up solely as the number.
- `coat-base` and `jacket-base` have identical geometry; only the text differs.

## Sheets for dresses, jumpsuits, sheaths, pants and skirts

Same layout, header and extents as for tops. `Garment Type` is Dress, Jumpsuit, Sheath, Pants or
Skirt. Sketch blocks seen:

| Garment | Blocks |
|---|---|
| Dress | BODICE, SKIRT1 (CIRCLE for a circle skirt), WAISTLINE, WAISTDARTS, WAISTDART1, SNGNECK1 |
| Dress, Drop Waist, flared skirt | BODICE, SNGNECK1, DROPSKIRT2, DROPDART1, DROPWAISTLINE |
| Jumpsuit | BODICE, SLACKS or TROUSERS, WAISTLINE, WAISTDART1, DART1, NECKSNG1 |
| Sheath | STYLE1, SWEEP1 (SWEEP2 with flare), DART1, SNGNECK1 |
| Pants | PANT1, DART1, WAIST1 (waistband) or WAIST3 (elastic) |
| Skirt | SKIRT, SWEEP1, DART1, BUTTON1; wrap front: SKIRT, SWEEP1, WRAPSWEEP1, WRAPDART1, WRAPWAIST1 |

Further text lines: `Length`, `Skirt Style`, `Skirt Closure`, `Skirt Hemline Sweep`, `Blousing`
(dresses; a drop-waist dress has `Flare` and no `Skirt Hemline Sweep`); `Pant Style`, `Pant Darts`, `Pant Length`, `Finished Hem Circumference`, `Crotch Ease`
(jumpsuits); `Flare` (only when set); `Front Darts`, `Back Darts`, `Waistline`, `Waistband Width` or
`Elastic Width`, `Crotch Curve`, `Hemline Sweep`, `Buttocks Adjustment`, `Abdomen Adjustment`
(pants and skirts).

- **A value can be empty** (`Skirt Style = `, `Pant Length = `): the line is written but filled in
  only once that control has been clicked. So a default shown on screen may be missing.
- For Pants, `Length = Ankle` is written until a length is clicked, although the screen shows
  "Pants" selected. Clicking Floor and then Pants writes `Length = Pants`.
- `Length` means the bodice length on dresses and jumpsuits and the leg length on pants; skirts use
  `Finished Length`.
