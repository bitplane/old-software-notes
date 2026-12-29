# QCad 1.4.7 files

ASCII DXF, its own drawing format. No $ACADVER (R12-like), LF line ends, sections HEADER, TABLES, BLOCKS (empty), ENTITIES.
Samples: ../testdata. Reader: tools/qcaddxf.py.

## Header
$LIMMIN/$LIMMAX, $EXTMIN/$EXTMAX, $ANGBASE, $ANGDIR, $INSUNITS (4 mm, 1 inch), $DIMALT (same number as $INSUNITS: the
dimension unit, not AutoCAD's meaning), $DIMLUNIT (2 decimal; 5 seen for inch), $DIMASZ, $DIMTXT, $DIMRND, $DIMEXE,
$DIMEXO, $DIMAUNIT, $DIMADEC, $GRIDUNIT, $PLIMMIN/$PLIMMAX (page size, mm), $PSVPSCALE (drawing scale).
mm defaults: DIMTXT 5, DIMASZ 3; inch: DIMTXT 0.2, DIMASZ 0.125.

## Tables
LTYPE lists only CONTINUOUS (description "Ausgez"), although entities use DASH, DOT, DASHDOT, DASHDOTDOT.
LAYER: 2 name, 70=64, 62 colour, 6 style. No layer width. Visibility is not saved.

## Every entity
8 layer, 6 line style, 39 line width (0..8, stored as DXF "thickness"), 62 colour. Attributes are written on each entity.
**62 is not the AutoCAD colour index.** It is the position in QCad's own list: 0 black, 9 blue, 10 green, 12 red, 14 yellow
(checked); the rest of the list looks like Qt's: 1 dark blue, 2 dark green, 3 dark cyan, 4 dark red, 5 dark magenta,
6 dark yellow, 7 light grey, 8 dark grey, 11 cyan, 13 magenta, 15 white (inferred).

## Entities seen
POINT, LINE, CIRCLE, ARC (always counter-clockwise; a clockwise arc is written with its ends swapped), TEXT, DIMENSION,
HATCH.

TEXT: 10/20 position, 40 height, 50 angle, 72 0 left / 1 centre / 2 right, 1 text in Latin-1. 7 is not a style name:
`Font#letterspacing#wordspacing` (e.g. Normal#2.000000#6.000000), or `Font_ri#radius#ls#ws` for text arched upward.
A multi-line text is one TEXT per line.

DIMENSION: no block and no text geometry; 1 is `label;upper;lower`-like (";;" = measured value, "ø;+0.1;" seen).
70: 0 linear (50 = 0 horizontal, 90 vertical; 13/23 and 14/24 the measured points, 10/20 the dimension line),
1 aligned (also the diameter dimension, label "ø"), 2 angle (13,14,10,15 = the two lines, 16 = position),
7 = the Arrow tool (13/23 tail, 14/24 head): not a standard DXF type, other programs may reject it. Radius: not seen.

HATCH: 2 pattern name (= file name in /usr/share/qcad/hatches), 70=0, 91 loops, 72 edge type (1 line: 10/20, 11/21;
2 circle/arc: 10/20 centre, 40 radius, 50, 51, 73), then 75, 76, 52 angle, 41 factor. It has its own loop layout
(edge type per edge, loop count as 91): check against a sample before assuming AutoCAD's order.
