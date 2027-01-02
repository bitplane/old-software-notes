"""Check MaxonCAD's raw PackBits output without changing the image."""
import struct
import sys
from pathlib import Path

def unpack_rows(data, size, width_bytes, rows):
    pointer = 0
    output = bytearray()
    for line in range(rows):
        limit = (line + 1) * width_bytes
        while len(output) < limit:
            if pointer >= size:
                raise ValueError(f'buffer ended on row {line} of {rows}')
            control = data[pointer]
            pointer += 1
            if control < 128:
                count = control + 1
                output.extend(data[pointer:pointer + count])
                pointer += count
            elif control != 128:
                output.extend(bytes((data[pointer],)) * (257 - control))
                pointer += 1
        if len(output) != limit:
            raise ValueError(f'oversized PackBits row {line}')
    return output, pointer

for arg in sys.argv[1:]:
    p = Path(arg)
    data = p.read_bytes()
    if data[:4] == b'MM\0*':
        off, = struct.unpack_from('>I', data, 4)
        count, = struct.unpack_from('>H', data, off)
        tags = {}
        for i in range(count):
            tag, kind, n, v = struct.unpack_from('>HHII', data, off + 2 + 12 * i)
            tags[tag] = v >> 16 if kind == 3 and n == 1 else v
        width, height = tags[256], tags[257]
        body = data[tags[273]:]
        rows, consumed = unpack_rows(body, len(body), (width + 7)//8, height)
        print(p.name,width,height,len(body),consumed,len(rows),sum(x.bit_count() for x in rows), 'strip byte count',tags.get(279))
    elif data[:4] == b'FORM' and data[8:12] == b'ILBM':
        end, = struct.unpack_from('>I', data, 4)
        assert end + (end & 1) == len(data) - 8, (end, len(data))
        offset = 12
        chunks = {}
        while offset < len(data):
            tag, size = struct.unpack_from('>4sI', data, offset)
            chunks[tag] = data[offset+8:offset+8+size]
            offset += 8 + size + (size & 1)
        width, height = struct.unpack_from('>HH', chunks[b'BMHD'])
        planes, _, packing = chunks[b'BMHD'][8:11]
        assert planes == packing == 1
        body = chunks[b'BODY']
        rows, consumed = unpack_rows(body,len(body),2*((width+15)//16),height)
        print(p.name,width,height,len(body),consumed,len(rows),sum(x.bit_count() for x in rows), list(chunks))
