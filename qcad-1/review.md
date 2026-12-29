# QCad 1.4.7: state of the guide

## Tried in the program (saved files read back)
All edit tools (attributes: dialog only, not applied); all snaps; all line tools; radius and other dimensions; arcs (centre, 3-point);
circles; text; hatch; layer add/hide; library insert; print preview; print to PostScript file; EPS export (attributes, colours, text,
hatch, dims rendered with Ghostscript); HPGL import; all 16 colour entries. The first-drawing walkthrough was followed, saved, QCad
quit and restarted, and the file reopened: entities exact (4 LINE, CIRCLE, 2 DIMENSION, TEXT). The clicks on dialog buttons and picks
were by script; the walkthrough text matches them.

## Only from the manual or program texts
Marked "(manual)" in the guide: parallel arc; select tools other than select all; measure tools other than two points; zoom entries
other than autozoom and zoom to page; hot keys (except O); clipboard; undo depth; redo; layer buttons other than +; Add file;
DGN; fonts, patterns, own libraries. DxfSplineSegments note is inferred from the settings file.

## Not tried
CXF save, DGN import, Help > Manual, copy/paste, redo, text arched down, fixed width, dimension label override.

## Seen once or uncertain: worth a retry
- Orthogonal and relative-angle lines made a line in one run; in three later runs the orthogonal tool showed its red preview but
  a click made nothing (X/Y or snap state may matter). The guide describes them as the manual does.
- White saved as 62=0 (one line drawn).
- Inch values left in qcad.conf after switching units back (one config, from the explore session; not reproduced on purpose).
- HPGL behaviour: one hand-written file. Bare ENTITIES-only DXF opening empty: one hand-written file.
- One early walkthrough run saved plate.dxf with no entities (scripted clicks had gone astray in that run); the clean rerun was right.
- The guide's "use Print instead of EPS" for dimensions: the PostScript print of a dimensioned drawing was not rendered.

## Earlier notes corrected
- Radius dimension does work (circle, position, line end): DIMENSION type 4.
- Closing a modified drawing asks to save; it is not silently lost.
- New drawings that look zoomed in / dimension text 0.2 came from leftover inch settings in the explore session's qcad.conf.
  testdata made before this stage should be checked for $DIMTXT and $PLIMMAX (lines.dxf and text.dxf are normal: 5 and 210x297;
  inch.dxf is inch on purpose).
