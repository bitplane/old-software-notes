"""Timing and crop rectangles shared by the recording and edit."""

# Film time in seconds. The opening shot is recorded at the end of the same take.
END = 301.0
VIEWS = {
    "full": (0, 0, 640, 400),
    "sheet": (73, 48, 555, 347),
    "status": (71, 0, 565, 316),
    "command": (71, 0, 386, 216),
    "roof": (131, 51, 270, 182),
    "holes": (142, 109, 251, 253),
    "upper": (138, 104, 255, 135),
    "width": (137, 246, 260, 144),
    "height": (77, 53, 312, 312),
    "notes": (243, 68, 381, 250),
    "corner": (110, 257, 216, 118),
}

