# A new guitar top in Campus CAD 1.2a (Atari ST, Spanish release, 1989)

**Reason:** an old guitar needs a new top, and the bridge has to sit where the strings will play in tune: as far from the neck joint as the neck joint is from the nut.

Sheet A2 lying down, scale 1:1, grid 10 mm, zero at the tail of the body (70,210 on the sheet). All sizes in mm.

- Centre line, dash-dot, from -30,0 to 510,0. It is longer than the body, so the mirror box doesn't take it.
- Half outline, one chain of five arcs on grid points: (0,0) (20,100) (30,120) (80,160) (130,160) (160,150) (240,110) (270,100) (310,110) (380,120) (440,30). The arcs meet within 1.3 degrees. `tools/shape.py` finds such chains.
- Mirrored about the centre line.
- Neck, for show: dashed box (440,-30) to (500,30).
- Sound hole: centre 300,0, radius 45. Rings of 50 and 62. Dots of radius 4 at radius 56, 36 of them, 10 degrees apart.
- Bridge (110,-80) to (140,80), hatched every 5 mm. Saddle: pencil 6, from (130,-40) to (130,40).
- Sizes: saddle to neck joint 310 (half of a 620 string), body 440.
- Title GUITARRA, 14 mm high.

The lines are in `script.txt`; `tools/perform.py` has what the mouse does during each one.
