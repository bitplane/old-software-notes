"""Pen operations for the original sign, in the order shown on screen."""
from pen import click, key, menu, pen, two, type_text

BERRIES = [(61, 77, 15), (96, 77, 15), (79, 104, 15)]
ARROW = [(129, 84), (188, 84), (188, 70), (227, 94),
         (188, 118), (188, 104), (129, 104), (129, 84)]


def box(x1, y1, x2, y2):
    two(x1, y1, x2, y2)
    menu(5)


def berry(index):
    x, y, radius = BERRIES[index]
    two(x, y, x + radius, y)
    menu(6)
    menu(6, .55)


def select_fill(x, y):
    pen(x, y)
    menu(5)


def stipple():
    click(803, 368)  # Fill palette: second column, first row.


def fill_berry(index):
    x, y, _ = BERRIES[index]
    select_fill(x, y)
    stipple()


def arrow_line(index):
    two(*ARROW[index], *ARROW[index + 1])
    menu(4)


def small_letters():
    pen(88, 40)
    type_text("PICK YOUR OWN")


def times_letters(row, lower=False):
    pen(48, row)
    # In VICE's symbolic keymap, Tab is the Commodore key.
    if lower:
        key("Tab+9")
    for letter in "blueberries":
        key(letter, .055)
        key("Shift_L+" + letter, .065)
    if lower:
        key("Tab+0")
