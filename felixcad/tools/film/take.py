"""Screen actions for the filmed build. Coordinates are on the 1280×800 display."""
import subprocess

from controls import click, entry, field, key, pause, point

COVER = r"C:\FCAD5LT\TROUGHCOVER.flx"
HANDHOLD = r"C:\FCAD5LT\HANDHOLD.flx"


def file_name(path, x=570, y=468):
    field(x, y, path)
    key("Return")
    pause(1.75)


def full_view():
    entry("ZOOMWIN", "-230,-82", "830,437")


def arc():
    click(173, 93)
    click(433, 93)


def layer():
    entry("LAYER")
    field(508, 238, "ANNOTATION")
    click(552, 262)
    click(446, 423)
    click(802, 378)
    click(513, 326)
    pause(0.35)
    click(552, 522)
    click(454, 262)
    click(837, 230)


def dim_text():
    entry("DIMTYPE")
    click(537, 444)
    field(693, 388, "16")
    pause(0.40)
    field(695, 428, "3")
    click(551, 529)


def dim_arrows():
    click(547, 401)
    field(509, 310, "4")
    field(588, 309, "5")
    field(768, 350, "8")
    pause(0.40)
    click(533, 555)
    click(786, 287)
    entry("DIMZIN", "8")


def dim(command, first, second, line):
    entry(command, first, second, line, "")
    key("Escape")


def label(coords, height, words):
    entry("DTEXT", coords, height, "0", words, "")


def open_named(path):
    click(73, 65)
    pause(0.50)
    file_name(path, 575, 470)


def close_drawing():
    entry("CLOSE")
    pause(0.28)
    windows = subprocess.check_output(["wmctrl", "-l"], text=True)
    if "Close Drawing" in windows:
        # The film uses the saved drawings. A viewing zoom may mark a file as changed.
        click(643, 436)


def open_handhold():
    close_drawing()
    open_named(HANDHOLD)
    entry("ZOOMWIN", "-85,-42", "85,42")


def left_and_handhold():
    entry("MOVE")
    click(350, 412)
    click(511, 440)
    point(199, 744)
    pause(0.25)


def define_part():
    entry("PARTDEF")
    field(553, 315, "HANDHOLD")


def insert_part():
    entry("INSERTQ")


def export_part():
    entry("PARTEXP")


# Each row starts when its matching line in script.txt begins. Inner offsets
# are seconds from the start of the line. Multiple actions may follow in order.
ACTIONS = {
    "00": [
        [(0.8, point, 689, 385), (4.3, point, 682, 468)],
        [(0.1, point, 516, 423), (1.8, point, 850, 423), (3.4, point, 1121, 667)],
    ],
    "01": [
        [(0.25, point, 47, 65), (3.55, click, 47, 65)],
        [(0.2, file_name, COVER)],
        [(0.1, point, 239, 744), (0.7, full_view)],
    ],
    "02": [
        [(0.2, entry, "POLYLINE")],
        [(0.2, point, 254, 742), (2.6, entry, "0,0")],
        [(0.6, entry, "300,0"), (2.8, entry, "300,140")],
    ],
    "03": [
        [(0.65, point, 173, 93), (1.65, click, 173, 93), (2.65, click, 433, 93)],
        [(2.65, entry, "260,180")],
        [(0.65, entry, "300,220")],
        [(0.55, entry, "300,360"), (2.75, entry, "0,360")],
        [(0.50, entry, "_C"), (2.0, point, 230, 746)],
    ],
    "04": [
        [(0.0, entry, "MIRROR"), (0.83, click, 350, 415), (2.50, entry, "")],
        [(0.15, entry, "300,0"), (1.95, entry, "300,360")],
        [(0.4, point, 687, 423), (5.45, point, 1117, 676)],
        [(0.2, point, 352, 410), (2.4, point, 1014, 412), (4.6, point, 227, 743)],
    ],
    "05": [
        [(0.3, point, 227, 745), (1.25, entry, "ZOOMWIN", "-45,80", "364,280")],
        [(0.0, entry, "POLYLINE", "184,164"), (2.15, arc), (4.55, entry, "200,180", "184,196")],
        [(0.10, entry, "116,196"), (1.95, arc), (4.55, entry, "100,180", "116,164")],
        [(0.25, entry, "_C"), (1.35, point, 655, 425)],
    ],
    "06": [
        [(0.2, define_part)],
        [(0.2, click, 677, 527), (1.55, click, 763, 281)],
        [(0.30, point, 655, 425), (2.40, entry, "150,180")],
        [(0.12, click, 660, 380), (1.55, entry, "")],
    ],
    "07": [
        [(0.05, full_view), (2.4, insert_part)],
        [(0.12, click, 518, 364), (1.20, click, 762, 281), (2.15, entry, "450,180")],
        [(0.13, point, 850, 420), (1.85, point, 1061, 677)],
    ],
    "08": [
        [(0.10, left_and_handhold)],
        [(0.0, entry, "", "0,0", "-70,0"), (3.20, entry, "REDRAW")],
        [(0.25, point, 606, 416), (2.65, point, 688, 458), (4.45, point, 1145, 670)],
        [(0.75, click, 264, 65), (1.82, entry, "REDRAW")],
    ],
    "09": [
        [(0.10, layer)],
        [(1.08, dim_text)],
        [(0.15, dim_arrows)],
    ],
    "10": [
        [(0.2, dim, "DIMHOR", "0,0", "600,0", "300,-44"), (4.75, point, 684, 663)],
        [(0.15, dim, "DIMVER", "0,0", "0,360", "-61,180"), (4.7, point, 282, 423)],
    ],
    "11": [
        [(0.00, point, 222, 744), (0.45, entry, "ZOOMWIN", "12,64", "534,320")],
        [(0.00, dim, "DIMVER", "300,140", "300,220", "365,180"), (5.05, point, 896, 451)],
        [(0.32, dim, "DIMHOR", "100,180", "200,180", "150,242")],
        [(0.10, dim, "DIMVER", "116,164", "116,196", "53,180")],
        [(0.35, label, "94,275", "12", "R16 BOTH ENDS"), (4.38, point, 1078, 671)],
    ],
    "12": [
        [(0.08, full_view), (2.20, label, "0,394", "20", "SPLIT TROUGH COVER")],
        [(0.20, label, "468,394", "15", "PLAN IN MM")],
        [(0.05, label, "40,44", "12", "CENTERED IN EACH HALF")],
        [(0.05, label, "338,106", "12", "PIPE CLEARANCE")],
        [(0.25, click, 126, 65)],
    ],
    "13": [
        [(0.10, export_part), (1.50, file_name, HANDHOLD)],
        [(0.25, click, 547, 325), (1.72, click, 736, 321), (3.35, point, 1154, 674)],
        [(0.10, open_handhold), (7.0, point, 229, 761)],
    ],
    "14": [
        [(2.25, point, 73, 65), (3.10, open_named, COVER)],
        [(0.35, point, 684, 423), (2.3, point, 515, 423), (3.36, point, 850, 423)],
        [(0.8, point, 1054, 663), (2.55, point, 238, 761)],
    ],
}
