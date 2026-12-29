"""Timed pointer moves and framing for the 1024 × 768 capture."""

MAIN = (120, 30, 800, 522)
PIECES = (550, 68, 362, 482)
WRAPS = (222, 348, 124, 278)
POCKET_PANEL = (452, 234, 456, 326)
POCKET_FIELDS = (452, 340, 280, 322)
SETUP = (285, 214, 454, 330)
PRINT = (4, 20, 1016, 720)
CONFIRM = (332, 272, 362, 214)
POCKET_LINE = (210, 176, 452, 246)
STYLE = (302, 276, 449, 338)

# A crop can change partway through a shot. Times are seconds from the start
# of the shot. The action names are implemented in capture.py.
SHOTS = [
    ("01-hook", [(0, PIECES)], [
        (1.15, "move", 803, 459), (4.1, "move", 648, 459),
    ]),
    ("02-intro", [(0, (324, 100, 380, 546)), (10.60, MAIN)], [
        (8.85, "move", 510, 223), (9.95, "click", 510, 223),
    ]),
    ("03-apron", [(0, MAIN)], [
        (0.75, "move", 245, 430), (1.55, "click", 245, 430),
        (3.1, "move", 304, 490), (4.8, "move", 304, 517),
    ]),
    ("04-pieces", [(0, MAIN), (0.75, (542, 65, 370, 296))], [
        (0.7, "move", 798, 208), (3.0, "move", 690, 332),
        (6.0, "move", 777, 332),
    ]),
    ("05-length", [(0, WRAPS)], [
        (0.35, "move", 325, 490), (1.2, "click", 325, 490),
        (2.55, "keys", "Prior"), (3.05, "keys", "Up", "Up"),
        (3.85, "keys", "Return"), (5.4, "move", 301, 490),
    ]),
    ("06-width", [(0, WRAPS), (3.13, MAIN), (6.55, WRAPS)], [
        (0.55, "move", 325, 517), (1.25, "click", 325, 517),
        (2.6, "keys", "Up", "Up"), (3.5, "keys", "Return"),
        (6.4, "move", 768, 280),
    ]),
    ("07-patch", [(0, POCKET_PANEL)], [
        (0.6, "move", 473, 285), (1.65, "click", 473, 285),
        (3.9, "move", 647, 436),
    ]),
    ("08-height", [(0, POCKET_FIELDS)], [
        (0.4, "move", 539, 496), (1.25, "click", 539, 496),
        (2.2, "keys", "Down", "Down", "Down", "Down"),
        (3.35, "keys", "Return"), (4.1, "move", 508, 496),
    ]),
    ("09-width", [(0, POCKET_FIELDS), (5.25, POCKET_PANEL)], [
        (0.45, "move", 539, 517), (1.1, "click", 539, 517),
        (2.0, "keys", *("Down",) * 8), (3.8, "keys", "Return"),
        (5.8, "move", 637, 496), (7.2, "move", 711, 497),
    ]),
    ("10-bellows", [(0, POCKET_PANEL)], [
        (0.2, "move", 473, 330), (1.05, "click", 473, 330),
        (3.4, "move", 538, 504), (6.6, "move", 647, 419),
        (7.75, "move", 647, 499), (10.2, "move", 666, 455),
    ]),
    ("11-flap", [(0, POCKET_PANEL)], [
        (0.35, "move", 479, 462), (6.85, "move", 622, 455),
        (8.25, "move", 791, 480), (9.3, "save_screen", "apron-working.png"),
    ]),
    ("12-print", [(0, MAIN), (2.15, SETUP), (9.1, PRINT)], [
        (0.45, "move", 166, 103), (1.3, "click", 166, 103),
        (3.0, "move", 500, 435), (5.0, "move", 638, 434),
        (6.0, "click", 638, 434), (7.15, "move", 596, 518),
        (7.9, "click", 596, 518), (9.2, "collect_native"),
        (10.2, "move", 150, 78),
    ]),
    ("13-portrait", [(0, PRINT)], [
        (0.85, "click", 150, 78), (3.25, "move", 512, 168),
        (4.45, "move", 512, 590), (6.7, "move", 950, 650),
    ]),
    ("14-seams", [(0, POCKET_LINE)], [
        (0.3, "move", 240, 232), (2.7, "move", 260, 232),
        (5.15, "move", 249, 220), (8.4, "move", 298, 270),
        (10.3, "move", 397, 270),
    ]),
    ("15-landscape", [(0, PRINT), (4.85, SETUP)], [
        (3.05, "move", 468, 45), (4.2, "click", 468, 45),
        (6.05, "move", 500, 435), (7.05, "move", 638, 466),
        (7.85, "click", 638, 466), (9.05, "move", 596, 518),
        (9.75, "click", 596, 518),
    ]),
    ("16-one-sheet", [(0, PRINT), (3.8, (4, 22, 598, 336))], [
        (1.0, "move", 878, 615), (3.2, "move", 60, 46),
        (7.5, "move", 513, 45),
    ]),
    ("17-pocket-confirm", [(0, PRINT), (1.8, CONFIRM)], [
        (0.9, "click", 514, 45), (2.4, "move", 396, 379),
        (4.1, "move", 376, 395), (6.3, "move", 415, 446),
        (7.25, "click", 415, 446), (8.2, "collect_print", "POCKET", 1),
    ]),
    ("18-patterns", [(0, PRINT)], [
        (0.35, "move", 55, 78), (1.45, "click", 55, 78),
        (4.15, "move", 589, 298), (6.5, "move", 536, 693),
        (8.25, "move", 514, 45),
    ]),
    ("19-twelve", [(0, PRINT), (1.25, CONFIRM), (5.6, PRINT)], [
        (0.55, "click", 514, 45), (2.25, "move", 378, 389),
        (4.05, "move", 514, 446), (5.05, "click", 514, 446),
    ]),
    ("20-rotate", [(0, PRINT)], [
        (0.25, "move", 128, 54), (2.05, "move", 447, 375),
        (3.1, "click", 447, 375), (4.1, "move", 231, 45),
        (5.25, "click", 231, 45), (7.2, "move", 150, 355),
        (8.7, "move", 775, 380),
    ]),
    ("21-move-body", [(0, PRINT)], [
        (0.5, "move", 490, 335), (2.4, "drag", 490, 335, 295, 4),
        (5.35, "move", 860, 500), (6.25, "click", 860, 500),
        (7.8, "move", 550, 633),
    ]),
    ("22-move-strip", [(0, PRINT)], [
        (0.8, "click", 550, 633), (2.35, "drag", 550, 633, 513, 8),
        (6.25, "move", 90, 515), (7.22, "click", 90, 515),
        (8.3, "move", 566, 585),
    ]),
    ("23-grid", [(0, PRINT)], [
        (0.45, "move", 141, 110), (1.85, "move", 902, 110),
        (3.0, "move", 902, 690), (5.1, "move", 59, 45),
        (7.6, "move", 514, 45),
    ]),
    ("24-nine", [(0, PRINT), (1.6, CONFIRM), (7.5, PRINT)], [
        (0.95, "click", 514, 45), (3.1, "move", 380, 393),
        (5.0, "move", 415, 446), (6.55, "click", 415, 446),
        (7.85, "collect_print", "APRON", 9),
        (9.15, "move", 382, 302), (10.55, "move", 643, 503),
    ]),
    ("25-style-tab", [(0, PRINT)], [
        (0.5, "move", 248, 78), (2.0, "click", 248, 78),
        (4.0, "move", 467, 513), (6.25, "move", 663, 401),
    ]),
    ("26-style-detail", [(0, STYLE)], [
        (0.45, "move", 609, 392), (2.0, "move", 609, 406),
        (3.9, "move", 609, 427), (6.6, "move", 609, 453),
    ]),
    ("27-style-print", [(0, PRINT), (2.05, CONFIRM), (6.7, PRINT)], [
        (0.25, "move", 514, 45), (1.25, "click", 514, 45),
        (3.05, "move", 415, 446), (5.0, "click", 415, 446),
        (6.2, "collect_print", "STYLE", 1),
        (7.05, "move", 567, 45), (8.15, "click", 567, 45),
    ]),
    ("28-finish", [(0, PIECES)], [
        (0.35, "move", 733, 202), (2.75, "move", 720, 332),
        (4.15, "move", 629, 456), (8.1, "move", 795, 501),
    ]),
]

# The opening insert was photographed at the end of the same take.
RECORD_ORDER = SHOTS[1:] + SHOTS[:1]
