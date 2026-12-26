"""Write reviewable shooting times and the corresponding bCAD input."""
import json
from pathlib import Path
from actions import ACTIONS, SAVE

ROOT = Path(__file__).resolve().parent.parent

def timecode(seconds):
    minutes, remainder = divmod(seconds, 60)
    return f"{int(minutes)}:{remainder:04.1f}"

def main():
    edit = json.loads((ROOT / "raw/timeline.json").read_text())
    title = """# Steps

A full rehearsal started from the empty bCAD desktop. The filming pass did
the same. All drawing changes were made with bCAD's mouse and keyboard
controls. The first picture shows the saved drawing from the end of the take.

Recorded input is at the pace used in rehearsal. Holds give the words room
to explain each action. Five dimension entries use short frame holds to steady
the rapidly redrawn coordinate prompts. The cut from the disk menu to the saved title covers
the file picker. The DOS path has been removed from the still's title strip.
The end card holds for three and a half seconds.

Screen clicks use the program's 640 × 480 pixels. A bare pair joined by a
comma is a mouse click. `q:x,y` moves the drawing crosshair and clicks
in screen pixels. `l:x y` types a drawing position and presses Return.
`k` presses a key, `w` waits in seconds, `E` leaves a tool, and `L` clicks
where the mouse is. `T` opens a side menu and its numbered icon. Its menu
letters are pencil (p), hammer (h), monitor (v), disk (d) and caliper (m).
`P` opens F10 and picks an icon from a grid of the given size. `C` and
`Y` pick colors and line types with F2 and F3.

| Line | Starts | Input or picture |
|---|---|---|
"""
    rows = []
    for item in edit["lines"]:
        ident = item["id"]
        keys = ACTIONS[ident]
        show = {
            "a1": "Saved view of the bracket.",
            "a2": "bCAD's icon desktop.",
            "g3": "Saved view of the bracket.",
        }.get(ident, ", ".join(f"`{key}`" for key in keys))
        if ident == "g2":
            show += ". Save across the cut with " + ", ".join(f"`{key}`" for key in SAVE) + "."
        rows.append(f'| {ident} | {timecode(item["start"])} | {show} |')
    rows.append(f'| End card | {timecode(edit["card_at"])} | bCAD 1.00, DOS, 1993 |')
    output = title + "\n".join(rows) + f'\n\nFilm length {timecode(edit["duration"])}.\n'
    (ROOT / "plan/steps.md").write_text(output)

if __name__ == "__main__":
    main()
