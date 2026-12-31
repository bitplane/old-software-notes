#!/usr/bin/env python3
"""tohfs.py DIR :HFSFOLDER  - copy a tree of MacBinary .bin files onto the mounted (hmount) HFS volume."""
import os, sys, subprocess, unicodedata
def mac(s): return unicodedata.normalize("NFC", s).replace(":", "-").encode("mac_roman", "replace")
src, dest = sys.argv[1], sys.argv[2].encode()
subprocess.run([b"hmkdir", dest])
for root, dirs, files in os.walk(src):
    dirs.sort()
    rel = os.path.relpath(root, src)
    base = dest if rel == "." else dest + b":" + b":".join(mac(p) for p in rel.split(os.sep))
    for d in dirs: subprocess.run([b"hmkdir", base + b":" + mac(d)], check=True)
    for f in sorted(files):
        subprocess.run([b"hcopy", b"-m", os.fsencode(os.path.join(root, f)), base + b":" + mac(f[:-4])], check=True)
