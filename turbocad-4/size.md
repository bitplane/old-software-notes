# TurboCAD 4 trial: how big it is, and how long a film should be

## In short

**One film of 4 to 5 minutes.** A plan of double walls that open up by themselves where they meet, or one board copied round a tree. Both work by mouse without a mistake, and each step shows at once.

## Counts

- 11 menus. The Insert menu alone has 12 kinds of line, 8 of double line, 10 of circle and ellipse, 11 of arc, 3 of curve and 11 of dimension.
- 8 ways of copying, 4 measurements, 8 snaps, 5 kinds of point.
- We used about 60 commands.
- Its script language has more than its menus: it also opens and saves DXF, DWG, DWF and PLT, which the windows for files didn't list in Wine.
- **Must show:** a tool from the menu, typed positions, right-clicking a tool button for its settings, one clear thing that the program does by itself (walls, or copies round a centre), a dimension.
- **Worth showing:** Measurement > Area, which paints the shape in magenta. A frame that enlarges a corner. A dimension that changes with its line. A fill with a hole.
- **Leave:** scripts, layers, page wizard, templates, other formats, points, construction lines.

## Times

Measured with `tools/hand.py`, which moves and types at the speed of a hand. The walls took 84 seconds and the bench 96, with all settings and without a mistake.

| Step | Seconds |
|---|---|
| New drawing, millimetres, scale | 10.5 |
| Wall thickness | 6.4 |
| Outer walls, 2 typed corners | 9.7 |
| Two inner walls, 4 typed ends | 20.1 |
| One T-Meet, 2 clicks | 5.9 |
| Meet 2 Lines | 5.9 |
| Circle, 2 typed points | 9.8 |
| Board, 4 typed corners and Close | 17.2 |
| Five copies round a centre | 15.1 |
| Sizes for dimensions | 8.0 |
| One dimension | 11.2 |

| Part of the film | Seconds, estimated |
|---|---|
| Why it's drawn, empty page, units | 30 |
| The tree and the first board, typed slowly | 50 |
| Copies round the tree | 30 |
| Two lengths and the angle | 45 |
| The area of one board | 25 |
| A joint enlarged in a frame, with its name | 45 |
| Whole drawing, the answer | 25 |

That's 4 minutes 10.

## What looks good

- T-Meet: two clicks, and the walls open into each other.
- One board turns into six round the tree.
- Measuring an area paints it magenta.
- A frame that shows a corner of the plan enlarged.
- Dimensions that change their number when their line is stretched.
- Thick coloured lines and solid fills. The page is white, so everything is easy to read.
- A star filled by two rules, once with a hollow middle.

## What doesn't

- **The notice at the start** has the maker's name, phone number and email address. Start before recording. **A box "not yet registered"** came up twice in the middle of work, once 40 minutes after a start and once within a minute. Escape closes it. Watch for it in every take.
- Lines are thin and black. Give them a width of 0.02 to 0.04 inches on paper, or a colour.
- The empty teal palette on the left takes an eighth of the screen. View > Symbols Palette closes it.
- After changing to millimetres, sizes of text, arrows and gaps are still 0.25 and so on, now in mm. They have to be set by hand, about 8 seconds a time.
- **Move straight across into a submenu, then down.** Going diagonally opens the next menu entry instead. It spoilt our first try of both pieces.
- Ctrl+N opens a window first. Choose New from Scratch.
- An angle can come out as 300 instead of 60. See `how-to.md`.
- The page wizard brings the maker's patterns into the drawing.
- Leaving hung once. Record nothing there.

## Five subjects

1. **A bench round an old tree.** Six boards. How long is each one, at what angle are the ends cut, and how much wood does it take? One board, copied round the trunk with room for it to grow, two lengths, one angle, the area, and a frame with a joint enlarged. `bench` in the drawings is a first try.
2. **A darkroom in half a cellar.** Where does the new wall go, so that a 1.2 m table still fits and the door doesn't hit the sink? Double walls that open up where they meet, a door as a block, and a dimension that changes when the wall moves. `workshop` is a first try at such a plan.
3. **Stalls on a market square.** How many fit, if a fire engine needs 3.5 m to get through? Our own stall and cart in a symbol library, dragged onto the square, then copied in rows.
4. **A stove pipe through a wooden wall.** How big does the hole have to be, so that the wood stays far enough from the hot pipe? Rings with different fills and real holes in them, thick colours, a radius dimension.
5. **A table with a loose leg.** What size is the new tenon? A plain side view, and the joint enlarged in a frame beside it.

The first is the best: it asks three questions, and the program answers each with something the others here don't have side by side. Pictures of rows of copies (3) and of moving a wall (2) are untried at hand speed.
