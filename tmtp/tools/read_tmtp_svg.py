#!/usr/bin/env python3
"""List what is in an SVG written by tmtp (mkpattern): page size, groups, objects, extents in cm.
   usage: python3 -I read_tmtp_svg.py FILE.svg ..."""
import re, sys, xml.etree.ElementTree as ET

CM = 90 / 2.54                      # tmtp drawing units per centimetre
SVG = '{http://www.w3.org/2000/svg}'

def extent(el):
    """x0, y0, x1, y1 of one object in drawing units, before transforms (control points included)"""
    tag = el.tag[len(SVG):]
    if tag == 'path':
        n = [float(v) for v in re.findall(r'-?\d+(?:\.\d+)?(?:e-?\d+)?', el.get('d', ''))]
        if re.search(r'[a-z]', el.get('d', '').replace('e-', '')):
            return None             # relative commands (drawCenteredDart): not worked out here
        xs, ys = n[0::2], n[1::2]
    elif tag == 'line':
        xs = [float(el.get('x1')), float(el.get('x2'))]
        ys = [float(el.get('y1')), float(el.get('y2'))]
    elif tag == 'circle':
        xs, ys = [float(el.get('cx'))], [float(el.get('cy'))]
    else:
        return None
    return min(xs), min(ys), max(xs), max(ys)

for name in sys.argv[1:]:
    try:
        root = ET.parse(name).getroot()
    except ET.ParseError as error:   # e.g. output made with --cfgoptions=noinkscape
        print('%s: not well-formed XML: %s' % (name.split('/')[-1], error))
        continue
    w, h = float(root.get('width')), float(root.get('height'))
    print('%s: %.2f x %.2f cm at 90 units per inch' % (name.split('/')[-1], w / CM, h / CM))
    for layer in root.findall(SVG + 'g'):
        print('  group %s' % layer.get('id'))
        for el in layer.iter():
            box = extent(el)
            if box:
                print('    %-6s %-22s x %7.2f..%7.2f  y %7.2f..%7.2f cm' % ((el.tag[len(SVG):], el.get('id'))
                      + (box[0] / CM, box[2] / CM, box[1] / CM, box[3] / CM)))
