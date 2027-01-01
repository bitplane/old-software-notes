# HOME PLAN 3.1 (DOS) .PLN

Reader: tools/readpln_dos.py. The full table of kinds is in ../guide.md, "The .PLN file".
83-byte records: header, elements in drawing order, one record of kind 9.
Header: [0] size code (11 = 53x39 ft, 12 = next size up: SIZE2), [1] 1 = metric (METRDIM), [9] Pascal "HP3.0" (absent in the four 1997 sample plans; RANCH and RANCHREL have size code 12).
Element: [0] kind, [1] 4 x i16 (screen pixels), [9] Pascal string, [81] line type (LINE1/2/3 differ only there).
Coordinates seen: line 1 ft = 12 px in USA size 11; metric 200 mm = 8 px (25 mm a pixel).
Arc: centre, start and end angle (deg, anticlockwise from +x on screen), radius as text.
Mirroring: Reverse Horiz gave x' = 639 - x (ARC/ARCREV), Reverse Vertical y' = 469 - y (TWO/TWOREV).
Figures: kind = 46 + 5*number + quarter turns (51 sofa, 52 turned, 56 love seat); older samples have x2,y2 = x1,y1 where 3.1 writes 0,0.
Door string (242), doorway from the hinge / way it opens: 1 down/left, 2 up/left, 3 down/right, 4 up/right, 5 right/up, 6 left/up, 7 right/down, 8 left/down.
Cloned figures (=): x2,y2 = offset from the first original (chairs 60 px apart: x2 = 0, 60, 120). Shift+Alt+F and Select Element copies write 0.
Reverse Horiz turns figure quarter turns 0->2 and keeps 1; Reverse Vertical keeps 0 and turns 1->3 (testdata/fine/revhfig, revvfig).
Deleted (Select Element, group, View/Purge) and undone elements are not in the file. An empty text is stored (kind 2, '').
Header [0]: 11, 13 (160' x 118'; metric 48 m x 35 m), 39 (1547' x 1136', the largest).
Open: kind 4 (sample PLAN2 only); kind 12 was noted earlier but is in none of the four 3.1 samples. Past the string bytes 9..80 are zero, except N or NN after the text in some wall records.
Home Plan Pro: same idea (header record + fixed records) but 323 bytes, i32, other kind numbers; readpln.py of home-plan-pro refuses these files by length.

## Found while writing files

- A plan holds at most 999 elements.
- The program draws nothing for elements of kinds 4 and 12.
- The metric byte is the program's setting at the time of saving: a metric plan saved again by a program that's in feet only differs in that byte.
