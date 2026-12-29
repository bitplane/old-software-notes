"""Timed guest-pixel actions, grouped by narration cue."""

def field(x, y, value):
    return ("click", x, y, "key", "Home", "key", "shift+End", "type", value)


ACTIONS = {
    "01-rocker": [
        (1.4, ("move", 360, 234)),
        (5.3, ("move", 287, 320)),
        (8.1, ("move", 146, 373)),
    ],
    "02-intro": [
        (0.8, ("move", 185, 161)),
        (5.5, ("move", 116, 123)),
    ],
    "03-snap": [
        (1.0, ("move", 208, 171)),
        (3.7, ("move", 114, 171)),
        (6.8, ("click", 610, 120)),
    ],
    "04-tool": [
        (0.8, ("move", 606, 195)),
        (2.2, ("click", 620, 211)),
        (4.4, ("click", 30, 454)),
    ],
    "05-preview": [
        (1.0, ("click", 211, 123)),
        (2.7, ("move", 67, 123)),
        (6.2, ("click", 67, 123)),
    ],
    "06-clockwise": [
        (1.8, ("click", 355, 267, "move", 355, 123)),
        (4.6, ("click", 355, 123)),
        (5.7, ("click", 211, 411, "move", 355, 411)),
        (8.7, ("click", 355, 411)),
        (9.4, ("click", 67, 267, "move", 67, 411)),
        (12.0, ("click", 67, 411)),
    ],
    "07-center": [
        (0.6, ("move", 211, 267)),
        (3.5, ("move", 155, 223)),
    ],
    "08-white": [
        (0.7, ("click", 310, 454)),
        (3.2, ("click", 67, 267, "move", 211, 267)),
        (6.0, ("click", 211, 267)),
    ],
    "09-fill": [
        (0.5, ("click", 211, 123, "move", 211, 267)),
        (2.1, ("click", 211, 267)),
        (3.3, ("click", 355, 267, "move", 211, 267)),
        (4.9, ("click", 211, 267)),
        (6.1, ("click", 211, 411, "move", 211, 267)),
        (7.8, ("click", 211, 267)),
    ],
    "10-save-block": [
        (1.8, ("click", 106, 27, "wait", 0.5, "click", 120, 82)),
        (5.4, ("type", "PINWHEEL", "click", 297, 225, "type", "Rocker pinwheel")),
        (9.3, ("click", 454, 322)),
    ],
    "11-layout": [
        (0.8, ("move", 261, 265)),
        (5.3, ("click", 89, 453)),
        (7.2, ("click", 275, 27, "wait", 0.55, "click", 305, 47)),
    ],
    "12-block-size": [
        (0.9, ("type", "12")),
        (2.3, field(266, 155, "12")),
        (4.5, ("move", 266, 192)),
        (5.6, field(266, 228, "4")),
    ],
    "13-dimensions": [
        (1.2, ("move", 266, 300)),
        (4.8, ("move", 266, 265)),
        (7.0, ("move", 477, 323)),
    ],
    "14-repeat": [
        (0.0, ("click", 190, 374)),
        (2.7, ("move", 91, 152)),
        (5.0, ("move", 168, 253)),
    ],
    "15-save-project": [
        (0.4, ("click", 19, 27, "wait", 0.65, "click", 66, 82)),
        (3.9, ("type", "ROCKER", "click", 297, 225, "type", "Rocker lap quilt")),
        (7.3, ("click", 454, 322)),
    ],
    "16-yardage-menu": [
        (1.1, ("click", 275, 27)),
        (2.6, ("click", 309, 118)),
        (4.3, ("click", 483, 119)),
    ],
    "17-yardage-settings": [
        (0.6, ("move", 272, 245)),
        (3.1, ("move", 272, 199)),
    ],
    "18-blue-red": [
        (0.0, ("click", 240, 293)),
        (2.1, ("move", 308, 141)),
        (5.0, ("move", 308, 205)),
    ],
    "19-white-total": [
        (0.5, ("move", 308, 271)),
        (3.2, ("move", 318, 141)),
        (6.0, ("move", 318, 205)),
        (8.2, ("move", 321, 269)),
    ],
    "20-print-yardage": [
        (0.9, ("click", 407, 377)),
        (2.9, ("click", 407, 219, "type", r"C:\YARDAGE.PS")),
        (5.8, ("click", 596, 202)),
        (8.5, ("click", 229, 378)),
    ],
    "21-select-patch": [
        (1.4, ("click", 333, 27, "wait", 0.5, "click", 372, 82)),
        (5.0, ("click", 58, 97)),
        (6.7, ("move", 95, 79)),
    ],
    "22-template-menu": [
        (0.2, ("click", 106, 27, "wait", 0.55, "click", 130, 119)),
        (4.1, ("move", 401, 170)),
    ],
    "23-seam": [
        (0.7, ("move", 295, 319)),
        (4.2, ("move", 393, 319)),
    ],
    "24-print-pattern": [
        (0.0, ("click", 247, 366)),
        (1.4, ("click", 319, 174, "type", r"C:\TRIANGLE.PS")),
        (4.8, ("click", 486, 158)),
    ],
    "27-reopen": [
        (0.0, ("click", 19, 27, "wait", 0.55, "click", 54, 64)),
        (3.0, ("click", 135, 252)),
        (4.8, ("click", 408, 320)),
        (7.0, ("move", 425, 363)),
    ],
    "28-finish": [
        (0.5, ("move", 319, 391)),
    ],
}

CLEAR_SELECTION = (
    "click", 333, 27, "click", 372, 82, "click", 611, 106,
    "move", 426, 349,
)
PRINT_QUILT = (
    "click", 19, 27, "click", 48, 185, "wait", 0.6, "click", 253, 344,
    "wait", 0.7, "click", 410, 238, "type", r"C:\QUILT.PS", "click", 595, 223,
)
