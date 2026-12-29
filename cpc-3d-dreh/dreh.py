"""dreh.py FILE - points of a 3D-Dreh figure from an ASCII or tokenised BASIC file holding its DATA lines (standard library only).
Prints "x y" per point. Stops at -9999. For the four-value 3D variant use --z."""
import sys, os, subprocess
def points(path, width=3):
    raw = open(path, 'rb').read()
    if path.upper().endswith('.BAS') and len(raw) > 128 and sum(raw[:67]) & 0xffff == raw[67] + 256*raw[68]:
        here = os.path.dirname(os.path.abspath(__file__))
        text = subprocess.run([sys.executable, '-I', os.path.join(here, 'detok.py'), path], capture_output=True, text=True, check=True).stdout
    else:
        text = raw.split(b'\x1a')[0].decode('latin1')
    vals = []
    for line in text.splitlines():
        parts = line.split(None, 2)
        if len(parts) == 3 and parts[1].upper() == 'DATA':
            vals += [float(v or 0) for v in parts[2].split(',')]
    out = []
    for i in range(0, len(vals) - width + 1, width):
        if vals[i] == -9999: break
        out.append(tuple(vals[i+1:i+width]))
    return out
if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if a != '--z']
    for p in points(args[0], 4 if '--z' in sys.argv else 3): print(*('%g' % v for v in p))
