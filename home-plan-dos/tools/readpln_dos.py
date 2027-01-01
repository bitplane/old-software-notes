"""readpln_dos.py FILE.pln... - header and elements of a Home Plan 3.x (MS-DOS) plan. Run with python3 -I.
Records are 83 bytes, little-endian; see notes/format.md. Not for Home Plan Pro (323-byte records)."""
import struct, sys

KINDS = {0: 'line', 1: 'erase', 2: 'text', 3: 'rectangle', 5: 'ellipse', 6: 'delete-area', 7: 'framing',
         8: 'dimension', 9: 'end', 237: 'wall', 241: 'arc', 242: 'door', 254: 'double-ellipse', 255: 'double-rectangle'}
FIGURES = ['sofa', 'love seat', 'dining set', 'chair', 'coffee table', 'tv', 'wood stove', 'bath tub', 'shower',
           'commode', 'bath sink', 'wash & dry', 'desk', 'dresser', 'king size', 'queen size', 'full size',
           'twin size', 'kitchen sink', 'cook top', 'refrigerator']
STYLES = ['solid', 'thick', 'dotted']
# door string: way of the doorway from the hinge, then the way the door opens
DOORS = {'1': 'down, opens left', '2': 'up, opens left', '3': 'down, opens right', '4': 'up, opens right',
         '5': 'right, opens up', '6': 'left, opens up', '7': 'right, opens down', '8': 'left, opens down'}

def read(path):
    b = open(path, 'rb').read()
    if not b or len(b) % 83:
        raise ValueError('length %d is not a multiple of 83' % len(b))
    return [b[i:i + 83] for i in range(0, len(b), 83)]

def pstr(r, o=9):
    return r[o + 1:o + 1 + min(r[o], 70)].decode('cp437', 'replace')

def show(path):
    R = read(path)
    h = R[0]
    print('%s: size code %d, %s, version "%s", %d records' % (path.rsplit('/', 1)[-1], h[0],
          'metric' if h[1] == 1 else 'USA', pstr(h), len(R)))
    for n, r in enumerate(R[1:], 1):
        k = r[0]
        if 51 <= k <= 154:
            fig, turn = divmod(k - 51, 5)
            name = 'figure %s, %d quarter turns' % (FIGURES[fig], turn)
        else:
            name = KINDS.get(k, 'unknown')
        line = STYLES[r[81]] if r[81] < 3 else r[81]
        if k == 242:
            name = 'door, ' + DOORS.get(pstr(r), '?')
        print('  %3d %3d %-32s %5d %5d %5d %5d  %-6s %r' % ((n, k, name) + struct.unpack_from('<4h', r, 1) + (line, pstr(r))))

if __name__ == '__main__':
    for p in sys.argv[1:]:
        try:
            show(p)
        except (ValueError, OSError) as e:
            print('%s: %s' % (p, e))
