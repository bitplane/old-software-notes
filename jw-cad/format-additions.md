# JWC: additions from pairs made in 2.22B (files in ../testdata)

Offsets are from the start of the file. Settings fields are counted from 0 in the lines at 200, 400, 600.

## Corrections to notes/format.md

- **Large sheets:** field 1.11 is not the number typed. 0-4 are A0-A4; typed 20, 30, 40, 50, 100, 500, 1000 are stored as **8, 9, 10, 11, 12, 13, 14**. Widths 1682, 2378, 3364, 4756, 10000, 50000, 100000 mm, all checked from the line's floats (value = mm x 518 / width). `tools/jwcread.py` here has the fixed table.
- **Grid spacing** is fields 1.25 and 1.26 (across, up), not 26 and 27.
- **Time:** field 1.18 is seconds of drawing: files saved 12 s apart differ by 12.

## Scales (16 at offset 1797)

- u16 each, or float32 each with `f` at byte 22 (all later offsets +32).
- `f` exactly when **any of the 16 is below 5** (checked on the values in the README table).
- The program keeps halves below 5 (4.4 -> 4.5, 1.234 -> 1.0) and whole numbers from 5 (4.75 -> 5, 7.5 -> 8, 12.5 -> 13).
- A new drawing gives all groups the current scale.

## Settings fields now known

| Field | Meaning |
|---|---|
| 1.7, 1.8 | pen of dimension lines, of dimension points |
| 1.10 | current group x 16 + layer (byte 2373 (+32 with f) holds group 0's current layer) |
| 1.12, 1.13 | current pen, line type |
| 1.25, 1.26 | grid spacing, mm |
| 1.29 | grid: 1 as first started, -1 off, -2 1/1, -3 1/2, -4 1/3, -5 1/4 |
| 2.0 | gap of dimension value from line, mm |
| 2.1 | extension line's overshoot, mm |
| 2.2, 2.3 | arrow length mm, arrow angle degrees |
| 2.4 | R and diameter mark: 0 none, 1 before, 2 after |
| 2.5 | thousands comma: 1 yes, 0 no |
| 2.6 | trailing zeros: 0 none, 1, 2 (the menu's two kinds of "yes") |
| 2.7 | ends: 1 arrow, 0 dot |
| 2.8 | unit: 0 mm, 1 m (the menu has at least one more) |
| 2.9 | decimals |

Not saved: axis angle, text-as-frames display.

Seen and not understood: switching comma, end style or unit also left 2.4 at 0 (and 2.6 at 2 for the last two) in the saved file, though with the comma the panel still showed "before". A reopened DIMCOMMA shows R "none", so the file says what it says.

After loading a drawing saved with 1.29 = -2, right clicks on grid dots answered "no readable data" until the program was restarted (seen once).

## Figure files

    FIG1243.JWK 630 1,2,3,4,4.000000,4.000000,0.005867,12,100
    PART1 549 4,1,0,1,4.000000,4.000000,0.017600,5,100

FIG1243 was saved from 1 line, 2 circles, 3 real points and 4 two-letter texts, so the positions of 1, 2, 3, 4 and 8 (string bytes) in the line above give the order of the numbers.

## Not done

Doors and windows, double-line walls, polygons, free text size, plot files, DXF read back, the #h hatch letters, the rest of settings lines 2 and 3, fields 1.5, 1.6, 1.14-1.17, 1.19-1.24.
- `SH100M.JWC`: its line has 0x10 in byte 20, unlike the other sheet files. Esc was pressed just before saving, which may be why; not confirmed.
