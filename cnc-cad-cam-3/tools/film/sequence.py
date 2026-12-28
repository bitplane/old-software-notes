"""The narration, framing, and guest input for each beat in the take."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Beat:
    name: str
    view: str
    words: str
    actions: tuple = ()
    minimum: float = 0


# Each action starts at its offset from the beginning of the beat.
# Positions are relative to the current DOSBox-X client.
BEATS = (
    Beat("intro", "full",
         "This is C N C CAD CAM Package Three, for I B M P C DOS, from nineteen ninety-five. "
         "I'm drawing it in Trailblazer.",
         ((8.2, "move", 28, 80, 1.35),)),
    Beat("uprights", "full",
         "I'll lay the paddle sideways. This upright icon asks for an X. "
         "The first goes at zero, at the end of the neck.",
         ((2.3, "click", 26, 80), (5.9, "enter", "0"))),
    Beat("shoulder", "fields",
         "The tool stays on. Put the next upright at six. "
         "That's where the neck comes up to the full width of the blade.",
         ((2.3, "enter", "6"), (7.0, "move", 297, 242))),
    Beat("horizontal", "full",
         "For the blade edges I need the horizontal line. "
         "This one takes a Y. Down from the middle is minus three.",
         ((2.1, "click", 79, 80, 1.0), (6.5, "enter", "-3"))),
    Beat("neck-lines", "fields",
         "Now minus point seven five, and plus point seven five. "
         "That gives me an inch and a half for the neck.",
         ((1.7, "enter", "-.75"), (4.1, "enter", ".75"))),
    Beat("blade-width", "full",
         "Then plus three for the far edge. From one outside line to the other, that's six inches.",
         ((1.4, "enter", "3"), (4.0, "move", 402, 291), (6.6, "move", 402, 188, 1.1))),
    Beat("circle", "full",
         "The tip comes from a circle. I'll set its center at X twenty-one, "
         "right on the middle at Y zero.",
         ((2.5, "click", 131, 80, 1.05), (5.7, "enter", "21"), (8.0, "enter", "0"))),
    Beat("radius", "fields",
         "For the radius, give it three. That's half the blade width.",
         ((2.3, "enter", "3"),)),
    Beat("contacts", "tip",
         "The circle touches both outside lines. Its farthest point is at twenty-four inches. "
         "That sets the length of the pattern.",
         ((0.1, "move", 520, 208, 0.85), (2.2, "move", 553, 188),
          (4.1, "move", 604, 240), (8.4, "move", 555, 291))),
    Beat("pencil", "full",
         "So far I've got a set of guides. The pencil lets me pick a route through them. "
         "I'll start at the bottom left, where the neck ends.",
         ((3.3, "click", 27, 212, 1.45), (8.3, "click", 195, 253))),
    Beat("lower-neck", "full",
         "Follow the bottom edge of the neck to the next upright. "
         "Then turn down the shoulder to the edge of the blade.",
         ((3.2, "click", 297, 253), (7.0, "click", 297, 291))),
    Beat("tangent", "full",
         "I want to go straight to the circle. Pick its lower side, "
         "a little to the right of where it touches the edge. Trailblazer finds the joint.",
         ((3.4, "move", 545, 291, 1.25), (7.9, "click", 589, 274))),
    Beat("direction", "controls",
         "There's a little circle beside the arrows now. The next move can go around the tip. "
         "Click the curved arrows until the lower one is blue. That's counterclockwise.",
         ((1.7, "move", 149, 211, 1.15), (8.7, "click", 119, 211))),
    Beat("arc", "tip",
         "From the bottom, counterclockwise takes me around the right half. "
         "Pick just to the right of the top contact. There it goes.",
         ((2.4, "move", 601, 240, 1.0), (7.2, "click", 573, 192))),
    Beat("upper-shoulder", "full",
         "Come back along the upper edge of the blade. At that six-inch upright, turn in to the neck.",
         ((3.0, "click", 297, 188, 1.35), (7.2, "click", 297, 227))),
    Beat("close", "full",
         "Go back to the end of the neck, and come down to the point where I started. "
         "That's one trip around the whole pattern.",
         ((2.5, "click", 195, 227), (5.4, "click", 195, 253))),
    Beat("save-icon", "full",
         "I'll keep that. The disk opens the file panel.",
         ((2.5, "move", 132, 243),), 4.5),
    Beat("open-save-panel", "", "",
         ((0.0, "click", 132, 243, 0.12), (0.85, "press", "Escape"),
          (1.35, "refresh")), 1.7),
    Beat("save", "file",
         "I'll call it Paddle. Click Save. That keeps the guides and the path together, "
         "and writes the moves out as code.",
         ((2.0, "type", "PADDLE"), (3.3, "click", 80, 310))),
    Beat("hand", "full",
         "Now the hand opens the exit panel. Choose C N C Transedit to look at the file it just wrote.",
         ((1.6, "click", 137, 278), (4.9, "move", 81, 390, 0.8))),
    Beat("file-list", "list",
         "There's Paddle dot C N C in the list. F six opens the editor. "
         "Press Enter to load the file that's already named.",
         ((5.1, "press", "F6"), (8.2, "press", "Return"), (8.7, "layout", "code"))),
    Beat("code-straight", "code",
         "The straight run goes out to X twenty-one, Y minus three. That's the bottom of the arc.",
         ((0.2, "press", "Down"), (0.7, "press", "Down"), (1.2, "press", "Down"),
          (1.7, "press", "Down"))),
    Beat("code-arc", "code",
         "The next line says G oh three. That's counterclockwise, coming back to the same X, "
         "at Y plus three. J three puts the center three inches above the start of that move.",
         ((1.2, "press", "Down"), (10.5, "press", "End"))),
    Beat("code-close", "code",
         "The straight moves take it home. There's X zero and Y minus point seven five again. "
         "That's the corner I started from.",
         ((0.3, "press", "Home"), (0.7, "press", "Down"), (1.1, "press", "Down"),
          (1.5, "press", "Down"), (2.1, "press", "Down"))),
    Beat("leave-editor", "", "",
         ((0.0, "press", "Escape"), (0.45, "press", "e"), (1.0, "layout", "list")), 1.5),
    Beat("reopen", "list",
         "Back at the list, leave Paddle selected and press F nine for the drawing.",
         (), 5.5),
    Beat("open-source", "", "",
         ((0.0, "press", "F9"), (1.15, "layout", "full")), 1.7),
    Beat("source", "full",
         "Here's the drawing again. The blue guides give me the whole circle. "
         "The green route keeps just the half I need.",
         ((3.0, "move", 508, 238, 1.4), (7.0, "move", 598, 242, 1.15))),
    Beat("finish", "outline",
         "The round end meets both long sides without a corner. "
         "I've got the full-size pattern for my blank.",
         ((0.2, "move", 554, 189), (2.4, "move", 603, 239),
          (4.6, "move", 554, 290), (7.1, "move", 318, 322, 1.25)), 10.0),
    Beat("preview", "title",
         "I need a full-size pattern for a canoe paddle. It's got a narrow neck "
         "to mark where the shaft goes, and a round end six inches across.",
         ((0.2, "move", 215, 231, 1.3), (4.0, "move", 285, 259, 1.2),
          (7.0, "move", 572, 283, 1.65)), 11.0),
)

FILM_ORDER = ("preview", *(beat.name for beat in BEATS if beat.view and beat.name != "preview"))
