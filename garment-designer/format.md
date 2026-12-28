# Garment Designer files (`GS000000`)

Garment Designer 2.1, by Susan Lazear, Cochenille Design Studio. Worked out from the demo's
own file-reading code and from files the demo wrote. `tools/gdread.py` reads them.

The same scheme is used by the sloper lists (`Cochenille Data/Custom Sizes`, `Standard ...
Sizes`, `Tutorial Sizes`) and by documents (`.gds`, Garment Styler `.gst`, `New Document
Defaults`, `Garment Designer Defaults`). No file has an extension except documents.

## Outer layer

| offset | bytes | |
|---|---|---|
| 0 | 8 | `GS000000`, plain |
| 8 | rest | text, scrambled byte by byte |

There is no length, checksum or trailer. Decoding byte number `i` (from 0, counted after the
header), with `c` the file byte and all sums modulo 256:

```
A = 113 37 53 173 7 67 23                              (7 values)
B = 13 127 41 107 19 179 97 199 43 163 131 11 149      (13 values)
prev = 0xC7
x     = c * 19            # 19 undoes a multiplication by 27
plain = x - A[i % 7] * B[i % 13] - prev
prev  = x
```

Each byte depends on the one before, so changing one character changes every byte after it.
The same text always gives the same file (no date or random part).

**From the program** (`Garment Designer Demo.exe`, 2.1.2): open `0x407510`, header check
against `GS000000` (a mismatch shows as "OS Error Code: 9997"), per-byte write `0x4079c0`,
per-byte read `0x407a80`; the two key tables are at `0x4b58a4` and `0x4b58b2`, listed by the
record at `0x4b59f0`. A second record at `0x4b5a02` (other tables) is used for the files in
`Plug-Ins` (the maker's style library; not drawings, and `gdread.py` doesn't read them).

The text is 8-bit (Windows; `©` is one byte), lines end with a single LF, fields with TAB.

## Sloper lists

First line `SIZE`. In the maker's standard-size files it goes on with column names:
`SIZE FCC FWC FHC SSL SDL ADL BWL SSW SWL UAC WAC BSW AIW BDW WHL`. Then one line per
sloper. An empty list is 13 bytes (`SIZE` and LF).

A line has **16 fields** (standard sizes; the Tutorial's "Mary") or **42 fields**
(everything the sloper dialog writes, and some of the maker's sizes). All lengths are
**inches**, as decimal numbers, whatever the display units were when they were typed
(91.44 typed in centimetres is stored as `36`; the file is the same byte for byte).

| field | | field | |
|---|---|---|---|
| 0 | sloper name (can be empty) | 16 | High Hip Circumference |
| 1 | FCC Full Chest Circumference | 17 | Upper Chest Width |
| 2 | FWC Waist Circumference | 18 | High Shoulder to Bust |
| 3 | FHC Full Hip Circumference | 19 | Bust Span |
| 4 | SSL Shoulder Seam Length | 20 | Waist to High Hip Length |
| 5 | SDL Shoulder Depth | 21 | Waist to Knee Length |
| 6 | ADL Armhole Depth | 22-27 | **front** of fields 1, 2, 3, 16, 17, 8 |
| 7 | BWL Back-Waist Length | 28-33 | **back** of fields 1, 2, 3, 16, 17, 8 |
| 8 | SSW Shoulder Width | 34-36 | **left** of fields 4, 5, 18 |
| 9 | SWL Arm Length | 37-39 | **right** of fields 4, 5, 18 |
| 10 | UAC Upper Arm Circumference | 40 | 1 = Refined Fit, 0 = Simple Fit |
| 11 | WAC Wrist Circumference | 41 | 1 = unused measurements shown in the Refined dialog, 0 = hidden |
| 12-14 | BSW, AIW, BDW: not in any dialog | | (in the 16-field form the line ends at 15) |
| 15 | WHL Waist to Full Hip Length | | |

Letters in front of a number:

- `n`: this measurement has no separate front/back or left/right values in use (the F/B or
  L/R box is off, or it is a measurement that never has one). Without the `n`, the pair in
  fields 22-39 is in use and field 1-18 is their total (F/B circumferences) or average.
- `d` (in front of the `n`): an optional measurement (fields 16-21) whose box is off.
  `dn0` = never filled in; `dn35` = 35 was typed, then the box was switched off.

Switching a box off, or switching to Simple Fit, keeps the typed values in the file.

**BSW, AIW, BDW** are copied from whatever size was chosen when the sloper was made: Misses 6
gives 7.125, 1.375, 8.5; Men's 32 gives 7.75, 0.25, 8 (`CustomSizes-simple-mens`). What they
measure is not known.

## Documents (`.gds`, `.gst`, the two Defaults files)

Also lines of text. **The demo cannot write one**, so this comes from the two the maker
ships, and only the start is checked against the screen.

| line (from 1) | New Document Defaults | |
|---|---|---|
| 1 | `GS PROJECT` | anything else: "the data in the document ... has been damaged (unrecognized project tag)" |
| 2 | `00010000` | format number |
| 3 | `6 n34 n26 ...` | the sloper the drawing uses: one 42-field line as above |
| 4 | `Garment Designer` | |
| 5 | `1.0.9 © 1995-2001, Susan Lazear, Cochenille Design Studio` | version that saved it. Help > About shows it: "was saved by Garment Designer 1.0.9" |
| 6 | `Garment Designer 1.0` | product (`Cochenille Designer Suite 2.1.1` in the other file) |
| 7 | `Windows` | |
| 8 | `1, LIVE` | (`1, <SPI not enabled>` in the other) |
| 9 on | one value a line, many empty | settings; meanings not worked out. Lines 19-20 are `5`, `7` in the 2.1.1 file, which looks like the gauge (the demo is fixed at 5 x 7) |
| | `4`, `1`, `Project`, ... `Care` | User Header Fields and User Info Fields (4 rows each) |
| | `BEGIN STYLES` ... `END` | pairs of lines: a name ending in `:` and its value (`Neck:` / `Standard`): the style menus, 50 pairs (1.0.9) or 211 (2.1.1) |
| | `~~~~~NAME` ... `END` | DICTIONARY HISTORY, SAVED HIERARCHY, PPS ORIENTATIONS, BLOCK DIRECTIONS, GRAPHIC OFFSETS; 2.1.1 adds MORE GARMENT DATA, PIECE ROTATIONS |

There are no point coordinates in these two files: the pieces are drawn from the sloper and
the style names. Where a full-version document keeps moved points, additions and extras is
not known.

## Checks

- Every file in the maker's `Cochenille Data` and every file in `testdata/` decodes to clean
  text.
- 58 comparisons of decoded values with what the program's sloper dialog shows (all our test
  files; Misses 6, Petite 18P, Junior 7, Men's 32, the four Tutorial slopers,
  SampleCustom): no differences.
- The program's fractional display shows a value as a fraction only if it is a whole number
  of sixteenths, else as a decimal (`1.325`); `gdread.py` does the same.
