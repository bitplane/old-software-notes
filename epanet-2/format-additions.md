# EPANET 2 `.net` project file

Binary stream of Delphi TWriter values: a type byte then data. 00 list end, 01 list start, 02 int8, 03 int16, 04 int32,
05 80-bit extended float, 06 short string (length byte, Windows-1252/ASCII), 08 false, 09 true, 0C long string (int32
length), 12 UTF-16 string (not seen), 14 UTF-8 string (int32 length). **Any text with a non-ASCII character is written
as 14** (`fine/junction-accents.net`, `label-accents.net`, `title-notes.net`), also when the input was Windows-1252.

Fixed start: offset 0 `06 09 "<EPANET2>"`, offset 11 `03 28 4E` (int16 20008), offset 14 ten small ints: numbers of
junctions, reservoirs, tanks, pipes, pumps, valves, labels, patterns, curves, then 2 (always). In `fine/pipe.net` they
are 2-byte items (`02 nn`) from offset 14 to 33; with counts over 127 they become `03 nn nn`, so later offsets move.
Then the title string (offset 34 in small files; `06 00` when empty) and a list of note lines.

Order after that (`tools/epanet_net.py` reads every `.net` in `testdata/`):
1. int 39, then 39 analysis option strings, then a bool. Index: 0 flow units, 1 headloss formula, 2 specific gravity,
   3 viscosity, 4 trials, 5 accuracy, 6 unbalanced, 7 default pattern, 8 demand multiplier, 9 emitter exponent, 10 status
   report, 11 quality parameter, 12 mass units, 13 diffusivity, 14 trace node, 15 tolerance, 17 bulk order, 18 wall order,
   19 global bulk, 20 global wall, 21 limiting concentration, 22 roughness correlation, 23 duration, 24 hydraulic step,
   25 quality step, 26 pattern step, 27 pattern start, 28 report step, 29 report start, 30 start clock time, 31 statistic,
   32 pump efficiency, 33 energy price, 34 price pattern, 35 demand charge, 36 CHECKFREQ, 37 MAXCHECK, 38 DAMPLIMIT.
   Times read from an `.inp` are stored with a trailing space (`72:00 `).
2. patterns: count; id, comment, list of multiplier strings.
3. curves: count; id, comment, type (PUMP, EFFICIENCY, VOLUME, HEADLOSS), list of x strings, list of y strings.
4. junctions: count; id, X, Y (extended), int 26, 26 strings, list of demands `base\rpattern\rcategory` (each part may end
   in a space). Strings: 0 description, 1 tag, 2 elevation, 3 base demand, 4 pattern, 5 number of categories, 6 emitter,
   7 initial quality, 8 source quality, 9 source pattern, 10 source type (`CONCEN` when unused).
5. reservoirs, then tanks: count; id, X, Y, int, strings (no list). Reservoir: 2 head, 3 head pattern. Tank: 2 elevation,
   3 initial, 4 minimum, 5 maximum level, 6 diameter, 7 minimum volume, 8 volume curve, 9 mixing model, 10 mixing
   fraction, 11 reaction coefficient.
6. pipes, pumps, valves: count; id, start id, end id, vertex count, X Y per vertex, int 26, 26 strings.
   Pipe: 0 description, 1 tag, 2 length, 3 diameter, 4 roughness, 5 loss, 6 status (Open, Closed, CV), 7 bulk, 8 wall.
   Pump: 2 curve, 3 power, 4 speed, 5 pattern, 6 status, 7 efficiency curve, 8 energy price, 9 price pattern.
   Valve: 2 diameter, 3 type, 4 setting (curve id for GPV), 5 loss, 6 fixed status (None, Open, Closed).
7. controls: list of text lines (each starts with a space when read from an `.inp`); rules: list of text lines.
8. labels: count; text, X, Y, anchor node, font name, size, bold, italic, meter type int (0 none, 1 node), meter ID.
9. map dimensions (4 extended), int map units (0 Feet, 1 Meters, 2 Degrees, 3 None), backdrop file (full path), backdrop
   offset X, Y, then display settings: 16 bools (of these, 1st = show node IDs, 5th = show link IDs) and ints, of which
   the first is the node size, the second the link width and the 5th the background (1 white, 3 grey). The rest (legend colours and intervals,
   defaults, preferences) is not decoded. The map view selection (what is coloured) is not stored.

A node with no coordinates is still written, with X and Y = -1E10 (`fine/coords-none.net`; the `.inp` leaves it out).
Properties are stored as the text typed. No file paths, user names or dates were found in the test files.

The `.inp` export is the plain text EPANET input format: [JUNCTIONS] ... [PIPES] ... [COORDINATES], [VERTICES], [LABELS],
[BACKDROP]; described in the help (Users Manual appendix not included in the HLP). `.map` holds [COORDINATES], [VERTICES],
[LABELS], [BACKDROP] only. `.scn` holds [DEMANDS], [DIAMETERS], [ROUGHNESS], [QUALITY], [REACTIONS], [CONTROLS].

Text exports against the `.net`: `.inp` and `.map` round coordinates to 2 decimals; DXF coordinates are single precision.
Curve types are written to `.inp` as `;PUMP: desc`, `;EFFICIENCY: desc` and so on, but opening that `.inp` makes every
curve type PUMP with the prefix left in the description (`fine/curves-reimported`).
