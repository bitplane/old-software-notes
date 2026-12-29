# Explored (29 Dec 2026)

## For the writer / reviewer
Tried unless marked. Only from the source: tooltip behaviour in a browser (no browser in the box: the
JavaScript was read, the SVG checked), `--config` key list beyond those tried. Only from the package's
README: Inkscape command lines for offsetting cutting lines (not tried; `--verb` is gone from current Inkscape).

## Command line
- [x] --help (needs an output name too, else "You must supply an output file name" first)
- [x] --verbose  [x] --tooltips  [x] --config  [x] ~/tmtp.cfg  [x] --pattern --styles --client
- [x] --printgroups (one, two, unknown name, empty)  [x] --debug=dump, cfg,exit  [x] --cfgoptions=noinkscape
- [x] no -x options; space instead of = ; abbreviations --cli --pat --sty
- [x] missing client/pattern/styles/outfile (exit code 0), bad files (traceback), output folder missing

## Measurement file
- [x] cm, in, other unit (mm -> AttributeError '__conversion__'), no unit
- [x] float, string, int (not converted!), unknown type, no type, JSON number, comma decimal, broken JSON
- [x] dotted names, missing customername, & < in name (broken XML), non-ASCII (UnicodeEncodeError)
- [x] what each supplied design needs (each key removed in turn)

## Designs
- [x] a_line_skirt: ok with customer/Sacha, fails with customer/Susan (no waist_to_knee)
- [x] basic_shirt: ok with both
- [x] tests/: P_layout_test, Gridtest, P_marker_test_01/02 ok; P_spline_test fails (FudgeControlPoints)

## Drawing functions
- [x] points, addToPath M L C, helpers for cutting/dart/grain, Path, TextBlock, setMarker
- [x] mistakes: no label position, duplicate name, no styledefs/markerdefs update, other printer name
  (KeyError paper_width), class not PatternDesign, two pieces and row wrap, same letter, too wide
- [x] geometry functions, numbers checked: see the guide's "Geometry" list. Wrong: midPoint with n != 0.5,
  pntOnCircleX/Y with centre off the axis, squareLine with level or upright line, circles that miss
- [ ] connectObjects, controlPoints, interpolateBezierCurve, angleOfVectorP (source only)

## Output
- [x] size: no units on width/height; rsvg-convert default gives 93.75 %, -d 90 -p 90 gives true size (PDF page)
- [x] layers, ids, piece transforms, title block, test grid (clipped; path repeated 5 times)
- [x] per-path transform: written to the path, ignored by layout
