# Dress Shop 2.0 files

Reader: `tools/ds2read.py` (USER.DBF and .PLT). What is stored: measurements and settings in dBASE III, drafted pieces as HPGL. Pattern rules are not drawings: they are a script.

## USER.DBF (index USER.NTX)
Version 3, 136 fields, record 1321 bytes, one record per person. PERSON11 C15 (name), FDATE C9, FHEIGHT C7, FWEIGHT N7, FSIZE C5, FDRSHEM N10.3 (floor to hem), FMETRIC C1, FRORL C1 (body side R/L), FMEASBY C1 (R regular / S SuperFit), FSEAM N10.6, the rest N10.6 measurements. Suffixes: F front, B back, L left, R right. In Regular fit one typed front half is stored split into FL and FR (19 -> 9.5, 9.5), the total in the bare field.

| screen no. and name | fields |
|---|---|
| 1 Shoulder Length | FME13L/R |
| 2 Full Length | FME06FL/FR/BL/BR |
| 3 Center Length | FME05F, FME05B |
| 4 Bust | FME01FL/FR/BL/BR, FME01 |
| 5 Waist | FME02.., FME02 |
| 6 Shoulder Slope | FME07.. |
| 7 Bust Depth | FME09L/R |
| 8 Bust Radius, Cup | FME09IL/IR, FME09CP |
| 9 Bust Span | FME10 (L, R) |
| 10 Side Length | FME11L/R |
| 11 Across Shoulder | FME14.. |
| 12 Across Chest/Back | FME15L/R, FME16L/R |
| 13 Cap Height | FME33CL/CR |
| 14 Elbow Depth | FME36L/R |
| 15 Overarm Length | FME33L/R |
| 16 Bicep | FME37L/R |
| 17 Elbow Straight | FME38L/R |
| 18 Elbow Bent | FME38BL/BR |
| 19 Wrist | FME39WL/WR |
| 20 Around Hand | FME39HL/HR |
| 21 Abdomen Depth | FME03D |
| 22 Abdomen | FME03F*/B*, FME03 |
| 23 Low Hip | FME04F*/B*, FME04 |
| 24 Hip Depth CF, CB | FME25F, FME25B |
| 25 Hip Depth side | FME26L/R |
| 26 Floor to Ankle | FME27AL/AR |
| 27 Floor to Knee | FME27KL/KR |
| 28 Floor to Wide Hip | FME03FE, FME03BE |
| 29A Floor-Waist CF, CB | FME27FF, FME27FB |
| 29 Floor-Waist sides | FME27FL/FR |
| 30 Crotch Length F, B, total | FME28F, FME28B, FME28 |
| 31 Inseam | FME43L/R |
| 32 Upper Thigh | FME29UL/UR |
| 33 Mid Thigh | FME29ML/MR |
| 34 Knee Straight | FME30SL/SR |
| 35 Knee Bent | FME30BL/BR |
| 36 Calf | FME31L/R |
| 37 Ankle | FME32AL/AR |
| 38 Ankle/Heel | FME32HL/HR |
| 39 Ctr Back Neck to floor | FME41 |
| 40 Crown to floor | FME40 |
| 41 Floor to hem | FDRSHEM |

Screen numbers and field numbers differ (screen 2 is FME06).

## Settings: LSSYSTEM.DBF
One record, 88 fields: FMONITOR, FVID_CARD, FDATADRIV, FDATAPATH, FFORP (char output F file / P printer), FRORL, FSEAM, FCONVERT, FMETRIC, FPAT_SERNO, FSCALE, F_P_PRIM (active printer 1/2), then F_P1_* and F_P2_* (NAME, MODEL, CLASS, SIMLR, PTYPE, TEXT, PAPER, COLOR, widths, LEN, PRE, POST, PORT, scale factors ...). PRTLIST.DBF is the printer list (1843 rows, 144 brands).

## Pattern definitions (names and structure only)
- `PATTERNS` (235,553 bytes, no line ends): a script the program interprets. Starts "VERP283"; named blocks (CONTROL, CHK01XX, PODICEF, BODICEF, BODICEB, NEWPANT, SKIRTSX, SLEVCAP, ...) called by CALLname; records are a 4-letter code plus a 4-digit length (STAT/GETS: row, column, length). It holds the drafting formulas, ease and dart prompts and warnings.
- `STATREAD` (40,968 bytes): same kind of script for the measurement and setup screens.
- `PATTERNA..E.DBF` (+NTX): two C9 fields, FPATTN12, FPATTN13; 1397, 122, 444, 1901, 215 rows. By their sizes and the menu codes (AAn.. EAn), presumably option-code to block tables for Blouses, Skirts, Pants, Dresses, Outerwear.
- `VERSION.DBF`: 22 block names with two-letter codes (the code shows on the drafting screen and on the piece: "V5R.Sj").
- `BCURVES.DBF`, `XYVALUES.DBF`: scratch tables used while drafting (empty after).

## Saved pieces: NNNNN_PP.PLT in C:\DRESS2
NNNNN = garment number (10000, 10001, ...), PP = piece. Plain HPGL, one line, 1016 units per inch, origin at a corner, x along the piece's length. RO0;DR;SP;SI;PU;PD;PA;LT;LB (ended by \x03)... SP1 LT solid = cutting line; seam lines and dart folds use LT patterns. Labels: program version, person, garment, choices, length x width, seam allowance, wear ease. Printing rewrites the .PLT, adding join-line marks ("10000_01-Vert @ 7.65 in.") that depend on the printer chosen: copy a piece file before printing it if you want it clean.

## Character-mode pieces: NNNNN_PP.PRN
Written when "graphic printing mode" is N and Char. output is F. Plain text, CR line ends, cut into strips headed "Strip n Page n side garment name date", outline drawn with * and . characters.

## Checked on 159 pieces (the fine set, testdata/fine)
- The file starts `RO0;`, has no CR or LF and ends `DT` + byte 0x04. Lettering first (`SP3`, `SI.340,.450` or `.170,.225`, `DR5,0`, `PU x,y;LB...` + 0x03; these positions may have decimals), then `SP1;DR1,0;SI.285,.375;` and the lines.
- Every line segment stands alone: `LT;` or `LT6;` then `PUx,y;PD;PAx,y;`, whole numbers. No arcs or polylines; curves are many short segments, and a segment can be written twice.
- Only two line types: `LT` (solid: outline, fold and lengthening lines) and `LT6`. Only pen 1 for lines, pen 3 for lettering.
- The extent of ALL pen-down lines equals "PIECE LENGTH x WIDTH" within 0.02 in (the solid ones alone need not).
- Lettering order: PIECE LENGTH/WIDTH; "DRESS SHOP 2.0 <block code> <person>,<Right|Left>"; group, style and choices (cut off when long); SEAM ALLOWANCE; "Wear ease: ..." or "No wear ease"; then notes ("Cut 4 pieces", "!..." warnings). `ds2read.py` returns these with `lettering()`.
- The block code (e.g. V5R.Au) names the pattern block, not the garment number. The garment number is only in the file name; it comes from LSSYSTEM (factory settings start again at 10000).

## USER.DBF: a trap when editing (seen 2 January 2027)
With a USER.DBF whose maker's SAMPLE records had been removed (by cutting the file, or with System Menu > Delete), the measurement screens asked "Do you want to save?", took Y, and the change was not there afterwards; a new name was still added. With the three SAMPLE records present, edits were saved. Edit first, delete the samples last. Why is not known.
Fields: in Regular fit one typed front or back half is stored as L and R halves (bust front 19 > FL, FR 9.5); across shoulder and across chest/back likewise (7 > 3.5). FDRSHEM is N10.3, the others N10.6.
