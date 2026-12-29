# tmtp files

Input: design = Python 2 module with class `PatternDesign` and method `pattern()`. Measurements and
styles = JSON (see the guide). Reader for the output: `tools/read_tmtp_svg.py`.

## Output SVG (written by pysvg 0.2.1)
- `<?xml version="1.0" encoding="ISO-8859-1" standalone="no"?>`, root `svg` with `width`, `height` as bare
  numbers: drawing units, 90 per inch (CM = 35.4330708661). No viewBox. Root also carries `currentScale`,
  `fitBoxtoViewport`, `preserveAspectRatio`, `margin-*`, `companyName`, `designerName`, `patternNumber`,
  `client-name`, `xmlns:inkscape`, `xmlns:sodipodi`.
- `sodipodi:namedview` (fixed text, document-units "pt"); `defs` with the markers used.
- One `g` per group (`notes`, `pattern`, `reference`, or the design's own), `inkscape:groupmode="layer"`,
  `inkscape:label="Label-GROUP"`, `transform="translate(dx,dy)"` to put the drawing 'border' from 0,0.
- Inside: `g id="document.layout.PIECENAME.GROUP" transform=" translate(x,y)"` (autolayout).
- Objects: `path` (d with M, L, C, absolute; drawCenteredDart writes relative l, m), `line` (grain line),
  `circle` r=5 (points), `g`+`text` (labels). ids are `LETTER.name`, title block and grid `document.*`.
- Styles are inline `style` attributes. Nothing records the names of the styles, design or measurement file.
