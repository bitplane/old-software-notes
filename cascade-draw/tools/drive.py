"""Play a recipe of keystrokes into the isolated Cascade DRAW window.

Use a line for each command or point string. Colon-prefixed recipe commands
are defined in main(). A tilde in a string enters Return. An underscore
enters a space. A hash at the start of a line introduces a comment.
"""
import argparse
from pathlib import Path
import subprocess
import time

UI = Path(__file__).with_name("ui.sh")

PUNCTUATION = {
    "(": "Shift+9", ")": "Shift+0", "[": "bracketleft", "]": "bracketright",
    "<": "Shift+comma", ">": "Shift+period", "^": "Shift+6", ":": "Shift+semicolon",
    ",": "comma", ".": "period", "/": "slash", "-": "minus", "+": "Shift+equal",
    "*": "Shift+8", "_": "space", "~": "Return",
}


def keys(*values):
    subprocess.run(["bash", str(UI), "keys", *values], check=True, timeout=30)


def stroke(value):
    keys(*(PUNCTUATION.get(char, f"Shift+{char.lower()}" if char.isupper() else char)
           for char in value))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("recipe", type=Path)
    args = parser.parse_args()
    for raw in args.recipe.read_text().splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if not line.startswith(":"):
            stroke(line)
            continue
        command, *values = line[1:].split()
        if command in {"new", "open"}:
            stroke(("11" if command == "new" else "10") + values[0].lower() + "~")
            keys("ctrl+j")
            time.sleep(.15)
            if command == "new":
                stroke(values[1] if len(values) > 1 else "42")
        elif command == "save":
            stroke("9415")
            time.sleep(.85)
            stroke("16")
            time.sleep(.25)
        elif command == "discard":
            stroke("9416")
            if values:
                stroke("16")
        elif command == "keys":
            keys(*values)
        elif command == "shot":
            subprocess.run(["bash", str(UI), "shot", values[0]], check=True, timeout=10)
        elif command == "pause":
            time.sleep(float(values[0]))
        else:
            raise ValueError(line)


if __name__ == "__main__":
    main()
