"""Make an independent check picture from an AutoSketch DXF or a sign WHIP DWF."""
import argparse
from pathlib import Path
import re
from struct import Struct
from xml.sax.saxutils import escape

def render_dxf(source, output):
    import ezdxf
    import matplotlib

    matplotlib.use("Agg")
    from ezdxf.addons.drawing.config import BackgroundPolicy, Configuration
    from ezdxf.addons.drawing.matplotlib import qsave

    drawing = ezdxf.readfile(source)
    model = drawing.modelspace()
    print(f"{source.name}: DXF {drawing.dxfversion}")
    print("Circles:", [(tuple(item.dxf.center), item.dxf.radius) for item in model.query("CIRCLE")])
    print("Text:", [item.dxf.text for item in model.query("TEXT")])
    qsave(model, output, dpi=175, config=Configuration(background_policy=BackgroundPolicy.WHITE))


class WhipSign:
    """Decode the WHIP V00.30 record subset emitted for this sign."""

    def __init__(self, data):
        if not data.startswith(b"(DWF V00.30)"):
            raise ValueError("Expected WHIP DWF V00.30")
        color_map = data.index(b"{", data.index(b"(Background"))
        size, tag = Struct("<IH").unpack_from(data, color_map + 1)
        if tag != 1 or data[color_map + size + 4] != ord("}"):
            raise ValueError("Expected the AutoSketch binary color map")
        colors = data[color_map + 8:color_map + size + 4]
        # AutoSketch writes the indexed palette in Windows BGRA byte order.
        self.colors = [colors[i:i+3][::-1].hex() for i in range(0, len(colors), 4)]
        view = re.search(rb"\(View\s+(-?\d+),(-?\d+)\s+(-?\d+),(-?\d+)\)", data)
        if view is None:
            raise ValueError("Missing DWF view")
        left, bottom, right, top = (int(coordinate) / 1e8 for coordinate in view.groups())
        self.view = left, -top, right - left, top - bottom
        self.data = data
        self.offset = color_map + size + 5
        self.x = self.y = 0
        self.pen = "#000000"
        self.font = "Arial"
        self.fill = False
        self.elements = []
        self.text = []

    def get(self, fmt):
        record = Struct("<" + fmt)
        values = record.unpack_from(self.data, self.offset)
        self.offset += record.size
        return values

    def count(self):
        count, = self.get("B")
        if count == 0:
            count, = self.get("H")
        return count

    def point(self, scalar="i"):
        dx, dy = self.get(scalar * 2)
        self.x += dx
        self.y += dy
        return self.x / 1e8, -self.y / 1e8

    def path(self, points, fill=False):
        pairs = " ".join(f"{x:.6f},{y:.6f}" for x, y in points)
        if fill:
            self.elements.append(f'<polygon points="{pairs}" fill="{self.pen}"/>')
        else:
            self.elements.append(f'<polyline points="{pairs}" stroke="{self.pen}" fill="none"/>')

    def circle(self, opcode):
        cx, cy = self.point("h" if opcode == 0x12 else "i")
        radius, = self.get("H" if opcode == 0x12 else "I")
        radius /= 1e8
        if opcode != 0x92:
            self.elements.append(
                f'<circle cx="{cx:.6f}" cy="{cy:.6f}" r="{radius:.6f}" '
                f'fill="none" stroke="{self.pen}"/>')
            return
        from math import cos, pi, sin
        a, b = self.get("HH")
        a, b = (2 * pi * value / 65536 for value in (a, b))
        start = (cx + radius * cos(a), cy - radius * sin(a))
        end = (cx + radius * cos(b), cy - radius * sin(b))
        big = int((b - a) % (2 * pi) > pi)
        self.elements.append(
            f'<path d="M {start[0]:.6f} {start[1]:.6f} '
            f'A {radius:.6f} {radius:.6f} 0 {big} 0 {end[0]:.6f} {end[1]:.6f}" '
            f'fill="none" stroke="{self.pen}"/>')

    def read(self):
        while self.offset < len(self.data):
            opcode, = self.get("B")
            if opcode == 0x63:
                index, = self.get("B")
                self.pen = "#" + self.colors[index]
            elif opcode == 0x03:
                red, green, blue, _ = self.get("BBBB")
                self.pen = f"#{red:02x}{green:02x}{blue:02x}"
            elif opcode == 0x4f:
                self.x, self.y = self.get("ii")
            elif opcode in (0x46, 0x66):
                self.fill = opcode == 0x46
            elif opcode in (0x6c, 0x0c):
                scalar = "h" if opcode == 0x0c else "i"
                self.path([self.point(scalar), self.point(scalar)])
            elif opcode in (0x70, 0x10, 0x74, 0x14):
                count = self.count()
                scalar = "h" if opcode in (0x10, 0x14) else "i"
                points = [self.point(scalar) for _ in range(count)]
                if opcode in (0x74, 0x14):
                    for i in range(count - 2):
                        self.path(points[i:i+3], fill=True)
                else:
                    self.path(points, fill=self.fill)
            elif opcode in (0x72, 0x12, 0x92):
                self.circle(opcode)
            elif opcode == 0x06:
                length = self.count()
                self.font = self.data[self.offset:self.offset+length].decode("cp1252")
                self.offset += length + 9
            elif opcode == 0x18:
                angle, height = self.get("HI")
                if angle:
                    raise ValueError("Unexpected rotated text in sign fixture")
                x, y = self.point()
                length = self.count()
                value = self.data[self.offset:self.offset+2*length].decode("utf-16le")
                self.offset += 2 * length
                self.text.append(value)
                # WHIP records cap height. SVG gives the size of the font em.
                cap_ratio = {"Georgia": .692, "Arial": .716}.get(self.font, .70)
                em = height / (1e8 * cap_ratio)
                self.elements.append(
                    f'<text transform="translate({x:.6f} {y:.6f}) scale(.01)" '
                    f'font-size="{em * 100:.6f}" font-family="{escape(self.font)}" fill="{self.pen}" '
                    f'xml:space="preserve">{escape(value)}</text>')
            else:
                raise ValueError(f"Unexpected DWF opcode {opcode:#x} at {self.offset-1:#x}")

    def render_svg(self):
        content = "\n".join(self.elements)
        x, y, width, height = self.view
        return (
            '<svg xmlns="http://www.w3.org/2000/svg" width="1440" height="720" '
            f'viewBox="{x} {y} {width} {height}">\n'
            f'<rect x="{x}" y="{y}" width="{width}" height="{height}" fill="white"/>\n'
            f'<g stroke-width="{width / 1250:.6f}">\n{content}\n</g>\n</svg>\n'
        )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    if args.source.suffix.lower() == ".dwf":
        drawing = WhipSign(args.source.read_bytes())
        drawing.read()
        args.output.write_text(drawing.render_svg())
        print("Text:", drawing.text)
    else:
        render_dxf(args.source, args.output)


if __name__ == "__main__":
    main()
