# Fast Plans `.DB0` (reader: `tools/fpread.py`; it reads all 35 test drawings, record counts matching)

CR LF text, one file per drawing with all floors in it, in `C:\Fast Plans61\dwgs\`. Line 1: six integers
`records rooms openings ? ? ?`:
1. number of records (checked on every file);
2. rooms created so far (the demo's limit of 4; 4 in designroom-4, 1 in designroom-finished);
3. window/door counter, the demo's limit of 6. Per placement: window, wall opening, garage, wardrobe +1; slide-into-wall, folding +2; sliding with side frames, entry frame, single hinged +0;
4-6. not decoded (2, 1, then 9-18, rising with the variety of objects).

Each record: a line holding the type number, then a line starting with the same number: `type floor a b ...`, floor
50 ground, 51 first, 52 second, 53 site. Some records go on over more lines. Coordinates are mm, origin at the centre of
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
