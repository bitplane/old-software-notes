"""Render the absolute pen moves written by the tested HP 7475A driver."""
from collections import Counter
from pathlib import Path
import re
import sys

from PIL import Image, ImageDraw

path = Path(sys.argv[1])
initialization = b"\x1b.@;3: "
data = path.read_bytes()
if not data.startswith(initialization):
    raise ValueError("unexpected HP-GL initialization")

current = None
pen_down = False
pen = 0
paths = []
commands = Counter()
for item in data[len(initialization):].split(b";"):
    line = item.strip()
    if not line:
        continue
    cmd, payload = line[:2], line[2:].strip()
    commands[cmd.decode()] += 1
    if cmd == b"PU":
        pen_down = False
    elif cmd == b"PD":
        pen_down = True
    elif cmd == b"SP":
        pen = int(payload or b"0")
    elif cmd == b"PA" and payload:
        if not re.fullmatch(rb"-?\d+,-?\d+", payload):
            raise ValueError("unexpected absolute pen coordinate")
        point = tuple(map(int, payload.split(b",")))
        if pen and pen_down and current is not None:
            paths.append((pen, current, point))
        current = point
    elif cmd not in {b"IN", b"VS", b"IP", b"SC", b"PA"}:
        raise ValueError(f"unexpected HP-GL command: {cmd}")

if not paths:
    raise ValueError("empty plot")
xs, ys = zip(*(p for _, a, b in paths for p in (a, b)))
x0, y1 = min(xs), max(ys)
scale = min(600 / max(1, max(xs) - x0), 400 / max(1, y1 - min(ys)))
im = Image.new("RGB", (620, 420), "white")
draw = ImageDraw.Draw(im)
for pen, a, b in paths:
    points = [(10 + (x - x0) * scale, 10 + (y1 - y) * scale) for x, y in (a, b)]
    draw.line(points, fill="black")
im.save(sys.argv[2])
print(path.name, dict(commands), len(paths), (min(xs), min(ys), max(xs), max(ys)))
