#!/usr/bin/env python3
"""svgpng.py FILE.svg... - a PNG beside each SVG, drawn by librsvg"""
import sys, gi
gi.require_version('Rsvg', '2.0')
from gi.repository import Rsvg
import cairo
for f in sys.argv[1:]:
    h = Rsvg.Handle.new_from_file(f); _, w, k = h.get_intrinsic_size_in_pixels(); s = cairo.ImageSurface(cairo.FORMAT_RGB24, round(w), round(k)); c = cairo.Context(s)
    r = Rsvg.Rectangle(); r.x = r.y = 0; r.width, r.height = w, k; h.render_document(c, r); s.write_to_png(f[:-4] + '.png')
