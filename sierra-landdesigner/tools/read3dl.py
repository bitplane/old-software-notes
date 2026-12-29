"""read3dl.py FILE.3dl [OTHER.3dl]: header, lot size and length-prefixed strings of a LandDesigner design.
With two files: the byte ranges that differ, also read as little-endian float32."""
import sys, struct, re
def load(p):
    d = open(p, "rb").read()
    if d[5:23] != b"BTW Landscape File": sys.exit(p + ": not a BTW Landscape File")
    return d
d = load(sys.argv[1])
print(sys.argv[1], len(d), "bytes; first u32", struct.unpack_from("<I", d, 0)[0], "; lot", struct.unpack_from("<2f", d, 0x73))
# Note text is not length-prefixed: it follows the bytes D8 07 and ends with a zero byte.
notes = [(m.start(1), m.group(1)) for m in re.finditer(rb"\xd8\x07([^\x00]+)\x00", d)]
for i in range(len(d)-1):
    for at, text in notes:
        if at == i + 1: print(f"  {at:#06x} note text: {text.decode('cp1252', 'replace')}")
    if any(at - 2 <= i < at + len(text) for at, text in notes): continue
    n = d[i]; s = d[i+1:i+1+n]
    if n >= 4 and len(s) == n and re.fullmatch(rb"[ -~]+", s): print(f"  {i:#06x} {s.decode()}")
if len(sys.argv) > 2:
    e = load(sys.argv[2]); print("sizes", len(d), len(e))
    diff = [i for i in range(min(len(d), len(e))) if d[i] != e[i]]
    for i in diff:
        print(f"  {i:#06x}: {d[i]:02x} -> {e[i]:02x}   float ending here: {struct.unpack_from('<f', d, i-3)[0]:g} -> {struct.unpack_from('<f', e, i-3)[0]:g}")
