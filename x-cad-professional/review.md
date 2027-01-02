# X-CAD Professional guide: review (2 January 2027)

Guide: `../guide.md`, written from disk 5 `XCdoc/` and `explored.md`, then followed in the running program
(same setup as `how-to.md`). Symbols: `../testdata/symbols/` (9 `.sym` files, each read back after a restart).

## Tried and found right (or corrected)
- The worked example, typed exactly. It had to be moved down: the panel hides the top of the sheet (above about
  14 in) and the command window everything below about 3 in.
- Position words x ix iy end mid org intof near generate chain loc lorg ia ref xlock; gridoff accepted; a word
  stays in force. Mouse points, grid snap, cursor readout.
- Symbols: define (requester, and typed name after `select environment filereq off`), draw, explode.
- Viewports: define, select, draw in it, move, close, open, list; the extra "Dimension viewport" prompt.
- Text: parameters font, boxed, slant; hardfonts; softfonts; `list hardfont`, `list patternfill`, a pattern fill.
- Attributes: add, verify, delete. Link equal, verify family, move, unlink family.
- Change: layer, font, arc, text height, dimension, polygon font null. Exclude, include, undo last.
- LIST depth, layer used/colour, text, dimension, softfont, viewport, image, directory, symbol, grid; verify
  entity count; measure angle, distance, area entity; journal; define image, zoom image, zoom window up.
- 3D: typed `draw line`, `draw circle`, `delete all:`, `verify all`, drawing with the mouse, ADD XCAD requester.

## Did not work
- `change attribute`: "Failed to load overlay: chgatt, error 1" (the module is on disk 1). Same for `draw box`.
- `draw text ... font HELV` and `font TIMES` drew nothing (HELV twice, TIMES once). No message read.
- `help manual`: no HELP word at the prompt; `?` and the Help button only list what is valid. The Amiga Help key
  (mapped to F9 for one try) showed nothing. How the manual window is opened is unknown.
- `draw component`: drew nothing (explore stage); not retried, as there is no help and no component to name.
- `list attribute` printed nothing in the journal, although `XCDATA:attribute` holds names.

## Not tried (the guide marks these (help) or names them only)
- Anything behind the dongle: save, close drawing, DXF, all plotting, 3D save.
- Netlists and their reports (netline and terminal drawing only, in the explore stage), LIST COMPONENT/NETWORK.
- Text fonts (DEFINE TEXT), DEFINE PATTERNFILL, DEFINE SOFTFONT, DEFINE LAYER, DEFINE SHEET, tablet, menus,
  executive files, AMIGADOS COMMAND, ZOOM MAP, SCROLL, ECHO LAYER/DEPTH/ENTITY, MOVE with COPY options beyond
  the basic ones, CHANGE STRING/XHATCH/ELLIPSE/SYMBOL, INCREMENT, TNODE and RECTANGLE of DRAW TEXT.
- 3D: the menu entries other than those above; SYMBOL, SURFACE, SREV, SPLANE, rendering, rotating the view.

## Uncertain
- `near`: a pick 0.3 in from the line found nothing, 0.05 in did.
- `ylock` and `gridoff` were not checked by their effect, only `xlock` and the snap.
- 3D point entry (each x, y, z word is a point of its own) is read from what was drawn; there is no help for 3D.
- Dongle behaviour of plot devices other than HPGL, Epson, IFF, raster, hardcopy is assumed from the help's list.
