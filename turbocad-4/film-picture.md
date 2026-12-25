# The picture

A six-sided bench around an old tree, seen from above. The trunk is cut through, with dark red bark and three rings, and stands in a ring of brown dirt on a round patch of pale green grass. The seat is tan: three rows of boards on each of six sides, mitered where they meet. Dashed lines show what is under the seat, a leg set at every corner and a tie under the middle of every side. Three sizes stand below. At the upper right one corner is enlarged in a frame, with its angle. Below that are the lumber list and the leg set from the end, on two gray stones. Along the bottom lies one eight-foot board with its cuts. The design, the drawing and the wording are our own.

One inch on the sheet is a foot. Positions are inches in the drawing, x to the right, y up. The tree stands at 45,60, the page is 132 by 102.

| Part | Place and size |
|---|---|
| Trunk | circle, 60 around at first, then scaled by 1.2 to 72 around |
| Rings | circles with radius 10, 7, 4 and 1.5, the first one filled with a lighter wood |
| Dirt | solid fill from a circle of 16.6 to the bark, the trunk is its hole |
| Grass | circle with radius 41, sent to the back |
| Seat, bottom side | rows with their inner edges 17.5, 23.5 and 29.5 from the middle, each 5.5 deep |
| Copies | 6 sets, 60 degrees apart, around 45,60 |
| Leg set at the right corner | bearer from 65.25 to 84.25, 3.5 wide, a post 3.5 square at each end |
| Tie | 3.5 wide, from y 26 to 41.5 |
| View CORNER | from 48.2,80.4 to 68.2,99.4, shown in a frame from 90,57 to 130,95, so twice as large |
| Cutting board | 96 by 5.5, from 3,1 |
| Leg set from the end | light gray stones, posts 13, bearer 3.5, boards 1.5 |

# The sums

T is the tangent of 30 degrees. A board whose outer edge is a inches from the middle of the tree has a long edge of 2 x a x T, or 1.1547 x a. `geo.py` works all of it out.

| Question | Sum |
|---|---|
| Trunk, as guessed | 60 / 3.1416 = 19.1 across |
| Trunk, as measured | 72 / 3.1416 = 22.9 across, called 23 |
| Scale | 72 / 60 = 1.2 |
| Gap to the bark at first | 15.5 - 9.5 = 6 |
| Gap with the thicker trunk, before the change | 15.5 - 11.5 = 4, so the seat moves out 2 |
| Gap after | 17.5 - 11.5 = 6 |
| Seat depth | 3 x 5.5 + 2 x 0.5 = 17.5 |
| Long edges at first | outer edges at 21, 27 and 33: 24 1/4, 31 3/16, 38 1/8 |
| Long edges after | outer edges at 23, 29 and 35: 26 9/16, 33 1/2, 40 7/16 |
| Angle at the ends | 360 / 6 = 60 on the drawing, so 90 - 60 = 30 on the saw |
| Whole bench | 70 from side to side, 80.8 from corner to corner |
| Seat height | 13 post + 3.5 bearer + 1.5 board = 18 |
| Seat boards | 6 x 3 = 18 |
| One side from one 2x6, middle board turned | 94.7 of 96 with four 1/8-inch saw cuts at a slant, 1.3 over |
| The same with no board turned | 101.0, too long |
| Leg set | bearer 19 + 2 posts of 13 = 45 |
| Two leg sets from one 4x4 | 90 + 5 cuts = 90.6 of 96, so 3 for six sets |
| Ties | 6 x 15.5 + 6 cuts = 93.75 of 96, so 1 |
| Lumber | 6 of 2x6, 3 of 4x4, 1 of 2x4, all 8 feet: 10 pieces |
| Bearer to bark | 20.25 - 11.5 = 8.75 |
| Bearer under the outer corner | it ends at 39.25, the corner is at 40.41. There the seat is 1.16 x 1.73 = 2.0 wide on each side of the joint, and the bearer needs 1.75 |

# Putting it together

The six leg sets go around the trunk first, each on two flat stones. Every side is made up on the bench, three boards on one tie, and is set down on two bearers and screwed from above. A bearer is 3.5 wide and the joint runs down the middle of it, so each side has 1.75 to rest on. Nothing has to pass over the tree, and any side can be unscrewed and lifted off.

# Sources

- Gap to the bark: "How to build a bench around a tree" says at least 3 to 6 inches, and a seat near 18 inches high and 16 to 20 deep. It also says to cut no root thicker than about 2 inches. https://dgfloors.com/how-to-build-a-bench-around-a-tree/
- Fine Woodworking, "Build a Bench Around a Tree": two or three inches more for a tree that grows fast, supports 17 inches tall, ends cut at 30 degrees. https://www.finewoodworking.com/project-guides/beginner-projects/build-a-bench-around-a-tree
- Seat height: ADA Standards 903.5, 17 to 19 inches. The 17.5 depth is less than 903.3 asks (20 to 24), so this isn't an accessible bench and the film doesn't say so.
- Roots: Oklahoma State HLA-6429. Many feeding roots are in the top 3 to 6 inches, and cutting large roots near the trunk weakens the tree. That's why the legs stand on stones.
- Lumber: NIST PS 20-20, table 3. A dry 2x6 is 1 1/2 by 5 1/2, a 2x4 is 1 1/2 by 3 1/2, a 4x4 is 3 1/2 square.
- No source: 6 inches exactly, the half-inch gaps, the length of the bearers and ties, the stones. They're this drawing's own.
- Not worked out: how much weight the seat carries. The outside board spans about 40 inches with a tie at the middle that doesn't reach the ground. The film makes no claim about it.
