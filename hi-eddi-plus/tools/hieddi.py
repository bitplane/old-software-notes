#!/usr/bin/env python3
"""Reader for Hi-Eddi Plus (C64) files taken off the disk as PRG (2-byte load address first).
usage: hieddi.py FILE [OUT.png]   (needs Pillow for the PNG)"""
import sys

# name: (load address, payload bytes)
KINDS = {"grafikbild": (0x2000, 0x2000), "farbbild": (0x2000, 0x2400),
         "sprite": (0x0380, 0x3F), "zeichensatz": (0x2000, 0x800)}
PALETTE = [(0, 0, 0), (255, 255, 255), (136, 57, 50), (103, 182, 189), (139, 63, 150), (85, 160, 73), (64, 49, 141),
           (191, 206, 114), (139, 84, 41), (87, 66, 0), (184, 105, 98), (80, 80, 80), (120, 120, 120), (148, 224, 137),
           (120, 105, 196), (159, 159, 159)]


def read(data):
    """return (kind, payload)"""
    load = data[0] | data[1] << 8
    body = data[2:]
    for kind, (address, size) in KINDS.items():
        if load == address and len(body) == size:
            return kind, body
    raise ValueError("not a Hi-Eddi file: load $%04X, %d bytes" % (load, len(body)))


def bitmap(body, columns, rows):
    """C64 hi-res layout: 8 bytes per 8x8 cell, cells left to right, top to bottom. Yields (x, y, bit)."""
    for cell in range(columns * rows):
        for line in range(8):
            byte = body[cell * 8 + line]
            for bit in range(8):
                yield cell % columns * 8 + bit, cell // columns * 8 + line, byte >> (7 - bit) & 1


def image(kind, body):
    from PIL import Image
    if kind == "sprite":  # 21 lines of 3 bytes
        im = Image.new("RGB", (24, 21), "white")
        for i in range(63 * 8):
            if body[i // 8] >> (7 - i % 8) & 1:
                im.putpixel((i % 24, i // 24), (0, 0, 0))
    elif kind == "zeichensatz":  # 256 characters of 8 bytes, shown 32 to a row
        im = Image.new("RGB", (256, 64), "white")
        for x, y, b in bitmap(body, 32, 8):
            if b:
                im.putpixel((x, y), (0, 0, 0))
    else:
        im = Image.new("RGB", (320, 200), "white")
        for x, y, b in bitmap(body, 40, 25):
            if kind == "farbbild":  # one byte per cell from $4000: high nibble ink, low nibble paper
                c = body[0x2000 + y // 8 * 40 + x // 8]
                im.putpixel((x, y), PALETTE[c >> 4 if b else c & 15])
            elif b:
                im.putpixel((x, y), (0, 0, 0))
    return im


if __name__ == "__main__":
    kind, body = read(open(sys.argv[1], "rb").read())
    if kind in ("grafikbild", "farbbild"):
        on = [(x, y) for x, y, b in bitmap(body, 40, 25) if b]
        box = "" if not on else ", x %d..%d y %d..%d" % (min(p[0] for p in on), max(p[0] for p in on),
                                                         min(p[1] for p in on), max(p[1] for p in on))
        print("%s: %d pixels set%s" % (kind, len(on), box))
        if kind == "farbbild":
            print("colour bytes used:", sorted({"%02X" % b for b in body[0x2000:0x23E8]}))
    else:
        print("%s: %d bytes set" % (kind, sum(1 for b in body if b)))
    if len(sys.argv) > 2:
        image(kind, body).save(sys.argv[2])
