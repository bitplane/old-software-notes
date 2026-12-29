# HOME PLAN 3.1 (DOS) .PLN

Reader: tools/readpln_dos.py. The full table of kinds is in ../guide.md, "The .PLN file".
83-byte records: header, elements in drawing order, one record of kind 9.
Header: [0] size code (11 = 53x39 ft, 12 = next size up: SIZE2), [1] 1 = metric (METRDIM), [9] Pascal "HP3.0" (absent in the four 1997 sample plans; RANCH and RANCHREL have size code 12).
Element: [0] kind, [1] 4 x i16 (screen pixels), [9] Pascal string, [81] line type (LINE1/2/3 differ only there).
Coordinates seen: line 1 ft = 12 px in USA size 11; metric 200 mm = 8 px (25 mm a pixel).
Arc: centre, start and end angle (deg, anticlockwise from +x on screen), radius as text.
Mirroring: Reverse Horiz gave x' = 639 - x (ARC/ARCREV), Reverse Vertical y' = 469 - y (TWO/TWOREV).
Figures: kind = 46 + 5*number + quarter turns (51 sofa, 52 turned, 56 love seat); older samples have x2,y2 = x1,y1 where 3.1 writes 0,0.
Open: kinds 4 and 12 (samples only); bytes 9..80 past the string are zero in ours.
Home Plan Pro: same idea (header record + fixed records) but 323 bytes, i32, other kind numbers; readpln.py of home-plan-pro refuses these files by length.
