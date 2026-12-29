# Dimensions, text and sections

Tests use the 19 October 1992 DOS build, VGA 640 × 480 and US units unless specified. For file evidence and before/after pairs see the [test drawings](../testdata/README.md).

## Dimensions

**DIMENSION → HORIZONTAL** at (550,20) accepted two free points typed as `-2x0y` and `2x1y`, each followed by Enter. A preview appeared before storage. **MOVE DIMENSION** at (550,86) and a canvas click at (265,150) moved the dimension line. **MOVE LABEL** at (550,95) and a click at (248,128) displaced the label separately and added a short leader. The arrow setting at Y104 became **EXTERNAL ARROW** after one click. One click each at Y129 and Y138 changed **FT/IN MARKS** to **INCH** and `RESOL. 0.016` to `RESOL. 1/32`. **ACCEPT** at Y156 committed the preview. It reopened as one horizontal 4-inch dimension with two extension lines and external arrow heads. Adjusted preview · [Reopened appearance](../testdata/cdim-reopened.png)

The manual §8.5 describes measuring a line instead of entering two independent points, parallel and vertical projection, angular picks in first arm → vertex → second arm order, and selecting a circular element for radius or arc length. The placement menu also offers **CANCEL**, **TEXT=** height, **ARROW=** size and a layer control. The manual describes cycling unit displays and fractional or decimal resolution. Check the preview before accepting.

## Text

For a new label, open **TEXT → EDIT/INSERT**, click its insertion point, type the words, then press Enter to commit the current line. Another insertion caret appears below it at the **SPACING** interval. Escape ends the insertion. In this tool, typing `-1x0y` at the starting caret inserted it literally as text. Use a canvas pick for the insertion point when using this procedure. `SIZE=` at Y86 accepted `.5` Enter, giving size `0.500` and automatic spacing `0.833`. The word MARK was set with font 0, left justification, zero rotation, and **NORMAL**. [Whole result after reopening](../testdata/ctexta-reopened.png)

Click **FAST TEXT** or **REAL TEXT** at Y45 to toggle the active screen mode. Fast text shows ordinary small screen lettering over a bracket marking the plotted extents. Real text displays scaled outlines of the characters. Real · Fast. The manual §8.6 describes the rotation and line spacing fields, left/centre/right justification, two bundled fonts (`0` and `1`), and normal/bold/italic/underline. It says to use **MOVE TEXT** and pick the text for an interactive move. The attempted origin and destination picks did not visibly move the existing letters. Move trial.

## Sections and hatching

Draw a rectangle first, then open **SECTION**. **ADD ENTITY** highlights the whole rectangle from a click on one edge. **CANCEL LAST** at Y45 removes the last selection. **CANCEL ALL** at Y53 clears the pending boundary. Set **DIRECTION** by clicking the value and typing an angle followed by Enter. The first **DISTANCE** row is the hatch spacing, `0.250` inches here. Click **FILL** at Y70 after selecting the boundary.

On a rectangle with exact corners (−2,−1) and (2,1), 45° at this spacing drew partial hatch strokes and then reported `INVALID BOUNDARY DESCRIPTION`. Reopening the saved rectangle with **ADD ENTITY** and repeating at 30° completed the hatch across the whole area. If the error occurs, remove the partial hatch or reopen the clean boundary before retrying with a different angle. 45° warning · 30° full section. With **ADD ELEMENT**, picking the four edge midpoints individually produced the same complete rectangular hatch. With **ADD POINT**, clicking (100,115), (280,117), (195,270) and the first point again produced a triangular patch of hatch with no persistent outline. Edge picks · Point-defined boundary. The lower two fields both read **DISTANCE** in this build, so their behavior needs separate verification.

To edit `MARK`, pick the Fast Text bracket's origin at (57,286) in the reopened view. The original text appears at the bottom. **Home** puts the caret before it, **Delete** removes a character and typing inserts characters before the caret. Home, Delete four times, then `MARS` and Enter replaced the word without moving its origin. **End** went to the last field column, so it was unsuitable for replacing the last letter directly. Editing the original at the bracket origin · Replacement

## Drawing setup and further previews

**DWG SET UP → SET SCALE** takes two distances. `1` Enter then `2` Enter displayed `SCALE IS 1.000 /2.000`. The already drawn four-inch edge kept its on-screen length, and a fresh horizontal dimension on it showed `8"`. A view zoom is a separate setting. To use geometry for one ratio operand, click **LINE LENGTH** at Y375 while the operand is pending, then click the straight element. `1` followed by the top edge of the four-inch rectangle displayed `1.000 /4.000`. **ARC LENGTH** and **RADIUS** are the other distance facilities in the menu. Ratio · Measured dimension · Line as ratio operand

For **SET ORIGIN**, click the corresponding menu row, then click a location or enter a point. Picking the rectangle's upper left corner before drawing a line from `0x0y` to `1x0y` made the new line start at that corner. The drawing stays in place on the screen. The manual §10.3 says scale and origin are operational settings and recommends dimensioning again after a scale change. Test line

**DIMENSION → VERTICAL** with opposite points of the 4-by-2-inch rectangle previewed `2"`. **ANGULAR** used top right, top left, then bottom left and previewed `270^`, confirming the order picks the anticlockwise sweep. **RADIAL** and **ARC LENGTH** picked the circle near its rightmost edge, giving `1"` and `6 9/32"` previews at the tested resolution. **LABEL** clicked an arrow tip and typed `EDGE`, producing the leader preview with an extra **ROTATE DIMENSION** control. Escape cancelled these previews. Vertical · Angular · Radius · Arc length · Leader
