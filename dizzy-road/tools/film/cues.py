"""Picture, narration and timed keyboard cues for the springhouse film."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Cue:
    name: str
    seconds: int
    view: str
    note: str
    words: str
    actions: tuple


def shot(name, seconds, view, note, words, *actions):
    return Cue(name, seconds, view, note, words, actions)


CUES = [
    shot("opening", 14, "map", "",
         "The lane needs to get around that old stone springhouse. Before the gravel goes down, I want a stake on either side, and I want to know which one stands lower."),
    shot("controls", 15, "inputs", "Control points  ·  point, northing, easting, elevation, description",
         "This is Dizzy, for DOS, from nineteen ninety-four. I've got five points in a plain text file. The first point has a starting elevation. I leave the others for the road profile to settle.",
         (1.8, "!TYPE SPRING.ASC")),
    shot("sequence", 16, "inputs", "Horizontal sequence  ·  80 ft straight, 60 ft radius left turn, 90 ft straight",
         "The order they go in is over here in the sequence. Two is where the bend starts. The minus sign tells Dizzy to use point three as the center of the circle. Four is where we come out of the bend.",
         (0.5, "!TYPE SPRING.SEQ")),
    shot("profile", 11, "inputs", "Vertical profile  ·  station, tangent elevation, curve length",
         "Here's the grade up the middle. We start on a five percent climb. A sixty-foot vertical curve, centered at one plus twenty, eases us onto the level.",
         (0.10, "!CLS"), (0.65, "!TYPE SPRING.PVI")),
    shot("slopes", 15, "slopes", "Cross slopes  ·  side −1 is left  /  side 1 is right",
         "The slope file is for the grade across the lane. On the approach, both sides fall away from the middle. From a hundred feet to a hundred and forty, the right side starts to come up.",
         (0.25, "!TYPE SPRING.SUP")),
    shot("open", 14, "startup", "Open SPRING.ASC and select line 1 of SPRING.SEQ",
         "I'll open the coordinate file, use the first line of the sequence, and give it the profile name. Dizzy picks up the slope file with the same name.",
         (0.15, "!CLS"), (1.0, "!DIZZY"), (3.3, "!SPRING.ASC"), (6.5, "!1"),
         (7.9, "Return"), (9.1, "!SPRING")),
    shot("defaults", 10, "startup", "Centerline setup  ·  first new point 6  /  station 0+00  /  offsets 0",
         "The first free point number is six. I'll start the stationing at zero and leave both offsets at zero for the middle.",
         (3.15, "Return"), (5.0, "Return"), (6.8, "Return"), (8.4, "Return")),
    shot("middle-odd", 11, "menu", "O  ·  Odd stations",
         "O is for an odd station. I'll ask for one plus twenty. That's a hundred and twenty feet along the road, measured around the bend.",
         (1.35, "o"), (4.0, "!120")),
    shot("middle-start", 8, "menu", "Centerline  ·  points 6 and 7",
         "There's point six. I'll put one at the start, too. An empty Enter takes me back to the menu.",
         (2.8, "!0"), (6.5, "Return")),
    shot("middle-batch", 13, "batch", "A  ·  Interval 50  /  First station 1  /  Last station 265",
         "I'll press A. That gives me the rest at fifty-foot intervals. I start the range at one, since the start stake is already in. Two hundred and sixty-five takes in the far end.",
         (0.65, "a"), (3.2, "!50"), (6.0, "!1"), (10.0, "!265")),
    shot("junctions", 13, "batch", "Curve junctions  ·  0+80.00 and 1+74.25",
         "See how it puts in the beginning and end of the curve, at eighty and one seventy-four? Those are handy marks to have when you're out there with the stakes.",
         (11.5, "Return")),
    shot("left-offset", 11, "params", "C, H  ·  Horizontal offset −8 ft",
         "I'll change the horizontal offset to minus eight. That puts the stakes eight feet to my left as I go up the lane.",
         (0.6, "c"), (2.0, "h"), (3.4, "!-8")),
    shot("slope-offset", 12, "params", "V, then type S and press Enter  ·  Use the cross slope",
         "In the vertical offset I type S. That tells Dizzy to use the cross slope at the station and on the side I'm staking.",
         (2.4, "v"), (3.8, "!S")),
    shot("left-odd", 11, "menu", "Inside edge  ·  point 16 at 1+20",
         "Let's have one plus twenty again. Point sixteen, eight feet left. I'll put in the start of that edge as well.",
         (0.45, "e"), (1.2, "o"), (2.5, "!120"), (7.9, "!0"), (9.8, "Return")),
    shot("left-batch", 9, "batch", "Inside edge  ·  50 ft intervals and alignment breaks",
         "Then I use the same fifty-foot intervals down the left edge. It'll pick up the curve junctions again.",
         (0.35, "a"), (1.45, "!50"), (3.0, "!1"), (4.45, "!265"), (8.0, "Return")),
    shot("right-offset", 10, "params", "C, H  ·  Horizontal offset 8 ft  /  Vertical offset S",
         "Now I change minus eight to plus eight and leave the slope setting alone. Same stations on the right.",
         (0.35, "c"), (1.65, "h"), (3.0, "!8")),
    shot("right-odd", 11, "menu", "Outside edge  ·  point 26 at 1+20",
         "One plus twenty is point twenty-six this time. That gives me a pair I can compare across the road. I'll put in the start here, too.",
         (0.25, "e"), (0.95, "o"), (1.85, "!120"), (8.7, "!0"), (10.3, "Return")),
    shot("right-batch", 10, "batch", "Outside edge  ·  the same 50 ft intervals",
         "I'll finish the right edge with the same interval. Now I've got the start, the far end, and the bend marked on both sides.",
         (0.2, "a"), (1.05, "!50"), (2.0, "!1"), (3.15, "!265"), (8.8, "Return")),
    shot("export-offsets", 8, "params", "Export the centerline  ·  Reset H and V to zero",
         "Back to zero on both offsets. I want these exports to describe the middle of the road.",
         (0.4, "c"), (1.65, "h"), (2.55, "!0"), (3.85, "v"), (4.8, "!0"), (7.2, "e")),
    shot("point-list", 12, "export", "T, P  ·  SPRING.PL5  /  N for the direct form",
         "The T D S menu writes a point list. Give it a name, then answer N for the direct form. The list goes with the coordinate file.",
         (1.0, "t"), (2.9, "p"), (4.6, "!SPRING"), (8.0, "n")),
    shot("road-file", 8, "export", "T, R  ·  SPRING.RD5",
         "Back in the same menu, R writes a road file. It can use the same name.",
         (0.5, "t"), (2.1, "r"), (4.8, "!SPRING")),
    shot("save", 12, "export", "G  ·  Write SPRING.RL     /     E  ·  Save SPRING.ASC and exit",
         "G writes the roadline for the Geodimeter. Then I leave with E, so Dizzy writes the stakes into my coordinate file.",
         (1.0, "g"), (3.0, "!SPRING.RL"), (7.0, "e")),
    shot("radius", 10, "roadline", "Geodimeter roadline  ·  Field 64 is the signed radius in feet",
         "Here's the roadline. That minus sixty is a sixty-foot radius on a left turn.",
         (0.15, "!CLS"), (0.75, "!TYPE SPRING.RL")),
    shot("readback", 8, "table", "Saved coordinates  ·  Point ID, northing, easting, elevation",
         "Here's the saved stake file. At one plus twenty, read the elevation just ahead of the station label.",
         (0.15, "!CLS"), (0.70, "!TYPE SPRING.ASC | MORE"), (4.0, "@saved-page-1")),
    shot("center-z", 5, "center-z", "Point 6  ·  Centerline elevation in feet",
         "The middle is one oh five point six two five."),
    shot("left-z", 5, "left-z", "Point 16  ·  Inside edge elevation in feet",
         "Left is one oh five point three eight five."),
    shot("page-two", 3, "table", "Space  ·  Advance to point 26",
         "",
         (0.5, "space"), (2.25, "@saved-page-2")),
    shot("right-z", 5, "right-z", "Point 26  ·  Outside edge elevation in feet",
         "Right is one oh five point seven oh five."),
    shot("section", 12, "section", "",
         "I plotted the saved points and the roadline. At that stake line, the right edge is thirty-two hundredths of a foot higher than the left."),
    shot("finish", 12, "fullplot", "",
         "Now I know which side is low in the turn, and I've got the places to put the stakes."),
]

REOPEN = [
    "!CLS", "!DIZZY", "!SPRING.ASC", "!1", "Return", "!SPRING", "Return",
    "Return", "Return", "Return", "c", "@reopened", "e", "e", "!EXIT",
]
