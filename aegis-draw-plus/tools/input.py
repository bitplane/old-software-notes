#!/usr/bin/python3 -I
import subprocess
import sys

KEYS = {":": ("semicolon", True), "/": ("slash", False),
        ".": ("period", False), " ": ("space", False),
        "-": ("minus", False), ",": ("comma", False),
        "=": ("equal", False), '"': ("apostrophe", True)}

def keystroke(key, shift=False):
    events = ["keydown", "Shift_L", "sleep", ".035"] if shift else []
    events += ["keydown", key, "sleep", ".07", "keyup", key]
    events += ["keyup", "Shift_L"] if shift else []
    return events + ["sleep", ".045"]

events = []
for item in sys.argv[1:]:
    if item.startswith("@"):
        for char in item[1:]:
            key, shift = KEYS.get(char, (char.lower(), char.isupper()))
            events += keystroke(key, shift)
    elif "," in item:
        x, y, *buttons = item.split(",")
        events += ["mousemove", x, y, "sleep", ".12"]
        for button in buttons:
            events += ["mousedown", button, "sleep", ".12", "mouseup", button, "sleep", ".15"]
    else:
        events += keystroke(item)
subprocess.run(["xdotool", *events], check=True, timeout=35)
