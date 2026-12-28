"""Screen actions and voice lines for the PolyWog film.

Actions use plan/drive.py coordinates. Each shot allows for a short lead
before the first spoken word and a tail after the last action or word.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Shot:
    name: str
    words: str
    actions: str = ""
    view: str = "full"
    action_at: float = 0
    tail: float = 0.9
    hold_from: tuple[str, float] | None = None


INTRO = [
    Shot("01a", "The hens have been in the seed bed again. I'll draw a wire cover that lifts off in one piece.",
         "move:606,206 wait:0.35 move:755,237 move:866,424", "hero", 1),
    Shot("01b", "This is Polywog one point nine four, for the Amiga, from nineteen ninety-five.",
         "move:733,454 move:542,468 move:418,463", "hero", 0.4, 1.4),
]

BUILD = [
    Shot("02a", "I start with an icosahedron, under Polyhedra. That's twenty triangular faces.",
         "menu:330,79", action_at=0.7),
    Shot("02b", "With Edge Length selected, I enter sixty. I'll count each unit as one centimeter.",
         "click:545,365 key:Right,Right,Right,Right,Right,Right,Right,Right,ctrl+u,6,0,period,Return move:597,398",
         "dimension", 0.5, 1.1),
    Shot("02c", "That's the size of the starting triangles. The cover will come out a little over a meter across.",
         "click:424,426", action_at=0.2),
    Shot("03a", "I switch to Front and turn the grid off. Then I use Zoom All to fit the solid to the window.",
         "click:74,384 click:80,431 wait:0.25 menu:246,40", action_at=0.25),
    Shot("03b", "Fake Three D tips the drawing just enough to see which edges run behind the others.",
         "click:160,400 move:283,444", action_at=0.35),
    Shot("04a", "There are too few joints for a round cover yet. Under Operations, I choose Frequency Tessellation.",
         "menu:478,79", action_at=3.3),
    Shot("04b", "I set the frequency to two. That will divide each big triangle into four.",
         "click:614,382 key:BackSpace,2 move:658,419", "frequency", 0.4, 0.6),
    Shot("04c", "There go the new edges. The count at the bottom goes from twenty faces to eighty.",
         "key:Return wait:0.8 move:305,630", action_at=0.2),
    Shot("04d", "Forty-two joints in all.", view="counts", tail=0.7,
         hold_from=("04c", 1.9)),
    Shot("05a", "Those little triangles still lie on the old flat faces.",
         "move:355,184 move:476,155", action_at=0.45),
    Shot("05b", "I choose Normalize All Vertices. That puts the joints at the same distance from the center.",
         "menu:466,143 move:335,194", action_at=0.35),
    Shot("05c", "See how the joints between the old corners have moved outward.",
         "move:461,121 move:530,139 move:559,78", "round", 0.5),
    Shot("06a", "I only need the upper half. Back in Front, with Fake Three D off, the center mark gives me the level of the bed.",
         "click:160,400 menu:246,40 move:611,318", action_at=1.0),
    Shot("06b", "I turn off Require All Verts. Now a face comes away if any of its joints is selected.",
         "menu:185,246", action_at=0.45),
    Shot("06c", "With Area Select, I box the joints below the center line. I leave the row on the line in place.",
         "click:74,275 move:320,342 down:1 move:900,555 up:1", action_at=0.2, tail=0.8),
    Shot("06d", "Erase takes out seventeen joints and forty-four faces. That leaves the cover open underneath.",
         "menu:185,91 move:302,479", action_at=0.3, tail=1.2),
    Shot("07a", "Four joints around the rim still sit a little high. I box the whole bottom band, wide enough to catch them all.",
         "move:320,231 down:1 move:900,340 up:1", action_at=3.0),
    Shot("07b", "The console shows twelve selected.", view="console", tail=0.8),
    Shot("07c", "I switch to Top and choose Flatten under Operations. That takes the height out of the twelve selected joints.",
         "click:74,400 wait:1.1 menu:465,156", action_at=0.45),
    Shot("07d", "Back in Front, the rim sits flat. The crown is still up where it belongs.",
         "click:74,384 wait:1.2 key:Escape move:326,326", action_at=0.35),
    Shot("07e", "The rim can sit right down on the bed frame.",
         "move:486,327 move:724,327 move:863,327", "rim", 0.4),
    Shot("08a", "From Top, I can measure between two opposite joints. I shut off Snap and press Shift R to show the reference line.",
         "click:74,400 wait:1.0 click:182,431 wait:0.5 key:shift+r", action_at=0.25),
    Shot("08b", "I choose Ref Line, then double-click each of those opposite joints to fasten an end to it.",
         "click:74,353 double:473,503 wait:0.6 double:746,133 move:838,94", action_at=0.45),
    Shot("08c", "Up in the corner, it's a hundred and two centimeters, near enough.",
         view="span", tail=0.9),
    Shot("08d", "That's the outside span across those two joints.",
         "move:746,133 move:473,503", action_at=0.5),
    Shot("09a", "I put the ruler away and bring back the tilted view.",
         "key:shift+r click:74,384 click:160,400 menu:246,40", action_at=0.15),
    Shot("09b", "In the Object List, I click Name and call it Cloche.",
         "click:284,612 click:532,396 key:Right,Right,Right,ctrl+u type:Cloche key:Return",
         action_at=0.2),
    Shot("09c", "Under Project, I save it as an N F F file. This one keeps the object name with the mesh.",
         "click:540,41 menu:132,104 click:257,529 type:Drawings:cloche.nff move:382,559",
         action_at=0.3, tail=0.5),
    Shot("09d", "Twenty-five joints and thirty-six triangular panels.",
         "click:160,553 move:245,662", action_at=0.25, tail=1.3),
]

REOPEN = [
    Shot("10a", "Here is a fresh start. Under Project I choose Load from N F F and open the file I just saved.",
         "menu:132,40 click:257,529 type:Drawings:cloche.nff click:160,553", action_at=1.1),
    Shot("10b", "I pick Cloche in the Object List and bring back Front, Fake Three D, and Zoom All.",
         "click:145,673 click:540,41 click:80,431 click:74,384 click:160,400 menu:246,40",
         action_at=0.25, tail=1.0),
    Shot("10c", "There's the open bottom and the level rim. Each edge marks a length of wire.",
         "move:855,425 move:734,454 move:551,468 move:351,425", "hero", 0.4),
    Shot("10d", "I can set the cover down on the frame and lift the whole thing when I need to get at the bed.",
         "move:327,373 move:327,233", "hero", 0.8, 2.1),
]

SHOTS = INTRO + BUILD + REOPEN
