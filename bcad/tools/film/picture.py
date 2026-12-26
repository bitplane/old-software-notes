"""Prepare the title-safe still from the saved bCAD view."""
from pathlib import Path
import sys
from PIL import Image

def picture(source, target):
    frame = Image.open(source).convert("RGB")
    if frame.size != (640, 480):
        raise ValueError("expected a 640 by 480 bCAD screen")
    # The displayed DOS path precedes the drawing name in the title strip.
    # Keep the program's own pixels for the basename and move them to center.
    title = frame.crop((310, 8, 384, 24))
    gray = frame.getpixel((240, 15))
    if gray != (170, 170, 170) or title.getextrema()[0] != (0, 170):
        raise ValueError("the bCAD title strip has changed")
    frame.paste(gray, (240, 8, 400, 24))
    frame.paste(title, ((640 - title.width) // 2, 8))
    frame.save(target)

if __name__ == "__main__":
    picture(Path(sys.argv[1]), Path(sys.argv[2]))
