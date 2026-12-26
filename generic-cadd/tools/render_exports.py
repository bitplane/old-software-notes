"""Render the monochrome raster and Epson print fixtures from Generic CADD 6.0."""
import argparse
from pathlib import Path
from struct import unpack_from

from PIL import Image


def bitmap(rows, width, inverted=False):
    mode = '1;I' if inverted else '1'
    return Image.frombytes('1', (width, len(rows)), b''.join(rows), 'raw', mode)


def raw_rows(payload, width):
    stride = (width + 7) // 8
    if len(payload) % stride:
        raise ValueError('partial bitmap row')
    return [payload[i:i + stride] for i in range(0, len(payload), stride)]


def pcx(data):
    left, top, right, bottom = unpack_from('<4H', data, 4)
    if data[3] != 1 or data[65] != 1 or left != 0 or top != 0:
        raise ValueError('expected one-bit, single-plane PCX')
    pixels = bytearray()
    stream = iter(data[128:])
    for value in stream:
        if value >= 0xc0:
            pixels.extend(bytes([next(stream)]) * (value & 0x3f))
        else:
            pixels.append(value)
    rows = raw_rows(pixels, right + 1)
    if len(rows) > bottom + 1:
        raise ValueError('bitmap exceeds declared height')
    inverted = data[16] > data[19]
    return bitmap(rows, right + 1, inverted)


def windows_bitmap(data):
    offset = unpack_from('<I', data, 10)[0]
    width, height, planes, bits = unpack_from('<iiHH', data, 18)
    if planes != 1 or bits != 1 or width % 32:
        raise ValueError('expected one-bit, aligned BMP')
    rows = raw_rows(data[offset:], width)
    if height > 0:
        rows.reverse()
    return bitmap(rows, width)


def tiff(data):
    directory = unpack_from('<I', data, 4)[0]
    count = unpack_from('<H', data, directory)[0]
    tags = {}
    for i in range(count):
        tag, data_type, size, value = unpack_from('<HHII', data, directory + 2 + i * 12)
        if size == 1 and data_type in (3, 4):
            tags[tag] = value
    if tags[259] != 1 or tags.get(258, 1) != 1:
        raise ValueError('expected uncompressed one-bit TIFF')
    width = tags[256]
    return bitmap(raw_rows(data[tags[273]:], width), width, tags[262] == 0)


def msp(data):
    width, height = unpack_from('<HH', data, 4)
    if data.startswith(b'DanM'):
        return bitmap(raw_rows(data[32:], width), width)
    if not data.startswith(b'LinS'):
        raise ValueError('unknown Microsoft Paint header')
    lengths = unpack_from(f'<{height}H', data, 32)
    offset = 32 + height * 2
    rows = []
    stride = (width + 7) // 8
    for length in lengths:
        if length == 0:
            rows.append(b'\xff' * stride)
            continue
        row = bytearray()
        encoded = data[offset:offset + length]
        offset += length
        position = 0
        while position < length:
            token = encoded[position]
            position += 1
            if token == 0:
                repeat, pixel = encoded[position:position + 2]
                row.extend(bytes([pixel]) * repeat)
                position += 2
            else:
                row.extend(encoded[position:position + token])
                position += token
        if len(row) != stride:
            raise ValueError('MSP row does not match width')
        rows.append(row)
    if offset != len(data):
        raise ValueError('MSP row sizes do not account for the payload')
    return bitmap(rows, width)


def gem(data):
    _, header, planes, pattern_length, _, _, width, height = unpack_from('>8H', data)
    if planes != 1:
        raise ValueError('expected monochrome GEM IMG')
    position = header * 2
    stride = (width + 7) // 8
    rows = []
    while position < len(data):
        row = bytearray()
        repeat = 1
        while len(row) < stride:
            token = data[position]
            position += 1
            if token == 0:
                count = data[position]
                position += 1
                if count == 0:
                    if data[position] != 255:
                        raise ValueError('unexpected GEM row repeat')
                    repeat = data[position + 1]
                    position += 2
                else:
                    row.extend(data[position:position + pattern_length] * count)
                    position += pattern_length
            elif token == 0x80:
                count = data[position]
                position += 1
                row.extend(data[position:position + count])
                position += count
            else:
                row.extend(bytes([0xff if token & 0x80 else 0]) * (token & 0x7f))
        if len(row) != stride:
            raise ValueError('GEM row does not match width')
        rows.extend([row] * repeat)
    if len(rows) > height:
        raise ValueError('bitmap exceeds declared height')
    return bitmap(rows, width, inverted=True)


def epson(data):
    dots = set()
    x = feed = 0
    line_feed = 36
    i = 0
    while i < len(data):
        command = data[i:i + 2]
        if command == b'\x1bL':
            length = unpack_from('<H', data, i + 2)[0]
            i += 4
            for j, column in enumerate(data[i:i + length]):
                for bit in range(8):
                    if column & (128 >> bit):
                        dots.add((x + j, feed // 3 + bit))
            x += length
            i += length
        elif command == b'\x1b3':
            line_feed = data[i + 2]
            i += 3
        elif command == b'\x1bJ':
            feed += data[i + 2]
            i += 3
        elif command in (b'\x1b2', b'\x1b@'):
            i += 2
        elif data[i] in (10, 12, 13):
            if data[i] == 13:
                x = 0
            elif data[i] == 10:
                feed += line_feed
            i += 1
        else:
            raise ValueError(f'unsupported Epson byte at {i}')
    result = Image.new('1', (max(x for x, _ in dots) + 1, feed // 3 + 8), 1)
    for point in dots:
        result.putpixel(point, 0)
    return result.resize((result.width, round(result.height * 120 / 72)), Image.Resampling.NEAREST)


def main():
    readers = {'.bmp': windows_bitmap, '.img': gem, '.msp': msp,
               '.pcx': pcx, '.prf': epson, '.tif': tiff}
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('picture', type=Path)
    args = parser.parse_args()
    result = readers[args.source.suffix.lower()](args.source.read_bytes())
    result.save(args.picture)


if __name__ == '__main__':
    main()
