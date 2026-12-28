"""Save and reopen the scorekeeper's exchange files in CADintosh Classic."""
from pathlib import Path
import subprocess

from controls import click, double, enter, key, move, pause, snap, type_text, xdo

REOPENED = Path("reopened")


def save_dialog():
    key("Super+Shift+s")
    pause(0.75)


def choose_name(name):
    click(362, 353)
    key("Super+a")
    type_text(name, delay=55)


def save_click():
    click(557, 469)
    pause(0.85)


def export_area(row):
    click(53, 10)
    move(204, 225)
    pause(0.65)
    move(243, 225)
    click(296, row)
    pause(0.5)
    enter("-40,128", "310,-38")
    key("Escape")


def show_drawing(name):
    pause(0.8)
    click(789, 62)
    pause(0.5)
    click(789, 76)
    move(771, 557)
    pause(1.1)
    REOPENED.mkdir(exist_ok=True)
    snap(REOPENED / f"{name}.png")


def discard_if_asked():
    image = Path("close-check.png")
    snap(image)
    pixel = subprocess.check_output(
        ["convert", str(image), "-format", "%[pixel:p{214,256}]\n%[pixel:p{214,367}]", "info:"],
        text=True,
    )
    top, lower = pixel.splitlines()
    if top == "srgb(255,153,153)":
        click(327, 355 if lower == top else 340)


def close_document(discard=False):
    key("Super+w")
    pause(0.65)
    if discard:
        discard_if_asked()


def open_row(y):
    key("Super+o")
    pause(0.75)
    double(223, y)


def check_reopen(y, name):
    open_row(y)
    show_drawing(name)
    close_document(True)



def rounded_iges_outline():
    # The IGES writer treats the rounded rectangle special element as a square.
    # Replace the outline in a temporary copy with explicit lines and arcs.
    move(515, 220)
    xdo("keydown", "Control", "click", 1, "keyup", "Control")
    pause(0.5)
    move(631, 378)
    pause(0.55)
    move(510, 378)
    click(390, 378)
    click(340, 289)
    key("Escape")
    click(731, 90)
    for start, end in (("8,0", "292,0"), ("300,8", "300,82"),
                       ("292,90", "8,90"), ("0,82", "0,8")):
        enter(start, end)
    click(731, 120)
    for center, start, end in (("8,8", 180, 270), ("292,8", 270, 360),
                               ("292,82", 0, 90), ("8,82", 90, 180)):
        enter(center, 8, start, end)
    key("Escape")
    click(789, 76)


def save_in_format(name, step):
    """Save using the format menu's offset from the last selected format."""
    save_dialog()
    click(415, 392)
    pause(0.4)
    click(356, 392 + 16 * step)
    choose_name(name)
    save_click()
