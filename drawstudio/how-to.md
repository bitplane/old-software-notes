# DrawStudio Lite 2.0.0: how it works, from using it

Positions are Amiga pixels on the 640x512 screen (the film shows them at 2x).

## Setting up
- Settings > Display picks the screen mode and the "page buffer": 1-bit (what it starts with), 8-bit grey, 8-bit colour or 24-bit. **Only grey and 24-bit show see-through colours.** With 24-bit and a 256-colour 640x512 screen it dithers, and looks very good. Settings > Save settings writes `DrawStudio Lite.prefs` next to the program.
- Layout > Pages: list of pages, presets A3 A4 A5 US Letter, US Legal, wide tractor, custom; landscape tick box. The page is A4 portrait to begin with. View > Full page afterwards, because the zoom doesn't follow.
- A5 landscape at "full page": page corner at (84.0, 69.7), 0.8835 pixels to a point.
- Escape closes a window. **On the main window it means "close the project"**, so don't press it there.
- The pointer turns into a stopwatch while it works. Hold the mouse still over a button for a speech bubble that explains it.
- With a tool in the middle of a path, moving the mouse off the page area scrolls the view.

## Toolbox (x 22 or 49)
| y | left | right |
|---|---|---|
| 37 | arrow: select, move, scale by the handles | rotate |
| 62 | hand: scroll | magnifier |
| 87 | freehand | text |
| 112 | straight line | Bezier curve |
| 137 | rectangle | rounded rectangle |
| 163 | ellipse | arc |
| 199 | pen colour (20) | fill colour (51) |
| 219 | dashes | |
| 239 | line width | |
| 258 | shape at the start of a line | shape at the end |

- Rectangles go corner to corner. **Ellipses start from the centre.** (Preferences > Creation may change it.)
- Arc: drag out the whole ellipse first, then press where the arc should start and drag round to where it ends.
- Bezier: click for a corner, press and drag for a smooth point, double-click for the last point.
- Text: click for the start of the baseline and type. The new text gets the current fill when you pick another tool.
- The colour, dash, width and end buttons open a list when clicked. Clicking an entry changes the selected objects and what's drawn next, and closes the list. If you open another without choosing, both stay open.

## Menus
Project: New, Open, Place, Save, Save as, Close, Print, Export > Bitmap, About, Info, Quit.
Edit: Undo, Redo, Cut, Copy, Paste, Delete, Clone (one copy, shifted), Duplicate, Select all.
View: zoom levels, Full page, Selected objects, Redraw level (wireframe, draft, PostScript, full), Bitmaps, grid, rulers, print margins.
Layout: Grid, Layers, Pages, Rulers, Snapping, Snap to grid, Snap to object.
Object: Attributes, Specs (exact size, place and angle), Group, Ungroup, Convert to > Bezier or Bitmap, Arrange > front, back, up, down, Align.
Effects: Rotate right/left > 90 45 30, Rotate 180, Rotate, Flip horizontal/vertical, Warp, Rexx.
Text: Font, Size, Alignment, Font manager. (No text on a curve in Lite.)
Bezier: Edit/Add/Delete points, Make open/closed, Make/Split compound, Cut, Merge, Join.
Settings: Prefs, MUI settings, Display, Save settings.

## Windows
- Attributes: pen and fill can each be none, solid, pattern, gradient or bitmap, each with an Edit button that opens a list. Other pages: line width, join, dash; line ends; preview. Tick boxes choose which of these it changes. It shows its own last settings, not the selected object's.
- Colours, patterns and gradients are lists with pictures, and can be loaded and saved. Ready-made ones include metallic, spheres and bubbles.
- Colour editor: colour wheel, value, RGB sliders, opacity slider.
- Gradient editor: type, colour spread (RGB, HSV1, HSV2, step), speed, angle, a box to drag the centre in, preview, up to 16 colours. It shows an offset of -19 for a list entry stored as -25, so the box counts in 3/4s.
- Pattern editor: 8x8 pixels to click, foreground and background colours.
- Bitmap fill: stretch to the object, or tile at a chosen DPI.
- Duplicate: number of copies; move, scale and rotate each one or over all of them; fade the pen or fill to another colour; add in front or behind.
- Warp: skew, perspective, bend, wave, wedge, bulge, or drag your own envelope. Has a preview.
- Align: to each other or the page; align or distribute; top, centre, bottom, height; left, centre, right, width.
- Rexx: runs scripts. It comes with bursts, stars, polygons and shadows.
