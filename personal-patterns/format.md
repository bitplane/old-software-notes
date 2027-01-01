# Personal Patterns file formats

Reader for the Jackets and Children measurement files: `tools/wfsread.py`
(`python3 -I wfsread.py FILE.wfs|FILE.chl|FILE.std...`).

Reader for measurements and settings: `tools/ppread.py` (`python3 -I ppread.py FILE...`).
Reader and renderer for drawings: `tools/ptnread.py`
(`python3 -I ptnread.py FILE.ptn... [--svg DIR] [--png DIR] [--points]`).

## Measurements: `.mes` and `.std` (Personal Patterns 4 and 4 Deluxe)

Same layout for both. Plain ASCII text, CRLF line ends.

| Line | Content |
|---|---|
| 1 | `Personal Patterns Adult - Measurements` |
| then pairs | a label line, a value line |
| last | `END` (the program writes no CRLF after it; `Men36.std` has one) |

Values are decimal **inches** with 6 places (single-precision floats printed with `%f`, so
46 cm typed in metric is stored as `18.110201`). Some shipped `.std` files write
`ShortsLength` / `16.000`; the program writes `Shorts length` / `16.000000`.

The program has no unit mark, no name and no date in the file. It does not store the
"Use your armhole level" tick: on loading, a non-zero level turns the tick on.

Labels in the order written (33 by Deluxe):

| # | Label | Box |
|---|---|---|
| 1-11 | Front full length, Front width across shoulders, Center front waist length, Shoulder length, Front shoulder slope, Width across chest, Front body width, Front full body width, Shoulder to bust apex, Center front to bust apex, Front waist | front (waist also in skirt/pants) |
| 12-19 | Back full length, Back width across shoulders, Center back waist length, Neck, Back shoulder slope, Back full body width, Width across shoulder blades, Back waist | back (waist also in skirt/pants) |
| 20-24 | Overarm length, Underarm length, Biceps circumference, Elbow circumference, Wrist circumference | sleeve |
| 25-31 | Hip circumference, Crotch depth, Outseam length, Bottom circumference, Center front length (Skirt length), Center back length (skirt length), Shorts length | skirt/pants |
| 32-33 | Front Armhole Level, Back Armhole Level | front, back (Deluxe only) |

Variants seen:

- The plain (not Deluxe) PP4 writes lines 1-31 only, and drops the armhole levels of a
  Deluxe file it re-saves. The `Misses12.mes` and `Misses14.mes` shipped with the Deluxe
  are also 31-value files.
- `Woman36.std` (Deluxe) has the two armhole pairs twice (35 pairs). It loads.
- Refusal text in the exe: "This is not a Personal Patterns Adult measurements file."
  (not provoked).

Unit conversion in the program: shown cm = inches x 2.54; typed cm are turned into inches
with x 0.3937. In metric, pressing OK in a measurement box converts every value in that
box back from the rounded centimetres, so values drift by a few ten-thousandths.

## Settings: `pp4.cfg`

Three lines of integers, CRLF:

| Line | Meaning |
|---|---|
| 1 | seam allowance x 1000 (625 = 0.625) |
| 2 | unit: 1 inches, 2 metric |
| 3 | pattern viewing scale in percent minus 4 (6 = 10 %, 10 = 14 %, 16 = 20 %; the list runs 5 to 29 %) |

Written when Preferences is closed with OK, into the **current folder** (the one the last
file box was in), not necessarily the program folder. Read from the program folder at
start; the Preferences box shows the current folder's file, or 0.625 / inches / 14 % if
there is none. The shipped file is `625 1 6`.

## PP3 / PP3+ groups (`.wfs`, `.grp`), read by "Load PP3+ measurements..."

No genuine PP3 file was available. The Jackets program's `.wfs` (below, a later stage) is
**not** this format: the Deluxe lists only one record of the 14 in its `STANDARD.WFS` and
loads scrambled values.

## Drawings: `.ptn` (Personal Patterns 4 Deluxe, Design/Draw "Drawing" window)

Seen from the Deluxe demo (R3 112599) only; the plain PP4 demo has no Draw button. Files
in `../testdata/`. Plain ASCII, CRLF after every line including the last.

| Line | Content |
|---|---|
| 1 | `Personal Patterns 5 Points` (so written, although the program is version 4) |
| 2 | `Front` or `Back`: which way y points (below) |
| 3 on | numbers, one per line, C `%f` (6 decimals), alternately x then y |

- The unit is always **inches**. `line.ptn` drawn in a metric session is byte-identical to
  the one drawn in an inch session. There is no unit mark.
- The pair **`-999.000000`, `-999.000000` comes before every polyline**. The pairs that
  follow, up to the next such pair or the end of file, are the nodes of one polyline,
  joined by straight segments. There is no closing record.
- A separator with no points after it is an empty polyline. Box-select + Delete left one
  (`box-deleted.ptn`), Undo left two (`undone.ptn`). Skip them.
- A polyline of one point is a lone node (a single click with Draw, or what is left when
  one end of a two-node line is deleted: `end-node-deleted.ptn`).
- The same point can be stored twice in a row (start of the seam-allowance curves in
  `pants-front.ptn`).
- Lines that meet are separate polylines with equal coordinates. Nothing records a join.
  Separate splits a polyline in two, both with the clicked point (`separated.ptn`).
- Curves are stored only as their short straight segments.
- No layers, colours, line styles, text, circles, scale, name or date. In a drawing taken
  from a pattern window, seam lines, the outline one seam allowance outside them (0.625 in
  `pants-front.ptn`; dashed in the preview), darts, grain line, notches and facings are all
  ordinary polylines.

Confirmed with the 73 drawings in `../testdata/fine/` (reader: no file refused, all 28
typed-coordinate files match):

- Numbers are 32-bit floats printed with `%f`: far from the origin the last places are
  rounding (548.444444 is written `548.444458`, 596.555556 as `596.555542`). Seen from
  -1116.777832 to 607.666667 inches, and a line 0.010753 long (one screen dot at 100 %).
- Polylines are in the order drawn and nodes keep the direction drawn (`line-reversed`).
  Rotate writes the new coordinates only: no angle or centre is kept.
- Show Grid, zoom, pan and the unit setting are not stored (`line-grid-on`,
  `blouse-semi-front-metric` are byte-identical to their bases).
- Pattern pieces are reproducible: the same measurements and choices gave the same bytes in
  another session on another day. Adding a node and deleting it again leaves no trace.
- Undo of a move or of a deletion leaves two empty polylines behind the restored drawing.
- The seam allowance (`pp4.cfg`) changes only the outline polylines; it is not written.
- "Front" in line 2 is not the piece: T-shirt and Turtle Neck fronts say `Back` (y down).

### Line 2 and the direction of y

| Line 2 | y in the file | Seen in |
|---|---|---|
| `Back` | positive **down** the screen | every drawing begun empty (Design/Draw); semi-fitted blouse back |
| `Front` | positive **up** the screen | sloper front bodice; blouse front; blouse sleeve; pants front; pants **back** |

So line 2 is not reliably the name of the piece (the pants back says `Front`), but it did
give the y direction in all the files made here. The x/y readout in the Drawing window
shows the values as the file stores them; the ruler beside the drawing counts downwards in
both cases, so readout and ruler disagree in sign in a `Front` drawing. x is positive to
the right in both. A shape added to a `Front` drawing is stored y-up too
(`sloper-front-line.ptn`).

### Origin

Pattern pieces come with their own origin: x = 0 on the center front or back line (bodice,
pants) or the sleeve's center line. Sloper and pants front have the top near y = 0 and hang
into negative y; the sleeve has the cuff line at y = 0 and the cap at +23.

### Reading one back

The demo writes `.ptn` but has no way to open one (File menu greyed), so what a full
version does with these files is untested. The exe holds "This is not a Personal Patterns
pattern file." `tools/ptnread.py` reads every file in `testdata/`, and its pictures match
screenshots taken just before each save.

## Jackets measurement groups: `.wfs` (Personal Patterns Jackets, 16-bit)

Binary, no header. The file is a row of **155-byte records**, one per person; the number of
records is file size / 155. `STANDARD.WFS` (shipped, 2170 bytes) holds 14.

| Offset | Size | Content |
|---|---|---|
| 0 | 21 | record name, NUL-terminated (the name box takes 20 characters). Bytes after the NUL are leftovers of earlier, longer names in memory: ignore them |
| 21 | 1 | sex: `F` in the shipped standard sizes, 0 in a record started with New record |
| 22 | 1 | 0 |
| 23 | 132 | 33 little-endian 32-bit floats, **inches**, whatever unit is shown |

The floats (index from 0). Checked by typing a different value in every box:

| # | Value | # | Value |
|---|---|---|---|
| 0 | back full length | 17 | width across chest |
| 1 | front full length | 18 | centre front (skirt) length |
| 2 | back width across shoulders | 19 | centre back (skirt) length |
| 3 | front width across shoulders | 20 | shoulder to apex |
| 4 | centre back length | 21 | centre to apex |
| 5 | centre front length | 22 | bottom circumference |
| 6 | shoulder length | 23 | overarm length |
| 7 | back neck | 24 | underarm length |
| 8 | back shoulder slope | 25 | biceps |
| 9 | front shoulder slope | 26 | elbow |
| 10 | back full body width | 27 | wrist |
| 11 | front full body width | **28** | no box shows it (23 or 24 in standard sizes) |
| **12** | no box shows it (7.25, 7.375 ... in standard sizes) | 29 | hip |
| 13 | width across shoulder blades | **30** | no box shows it (31.5 in standard sizes) |
| 14 | back waist | 31 | crotch depth |
| 15 | front waist | 32 | outseam (42.5 ... in standard sizes) |
| 16 | front body width | | |

Indexes 12, 28 and 30 are 0 in a record typed into a freshly started program. A record
started with New record **after** another was loaded keeps that record's three values (and
its `F`).

Writing: "To new group" refuses an existing file. "To old group" and "Save to NAME.wfs"
replace the record with the same name, or append a record. Delete a record shortens the
file by 155 bytes. In a metric session values are still stored in inches (a file saved
right after switching units is byte-identical). Typing 46 (cm) stores 18.110201
(46 x 0.3937), and OK converts every value in that box back from its rounded centimetres,
so they drift by about 0.00025.

The Deluxe's "Load PP3+ measurements..." does not read these correctly (see above).

## Jackets text report: `.txt` (File > Save as Text file)

ASCII, CRLF. First line `Measurements of: NAME    Sex: F Group: ` (Sex empty for new
records, Group always empty in what was saved), then the headings FRONT BODICE,
BACK BODICE, SKIRT, SLEEVE, PANTS with one `Label: ....  value` line each, 3 decimals,
right-aligned. Values are in the unit of the session (cm are not marked). "Bottom Circum"
is listed under SLEEVE. The shorts and the three hidden values are not in it. It is a
report: the program does not read it back.

## Children `.chl` and `.std` (Personal Patterns Children 2.0, 16-bit)

ASCII, CRLF line ends, the last line included; **no `END` line** (unlike `.mes`).

| Line | Content |
|---|---|
| 1 | `Personal Patterns Children - Measurements` |
| 2 | `G` (girl) or `B` (boy) |
| 3-36 | 17 pairs of a label line and a value line |

Labels in order: Height, Chest Circumference, Waist Circumference, Across Back, Neck
circumference, Shoulder, Scye Depth, Neck to Waist, Hip/Seat, Waist to Hip, Body Rise,
Trouser Bottom Width, Skirt Length, Inside Leg, Waist to Knee, Overarm Length (the box says
"Sleeve Length"), Wrist Circumference. Values are **inches** with 6 decimals whatever unit
is shown (120 typed in a metric session is stored as `47.243999`, and the other values in
that box drift by about 0.0002). A value never filled in is 0. The file holds no name or
date; the record's name is the file name.

The shipped standard sizes (`.STD`, BOY / GIRL / LITTLE + height in inches) have the same
layout: saving a loaded `BOY53.STD` wrote a byte-identical `BOY53.CHL`.

### `CHILDREN.CFG` (in the program folder)

Six numbers, one a line. Written by Options > Preferences > OK.

| Line | Shipped | Meaning |
|---|---|---|
| 1 | 625 | seam allowance, inches x 1000 |
| 2 | 1 | unknown; became 2 at the first OK and stayed |
| 3 | 1 | unknown |
| 4 | 1 | unit: 1 inches, 2 metric |
| 5 | 10 | pattern viewing scale: place in the list 5..29 % (10 = 14 %, 16 = 20 %) |
| 6 | 0 | unknown |
