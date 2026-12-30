"""Rasterize and lay out the fifteen US Letter tiles from each film print job."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw, ImageFont


def proof(source, scratch, target):
    pages_dir = scratch / source.stem
    pages_dir.mkdir(parents=True, exist_ok=True)
    # Some host Ghostscript packages can read /tmp but cannot open the workshop mount.
    staged = pages_dir / source.name
    shutil.copyfile(source, staged)
    pattern = pages_dir / "page-%02d.png"
    subprocess.run(
        [
            "gs", "-q", "-dSAFER", "-dBATCH", "-dNOPAUSE", "-sDEVICE=png16m",
            "-r32", f"-sOutputFile={pattern}", str(staged),
        ],
        check=True,
    )
    pages = sorted(pages_dir.glob("page-*.png"))
    if len(pages) != 15:
        raise ValueError(f"{source.name} has {len(pages)} rendered pages")
    width, height = 272, 352
    gutter, label_height = 12, 24
    paper = Image.new(
        "RGB", (3 * (width + gutter) + gutter, 5 * (height + gutter + label_height) + gutter),
        "#e4e8eb",
    )
    draw = ImageDraw.Draw(paper)
    font = ImageFont.load_default(size=14)
    for index, path in enumerate(pages):
        column, row = index % 3, index // 3
        x = gutter + column * (width + gutter)
        y = gutter + row * (height + gutter + label_height)
        with Image.open(path) as page:
            if page.size != (width, height):
                raise ValueError(f"{source.name} page {index + 1} is {page.size}, expected US Letter")
            paper.paste(page, (x, y + label_height))
        draw.text((x, y + 2), f"{'ABC'[column]}{row + 1}", font=font, fill="#1b232b")
    paper.save(target)


def main():
    source, target = (Path(arg).resolve() for arg in sys.argv[1:])
    target.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="mpd-print-proof-", dir="/tmp") as scratch:
        for piece in ("front", "back"):
            proof(source / f"{piece.upper()}.PS", Path(scratch), target / f"{piece}-print-proof.png")


if __name__ == "__main__":
    main()
