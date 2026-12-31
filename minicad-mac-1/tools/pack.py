"""pack.py XFER NAME OUT : NAME.mcd (data fork), NAME.bin (MacBinary, both forks), NAME-export.txt, NAME-export.pict from Basilisk's shared folder."""
import sys, struct, os, binascii
x, n, o = sys.argv[1:]
d = open(x + "/" + n, "rb").read(); r = open(x + "/.rsrc/" + n, "rb").read()
h = bytearray(128); m = n.encode(); h[1] = len(m); h[2:2+len(m)] = m; h[65:73] = b"CAD+CADP"; struct.pack_into(">II", h, 83, len(d), len(r))
t = 0x9F000000 + 0; struct.pack_into(">II", h, 91, t, t); h[122] = h[123] = 129; struct.pack_into(">H", h, 124, binascii.crc_hqx(bytes(h[:124]), 0))
pad = lambda b: b + bytes(-len(b) % 128)
open(o + "/" + n + ".mcd", "wb").write(d); open(o + "/" + n + ".bin", "wb").write(bytes(h) + pad(d) + pad(r))
for a, b in ((".t", "-export.txt"), (".p", "-export.pict")):
    if os.path.exists(x + "/" + n + a): open(o + "/" + n + b, "wb").write(open(x + "/" + n + a, "rb").read())
