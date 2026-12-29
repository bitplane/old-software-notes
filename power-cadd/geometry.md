# Geometry, view and precision input

All screen coordinates below are for the 640 × 480 DOS canvas. Escape twice returns to the main menu. The coordinates used for the saved fixture geometry are drawing coordinates in inches.

## Points and attribute controls

Typed positions worked on LINE, CIRCLE, ELLIPSE and SPLINE. With a point pending, type for example `-2x0y` and press Enter. For an endpoint two inches right and one inch up from the drawing origin, use `2x1y` then Enter. GLINEA and GLINEB compare these typed endpoints byte for byte. Section 6.111 of the operations manual gives signed coordinates, decimal fractions, feet and inch notation, and unit suffixes. It also documents arrow-key moves of one unit or a numeric distance, with `DX` and `DY` as relative entry. The manual says an unqualified distance is an inch in US mode and a centimetre in metric mode. It says a click near an existing element can snap even without an explicit geometric facility. Press Enter instead of clicking to use the exact cursor location.

The small `−` and `+` controls in geometry menus change colour, structure, width, and layer for subsequent entities. The default bars showed 16, 1, 1, 1. Advancing all four produced 1, 2, 2, 2. Colour 1 was black against the black drawing background, so a valid new line appeared absent. A white arc became visible after reversing all four increments. The two saved arc files confirm that these values travel with the geometry. Changed attributes · Restored defaults

## Geometry commands

- **LINE → POINT/POINT** used two typed positions on a new drawing, with the two fixtures differing in the ending Y coordinate. [GLINEB after reopen](../testdata/glineb-reopened.png)
- **LINE → 4 DIRECTIONS**, **8 DIRECTIONS** and **ISOMETRIC** constrained three oblique mouse picks to horizontal, 45° and about 30° respectively. **SLOPE/POINT** opened a SLOPE value. Clicking it and typing `30` Enter, then picking (300,240), put a construction line across the canvas. Direction tests
- **LINE → CHAIN LINE** used three mouse points (110,280), (200,280), (200,370). It began drawing immediately after the second point and added the next segment from the previous end. Escape ended the chain and left its segments. Chain and rectangles
- **RECTANGLE → CENTER/POINT** at (130,115) with corner (179,155) gave corners around (80,76) and (178,155). **CONCENTRIC** accepted one centre (376,115) and two corner points (405,144), (439,176) for two nested boxes. Chain and rectangles
- **FILLET**, with `RADIUS 0.250`, accepted one pick on each leg of the inside corner, near (179,280) and (200,310). It inserted the rounded transition and shortened the legs. The manual describes picking the sides to keep and adjusting the radius by clicking its value. After fillet
- **CIRCLE → CIRCLE → CENTER/POINT** accepted (0,0) and (1,0) to produce a circle of radius 1 inch. [Reopened circle](../testdata/gcircle-reopened.png)
- Four circle variants worked together in a scratch drawing. **POINT/CENTER** took (165,122) and then centre (120,122). **CONCENTRIC** took (345,122), then (373,122) and (397,122). **3 POINTS** took (159,310), (121,272), (86,310). **RAD/POINT/POINT** took `1` Enter followed by (360,290) and (310,290). Circle variants
- **CIRCLE → ARC → RAD/POINT/POINT** opened the distance facilities at the bottom of its menu. Type `1` Enter, then enter `1x0y` Enter and `0x1y` Enter. This produced the upper right quarter circle, swept anticlockwise from right to top. Arc distance options · Visible arc
- **CIRCLE → ARC → 3 POINTS** opened the correct subtool. Entering the start, end and intermediate point as (1,0), (−1,0), (0,1) produced an empty saved drawing. Repeating with mouse points (320,215), (202,215), (261,155) showed a temporary full circle that cleared on Escape and again saved as an empty drawing. The operations manual §7.321 gives start, end and then a point on the intended arc. The mouse test remains unresolved. Temporary view
- **ELLIPSE → ELLIPSE → CTR/PT** used `RATIO`, then `2` Enter and `1` Enter. The field showed `RATIO 2.000`. With `SLOPE 0.000`, type (0,0) and (2,0). The 2-by-1 radii survived reopen. One reopen was clipped and a fresh GET with the view adjusted via WINDOW gave the whole ellipse. Ratio field · [Reopened ellipse](../testdata/gell-reopened.png)
- **SPLINE → NEW SPLINE** used four typed points (−2,0), (−1,1), (1,−1), (2,0). The CAD drew only crosses as points were picked. Click **DRAW SPLINE** to finish. **DELETE LAST** was visible below it. The saved spline passes through the four points. Point entry · [Reopened spline](../testdata/gspl-reopened.png)

## View controls

- **WINDOW → SET SIZE** accepted `8` Enter. The line rescaled and the locator updated. The manual specifies the distance as the width of the screen. **SET BOUNDS** accepted two opposite corners, (90,82) and (449,369), and reframed the view. Size · Bounds
- **+10** turned the first bank of layers into the bank 11–20. The manual specifies 120 layers and the adjacent minus control to return down through the banks. With bank 1–10 restored using two **−10** clicks, turning layer 2 off changed the menu label immediately and left the line on screen. **RELOAD** then hid the line. Clicking the ON part of **ALL ON/OFF** and reloading restored it. Bank 11–20 · Layer 2 hidden · Layer 2 restored
- The WINDOW View Locator and both groups of scale controls are live. The tested controls were `2` (top right) and `1/2` (below left), relative view factors. Section 7.45 of the operations manual also describes clicking in the drawing while in WINDOW without a pending operation to bring that point to the centre, and cancelling a slow redraw with a key. The window operations change the view of a drawing. Changed locator view

## Manual instructions still available for unverified operations

| Subtool | Operations Manual instructions |
| --- | --- |
| LINE → MODIFY, MODIFY ONE END | Pick the line. For MODIFY give the two new endpoints. For MODIFY ONE END pick near the end to move, then give the new point. §7.14–15 |
| LINE → TRIM, BREAK LINE | For TRIM, identify the limit first and click the line to trim. For BREAK LINE, select a line, then both ends of the piece to take out. §7.16–17 |
| LINE → TANGENT TO | Uses nearby round geometry to establish tangency. §7.105 |
| CIRCLE → TANGENT/TANGENT | Uses two tangency picks. §7.316 |
| ARC → TANGENT/TANGENT, CIRCLE → MODIFY | The arc variant takes two tangency picks. MODIFY takes a selection away from an endpoint and two new endpoints in anticlockwise order. §7.323, §7.33 |
| ELLIPSE → CTR/RAT/ROT, CONCENTRIC, ARC, MODIFY | CTR/RAT/ROT uses a centre, a radius and a direction with the preset ratio. CONCENTRIC repeats perimeter picks after a shared centre. ARC uses a centre and start/end in anticlockwise order. MODIFY selects an existing elliptical arc and then its replacement endpoints. §9.512–§9.54 |
| SPLINE editing | Select a spline so its points are shown. ADD POINT takes a new point between two existing ones. DELETE POINT picks the one to remove. MOVE POINT picks an old point then a new one. ENDPOINT SLOPE asks for an endpoint then a direction. §9.62–65 |
| Point facilities | LAST POINT takes the previous point. ALIGN uses X from the first pick and Y from the second. CIR CEN picks a round element away from its ends. MIDPOINT accepts a line or two free points. INTERSECT takes two elements. DIR/DIST takes heading and distance from the last point. HOLD replaces that reference point without yielding a construction point. PORTS ON enables exclusive snapping to ports on an entity. See §6.12. |
