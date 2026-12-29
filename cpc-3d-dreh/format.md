# 3D-Dreh "files"
The program has no file format. A figure is the BASIC DATA lines 840 ff. (`number,x,y` triples, `-9999,0,0` last).
Saved with BASIC:
- `SAVE"name",a` (ASCII): no header, no extension, lines `840 DATA ...` ended CR LF, then &1A; the rest of the 128-byte record is leftover memory (ignore it).
- `SAVE"name"`: `.BAS`, 128-byte AMSDOS header (file type at byte 18, data length at 24, checksum of bytes 0-66 at 67) and tokenised Locomotive BASIC: per line u16 length, u16 line number, tokens, 0; a zero length ends.
Geometry (from the listing): copies at w = st..360 step st: (x*cos w, y, x*sin w); then rotation by angle 3 about Y, angle 2 about Z, angle 1 about X; parallel view, ORIGIN at (320,200) of 640x400 units.
Reader: `dreh.py` (uses `detok.py` for .BAS).
