# Fast Plans `.DB0` (reader: `tools/fpread.py`; record counts match on all test drawings; `tools/check_fine.py` compares 98 typed numbers)

CR LF text, one file per drawing with all floors in it, in `C:\Fast Plans61\dwgs\`. Line 1: six integers
`records rooms openings ? ? ?`:
1. number of records (checked on every file);
2. rooms created so far (the demo's limit of 4; 4 in designroom-4, 1 in designroom-finished);
3. window/door counter, the demo's limit of 6. Per placement: window, wall opening, garage, wardrobe +1; slide-into-wall, folding +2; sliding with side frames, entry frame, single hinged +0;
4. always 2;
5. units: **1 = metric (mm), 0 = feet and inches** (2 in a library symbol file);
6. the last id number handed out (1 in a drawing with no numbered objects; walls take 2, 3, ...; internal walls and things cut into walls are written as 10000 + id).

Each record: a line holding the type number, then a line starting with the same number: `type floor a b ...`, floor
50 ground, 51 first, 52 second, 53 site. Some records go on over more lines. Coordinates are mm in a metric drawing and **1/24 inch** in a feet and inches one (a line typed as 12' 6 1/2" has length 3612; a 20' wall 5760), origin at the centre of
the plan, x to the right, y **up**.

| type | record | main fields (0 = the type) |
|---|---|---|
| 1 | line | x1=4, x2=6, y1=8, y2=9 |
| 5, 6, 7 | ellipse, circle, rectangle | same places: the bounding box |
| 3 | arc | x1=4, x2=6, y=7, further points after |
| 4 / 35 / 36 | text / label (window size, line text, dimension) / room name | x, y follow; ends `... weight pointsize fontTEXT` (font name `Arial` runs into the text) |
| 37 | floor title | as text |
| 34 | wall dimension text | as text |
| 25000, 26100 | arrow heads, dimension arrows | point lists |
| 1000 | external wall | 3 = length; outer line x1=5, y1=7, x2=8, y2=10; then the other lines; next line has width and gaps (`230 0 0` or `110 50 110`) |
| 1500 | internal or finished-room wall | two lines' end points, thickness |
| 100 | wall cut for a door or window | followed by 4 lines of corner points `x 0 y` |
| 11 | door or window leaf / cill | points |
| 29000, 29500 | design room, finished room | box, size, colour, name, sizes as text |
| 32000-32003 | settings per floor | |

The room-name and size strings are not fully separated by the reader.

Some records have floor 0 (seen: an empty type 1 line in `mixed-expanded`, after an expand and an undo); they draw nothing but count in the header. Type 8 is the rounded rectangle (bounding box, as type 7).

## Fields, by position (0 = the type number at the start of the record's first line)

From the pairs in `testdata/fine/` (31 Dec 2026 and 1 Jan 2027). 1 = floor everywhere.

| type | fields |
|---|---|
| 1 line | 3 length, 4 x1, 6 x2, 8 y1, 9 y2, 10 a number not decoded, 12 colour, 13 weight (1 thin, 2 thick), 14 style (0 solid, 1 dashed, 2 dotted, 3 dot-dash) |
| 5 ellipse, 6 circle, 7 rectangle | 4 x1, 6 x2, 8 y1, 9 y2, 10 colour, 11 weight, 12 style. A rectangle is written with style 0 even with dashed chosen |
| 8 rounded rectangle | as 7, but 10 radius, 11 colour, 12 weight, 13 style |
| 3 arc | 4 x1, 6 x2, 7 y, 8-9 and 10-11 two further points, then colour, weight, style |
| 4 text centred on the click, 24 text starting at the click | 4 x, 5 y; then the last six numbers before the font are: LENGTH of the text, angle (0.1 deg; 2700 = vertical), align (1 type 4, 2 type 24), font family code (5 Arial, 7 Courier), points, weight (700 bold, 400 regular). The number before them is the colour. Italic is not saved |
| 34, 35, 36, 37 labels | same tail; 6 is the angle (900 top, 1800 right, 2700 bottom, 0 left) |
| 1000 external wall | 2 wall number, 3 length, 5 x1, 7 y1, 8 x2, 10 y2, then the further lines as x y x y. The line that ends the list is `... g1 g2 g3 1 1 direction`: gaps between the lines (2-line wall: width 0 0; brick veneer 240 = 110 55 75; cavity 275 = 110 55 110; custom = 110 50 110), direction in 0.1 deg clockwise from up |
| 1500 internal wall | 5 x1, 7 y1, 8 x2, 10 y2, 11-16 the second line the same way, 16 width, 21 direction |
| 100 wall cut | next four lines are corners `x 0 y` |
| 26100 dimension arrows | 4-11 four points, 12 angle |

Colours are Windows COLORREF (255 red, 16711680 blue, 0 black).

- **Text font and text run together** (`700 ArialSAMPLE`); take the last LENGTH characters as the text, the rest is the font.
- **Text of exactly 80 characters is damaged by the program**: LENGTH is 81, the font reads `Q` and a `Q` follows the text; on screen after reopening the start is missing and boxes are added. 79 characters is sound.
- Erased and undone objects leave nothing: those files are byte for byte the empty drawing.
- Secondary lines ABOVE: the wall typed to the right is stored from right to left (direction 2700), and the next wall starts from the typed start, not the typed end.
- Enter on an empty text box stores the word `text`.
- A placed library symbol is not a block: its lines, circles etc. are copied in as ordinary records.

## Library symbols (`libs\NAME.PLM/ELM/FUM/MSM` metric, `.PLI/...I` imperial)

The same format as a drawing, without the floor settings: header `2 0 0 2 2 1`, then the records, with coordinates
relative to the symbol's own origin. `testdata/fine/test block.MSM` was made with Libraries > ADD to a library.
