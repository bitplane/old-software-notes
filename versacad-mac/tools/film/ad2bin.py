#!/usr/bin/env python3
"""ad2bin.py SRCDIR OUTDIR: unar '-forks hidden' tree (data + ._ AppleDouble) -> MacBinary II files. Prints type/creator/sizes."""
import os, sys, struct, binascii, time
def appledouble(p):
    rsrc, finfo = b"", b"\0"*32
    if os.path.exists(p):
        d = open(p, "rb").read()
        if d[:4] == b"\x00\x05\x16\x07":
            for i in range(struct.unpack(">H", d[24:26])[0]):
                eid, off, ln = struct.unpack(">III", d[26+12*i:38+12*i])
                if eid == 2: rsrc = d[off:off+ln]
                if eid == 9: finfo = d[off:off+32]
    return rsrc, finfo
def macbinary(name, data, rsrc, finfo):
    n = name.encode("mac_roman", "replace")[:63]
    h = bytearray(128)
    h[1] = len(n); h[2:2+len(n)] = n
    h[65:73] = finfo[:8]; h[73] = finfo[8] & 0xfe
    h[83:87] = struct.pack(">I", len(data)); h[87:91] = struct.pack(">I", len(rsrc))
    t = int(time.time()) + 2082844800
    h[91:95] = struct.pack(">I", t); h[95:99] = struct.pack(">I", t)
    h[122] = 129; h[123] = 129
    h[124:126] = struct.pack(">H", binascii.crc_hqx(bytes(h[:124]), 0))
    pad = lambda b: b + b"\0" * (-len(b) % 128)
    return bytes(h) + pad(data) + pad(rsrc)
src, out = sys.argv[1], sys.argv[2]
for root, dirs, files in os.walk(src):
    rel = os.path.relpath(root, src)
    names = {f for f in files if not f.startswith("._")} | {f[2:] for f in files if f.startswith("._")}
    for f in sorted(names - {""}):
        p = os.path.join(root, f)
        if os.path.isdir(p): continue
        data = open(p, "rb").read() if os.path.exists(p) else b""
        rsrc, fi = appledouble(os.path.join(root, "._" + f))
        os.makedirs(os.path.join(out, rel), exist_ok=True)
        name = f.encode("utf-8", "surrogateescape").decode("utf-8", "replace")
        open(os.path.join(out, rel, f + ".bin"), "wb").write(macbinary(name, data, rsrc, fi))
        print(f"{fi[:4].decode('mac_roman')!r} {fi[4:8].decode('mac_roman')!r} d={len(data)} r={len(rsrc)} {rel}/{f}")
