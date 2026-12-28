"""Keyboard controls and the mill-yard calls for the live DeedPlot take."""
import os
from pathlib import Path
import subprocess
import time

from PIL import ImageGrab

DISPLAY = os.environ.get("DISPLAY", ":1340")
KEY_DELAY = 0.16
CALLS = [
    ("90", "240", "South fence"),
    ("0", "120", "East fence"),
    ("N 36/52/11 W", "100", "Stone wall"),
    ("270", "180", "North fence"),
]

def xdo(*args):
    subprocess.run(["xdotool", *args], check=True, env={**os.environ, "DISPLAY": DISPLAY})

def key(*keys, delay=KEY_DELAY):
    for value in keys:
        xdo("key", "--clearmodifiers", value)
        time.sleep(delay)

def field(value, interval=85):
    xdo("type", "--clearmodifiers", "--delay", str(interval), value)
    key("Return")

def startup():
    xdo("mousemove", "780", "590")
    key(*(["Return"] * 7), delay=.30)

def begin(interval=85):
    key("s", "n", "y", "Return")
    field("Mill yard fence", interval)
    field("Gate post", interval)
    key("n")

def call(direction, distance, remark, interval=85):
    key("Return", "Return")
    for value in (direction, distance, remark):
        field(value, interval)

def write(name):
    key("w")
    field(name)

def read(name):
    key("r")
    field(name)

def screen():
    return ImageGrab.grab(bbox=(80, 100, 720, 580), xdisplay=DISPLAY)

def still(path, height=400):
    screen().crop((0, 0, 640, height)).save(Path(path))
