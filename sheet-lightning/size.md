# Sheet Lightning 3.60: how big it is, and how long a film should be

**One film is worth it, about 5 minutes.** Nothing else we've filmed ends with a page that the viewer can print, cut out and roll up, and here the page comes straight out of the program.

## Counts

- 8 menus, 3 pages of commands on the left with 11 each, and a screen for parameters with about 30 buttons
- 7 kinds of cross section, 5 ways to join pieces
- a manual of 5,000 lines, and about 90 designs of the maker
- 2 pieces at most in what it exports without a key

| Must show | Worth showing | Leave out |
|---|---|---|
| the room, and F5 for typed numbers | match up: yes or no | plotter and printer menus |
| a pipe, and a branch at an angle | a segmented bend, which can be drawn but not exported | robots, welding, face data |
| one end made smaller | turning the seam to the back | colours, sound, menu texts |
| the cut, and one piece by itself with its hole | the same can with another diameter, in the parametric half | oblique pieces, since they can't be exported |
| the flat pattern | an adapter from square to round | regular pieces with many sides |
| the page, printed, cut out and rolled up | | |

## Times

The practice piece is `drawings/CAN`, a small watering can: a pipe, and a cone that leaves it at an angle. `tools/can.sh` does it at about the speed of a hand.

- **First try, by feeling our way, and right.** It took about 10 minutes, most of it to find out how the cross behaves when `ORTHOG` is off.
- **Second, third and fourth try, wrong.** The spout came out as wide as the body, although the default was set to 26 and "Match Up Element" was answered with No. The reason is the switch `Match`, `Copy Face`, which is On after each start. In the second try `SECTION` also took hold of the body and shrank it to 14.
- **Fifth try, 199 seconds, and right.** The body was there after 29 seconds, the spout after 120, its thin end after 156, saved 160, cut 166, exported 175, and the pattern on the screen at 199. The design is the same as that of the first try to the last digit. The spout takes so long because the script looks for the arrow again and again. A hand would need half of it.

So the can and its page take 3 minutes without a word of explanation. With changing a size and the printed page, 5 minutes should do.

## The paper pattern

`pictures/can-page.svg` is the page for `drawings/CAN.GRD` in full size, made from `CANF.HGL` by `tools/page.py`. It fits on A4, 188.5 by 174.2 mm. There's a ruler of 100 mm at the bottom, to check the printer. All in mm:

| What meets | On paper | Should be |
|---|---|---|
| top edge of the body, and its own circle | 188.496 | π · 60 = 188.496 |
| edge of the spout, and the hole in the body | 73.612 and 73.531 | the same. 0.08 apart, less than the line is wide |
| small end of the spout | 43.982 | π · 14 = 43.982 |
| the two straight sides of the spout | 49.525 and 49.525 | the same |

The spout by hand: it narrows by 6 in radius over 90, so the slope is √(90² + 6²) = 90.200. Its ring has the radii 13 · 90.200 / 6 = 195.43 and 7 · 90.200 / 6 = 105.23, and an angle of 360 · 6 / 90.200 = 23.95 degrees.

The pattern has no overlap. Add a strip of 8 mm to one side of each before cutting, or tape the seams from behind.

## Subjects that would suit it

All have two pieces at most, so that they can be exported, and all fit on A4.

- **A watering can for seedlings.** Tried as `CAN`, and its spout ends at 105 when the rim is at 120, so it can't be filled to the top. How long must the spout be to reach the rim? The other half of the program can change the length and give a new page.
- **A funnel for a rain gauge.** A cone on a tube. If the opening has four times the area of the tube, 10 mm in the tube is 2.5 mm of rain. How wide must the cone be, and what does it look like flat?
- **A squirrel guard for the post of a bird table.** A shallow cone with a hole. How big a round sheet does it take, and how much has to be cut out for the slope?
- **A hood for the dust of a bandsaw.** From a slot of 70 by 30 to a hose of 32. Nobody can guess that pattern, and it's the program's best one.
- **A scoop for chicken feed.** A pipe cut off at a slant with a thin handle at an angle. Where does the handle's hole go, before the sheet is rolled?

## What looks good

A blue room with a tiled floor and a red wire pipe in it, in 640 by 480. The outline of a box follows the cross, and shows at once where in space it is. The cut looks best: the wires inside the pipe vanish, and the branch turns another colour. Then the page. Hands with scissors are outside of what we can film, so the end would be the page itself, or the pattern bending into the pipe, drawn by us.
