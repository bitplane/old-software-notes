# Hullform hulls (.HUD)

## Version 3.28A: the layout

ASCII, lines end in CR LF, no end-of-file mark, fixed columns (Fortran style). Offsets are from the start of a line, counted from 0.

**First line**, 44 characters:

| Columns | Format | What |
|---|---|---|
| 0-11 | F12.1 | weight (displacement) |
| 12-21 | F10.3 | centre of mass, along |
| 22-31 | F10.3 | centre of mass, height, **downward** |
| 32-35 | I4 | units: 1 m and kg, 2 m and tonnes, 3 ft and lb, 4 ft and tons |
| 36-39 | I4 | number of hull lines, 2 to 6 |
| 40-43 | I4 | the line to which the stem fits |

**Then one record for each section**, 0 to 60, up to the end of the file. The first is the stem. A record is the position (F9.4, columns 0-8), then 35 columns for each line: distance out (F9.4), height, downward (F9.4), side control (F9.4), vertical control (F8.4). Two lines go on one text line, so the first text line has the blocks at columns 9-43 and 44-78. Further text lines start with 9 spaces and have the same columns. BASE, 4 sections of 3 lines: 46 + 4 x (81 + 46) = 554 bytes.

- Nothing follows the last section. (The two end-curve records, the line-end list and the tanks below are version 6 and 7.)
- The fields can touch: a value such as -100.0000 fills its 9 columns. Read by column, not by spaces.
- A value too large for its field is written as `*********` (OVERFLOW.HUD). Version 3.28A drops that section on opening.
- A hull with no sections is the first line alone.
- Negative distances out are allowed, and the spline can make very large ones (RESWILD.HUD).
- Heel, pitch, the waterline, and the smoother's bow and stern curvature factors are not stored.

## The program's exports as a check

- `.OFF`: heights upward, positions from the first section (so BASE's sections read .000, .001, 2.001, 4.001). The first point marked k in a section is hull line k. 48 of our files, 1315 points: all agree with the reader, except that OVERFLOW has 59 sections there.
- `.WL`: ` WATERLINE OFFSET h:`, then position and half width twice, at even steps along the hull. Heights of the waterlines count down from the height typed. Between sections it uses a spline along the hull, not straight steps: for BASE.WL, whose stem is at -0.001, it gives 142 m and -70 m where the box is 0.5 m wide.

## Correction to the notes below

"The waterline is 0, by definition, when a hull is opened" is not so in 3.28A. On opening, the current waterline is set halfway between the top edge and the keel of a section near the middle: 0.05 m for BASE (0.3 and -0.2), 0.125 m for FAIR (0.4 and -0.15). The waterline prompt for `.WL` showed FAIR's as -.125.

---

# Earlier notes (version 3 and the version 6 demo)

Checked with Hullform 3.28A, which wrote our hulls, and with the demo of version 6, which can't save but opens files. For version 6, our own files were given marked numbers, and the program's windows showed where each one went. Compared with the page `h/hullform-hull.md`.

## Where the page is wrong

1. **The first section isn't a cross-section.** It is the stem, seen from the side. Its "distance from the middle" is how far that line runs *forward* of the section's position, along the middle of the boat. A stem at 0 with 0.3 on line 1 makes a boat that starts at -0.3. A box typed with a full first section came out 4.5 m long instead of 4 m, with a pointed bow. Every reader that draws the first section across the boat draws it wrongly. Hulls with a flat front (ours, and the program's own block and drum) have a first section with nothing but zeros for the distances, 0.001 in front of the real one.
2. **"Version 6 can write DXF"** is only true of the program that was sold. The demo in `hullf632.zip` has the command, and answers "Demonstration version: no actual output". Version 3 has no DXF.

## Answers to the open questions

**The added numbers in the first line of version 6** (checked with marked files):

| Number | Meaning |
|---|---|
| 7 | the sloping transom: its distance above the keel at the stern |
| 8 | the sloping transom: its angle forward from upright, in degrees |
| 9 | the version of the file: with 2, the list of line ends follows; with 1 it doesn't |

If 7 and 8 are both 0, the window says that the transom isn't active. The transom's radius isn't in these places: the window showed 0 for every file. A tenth number made no difference to version 6 (version 7 writes one).

**The two records after the last section** hold the end curves of the lines: the bow factors in the first, the stern factors in the second. Each has four numbers for each hull line, in the order of a section: distance from the middle, height, side control, vertical control. The program asks for them as "bow curvature factor" and "stern curvature factor" when a line is smoothed. All 24 numbers of a marked file came back in the right places. The number in front of each record, where a section has its position, isn't known. It is mostly 0, and 0.1408 and 0.4626 in two samples. Marked numbers there didn't show in the windows that were tried.

**The list after `line ends`** has the first and last section of each hull line, counted from 0, as the page guessed (checked with Partial line).

**After it come the tanks.** First their number, then for each tank one line, then one line more:

- The first number of each line is the last hull line before the tank. A tank has the lines from the next one up to the number at the start of the following line. The extra line at the end therefore starts with the number of all lines. The lines of tanks are counted in the first line of the file, and stored in every section like hull lines, so **a reader that wants only the hull has to leave them out**.
- In the sample of version 7 with a tank, `3 1 2 100.0000 1.0000`: the lines of the tank start after line 3. The last number is the specific gravity of what is in it. The 100 is how full it is, in per cent. With `3 2 1 60.0000 0.8000` instead, the program took the 60 as a volume and the 0.8 as the gravity, so one of the two numbers in front of it, 1 and 2, chooses between them. Both were changed at once, so it isn't known which. The tank was listed on the starboard side both times. (Checked in a file with a 5 as its ninth number.)
- With 2 as the ninth number, the same line is read in another way, which wasn't worked out.

**The displacement is both typed in and calculated**, and the file has whichever came last. In version 3, option 3 of the calculations takes a typed weight. Option 7 then floats the boat at that weight, and leaves the number alone. Option 8 works the displacement out from the waterline and *replaces* the number, and puts the centre of mass where the centre of buoyancy is. A hull that never went through either has 0. That is why some samples match their volume and others don't.

**How the hull runs between sections.** The drawings join the sections with straight lines, and so do the volumes. Re-section hull runs a **natural cubic spline** along each line, for each of the four numbers by itself. All 9 sections it made from our dinghy came out within 0.00005 of that. The spline of a line starts at the stem, which is at the first section's position less the forward distance, with 0 as its distance from the middle. The spline over the first section's position alone was wrong by up to 0.025.

## Also new

- Unit 3 is feet and pounds, as the page supposed. All four were saved and read: 1 m and kg, 2 m and tonnes, 3 ft and lb, 4 ft and tons of 2240 lb.
- The height of the centre of mass grows downwards too, like all heights in the file. The screen shows heights upward or downward, as set in the configuration, and the file stays the same.
- The displacement is written with one decimal, whatever the unit. A small boat in tons loses nearly all of it: 0.429 tons was saved as `.4`.
- Version 3 writes zeros without the digit in front, as `.0000` and `-.1000`, and ends its lines with CR and LF.
- Heel, pitch and the waterline aren't in the file. The waterline is 0, by definition, when a hull is opened, and moves when the boat is floated.
- Version 3 has at most 6 hull lines (checked) and 60 sections (60 checked).
- When a hull is converted between metres and feet, the height of the centre of mass isn't. It is a fault of the program, and it is in `DINGFT.HUD`: -0.1 m became -0.1 ft.

## Checks

The volume below height 0, worked out with the shape on the page, a straight stem and straight steps between sections:

| Hull | By us, m³ | By the program | |
|---|---|---|---|
| BOX | 0.8001 | 0.800 | exact |
| TROUGH | 1.1789 | 1.179 | a true half round would be 1.1781 |
| STEP | 0.6000 | 0.600 | exact |
| DINGHY1 | 0.1625 | 0.163 | exact |
| CURVES | 0.610 | 0.602 | 1% apart, reason not known |
| TWOLINES | 0.108 | 0.110 | 2% apart, reason not known |
| PUNT | 0.302 | 0.253 | the program finds the place between two sections where the bottom leaves the water |
| CAT | 0.196 | 0.088 | the program is wrong: see below |

The catamaran has two lines exactly at height 0, where the hull turns back upward. The program gives 0.088 m³ and a water area of 11 m² there, but 0.217 m³ and 2.0 m² with the water 0.02 higher, and 0.138 and 1.7 with it 0.02 lower. Our own sum isn't right for a catamaran's bow either.

## Exports of version 3

- **Section offsets** (`.OFF`): text. For each section a line ` SECTION NUMBER  2 AT    .500 M`, then lines with the distance from the middle, the height upward, and the number of the hull line. Curves are broken into points, straight parts only have their ends. The first section is again the stem from the side. The numbers agree with the curve on the page.
- **Waterline offsets** (`D1.WL`): text. ` WATERLINE OFFSET    .050:`, then the position and the half width on each side. Depths count downwards from the chosen waterline.
- **Plots** (`.PLT`): HPGL, one command to a line, with `SP`, `SR`, `PU`, `PD` and positions with three decimals. Only straight strokes. It starts with `KJIN;`, where the `KJ` means nothing in HPGL. No scale is in it, so sizes have to come from the hull.
- Tektronix 4010, and pictures for Epson, IBM Proprinter and C. Itoh printers.
