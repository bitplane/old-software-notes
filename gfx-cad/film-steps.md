# Screen actions

Start from a working editor and a writable `DRAWINGS:` drawer. First confirm a blank drawing can be created, saved and cold-reopened using [rehearsal.md](rehearsal.md). The plan uses a new landscape A4 sheet and the SHEET viewport. See [drawing.svg](drawing.svg) for the arrangement.

## Console and mouse

- Type from the empty `#` prompt. The `#` is displayed by X-CAD. **Return** means the Return key or the **Return** gadget on the cyan Verbs panel. **Action** means the colon key or the panel’s **Action** gadget, and opens or advances an identification stage. **Quit** on that panel clears a command in progress. Watch the prompt before entering the next command.
- In a `Loc` prompt, `X 60 36` is absolute X and Y in sheet millimetres. Repeat `X` before each pair. The bundled XMAC language manual shows the `X x y` syntax. In the examples below, a colon in a console line opens IDENTS. With a menu gadget that has already supplied the command and colon, type the coordinates from the `Loc` stage onwards. Submit the line with Return. Return at the next empty `Loc` finishes a repeating command. For a fixed-count group that waits after its last location, use Action to advance. Enter another command only after the `#` prompt returns.
- Keep `AUTORETURN ON` for the construction. A fixed-size group may advance as soon as it has its points. The dimension takes three points and an optional text origin. Use Return after the third point for automatic text placement. If `View` appears before `Loc`, press Action with no picks to select the sheet. The single-sheet recipe should go straight to `Loc`.
- Use `OPEN MENU SCREENMENU base:` and `OPEN MENU SCREENMENU vector:` from the console or their supplied **Base** strip controls. Open **Files** with `OPEN MENU SCREENMENU files:` and **TextDim** with `OPEN MENU SCREENMENU textdim:`. Move each strip by its title bar if it covers the geometry, and use its close gadget as soon as you finish with it.
- The controls below were identified in the menu data. Coordinates are in the strip bitmap from its content’s upper-left corner at original Amiga pixel size, excluding the title bar or frame. Use the icon and command prompt to check the position if the screen is scaled.

| Strip | Button and position | Console result |
| --- | --- | --- |
| Files | **NEW** at `(300,22)`, beside **LIST** and above **OPEN DWG** | Starts `OPEN NEW NAME`. Type `drawings:roller.xdr` and Return. |
| Vector | Tall yellow rectangle outline, left column at `(8,264)` | Starts `DRAW LINE RECTANGLE :`. |
| Vector | Circled **r**, left column at `(8,67)` | Starts `DRAW CIRCLE RADIUS` and waits for a number. Type the radius, then Action for the centres. |
| Base | Box with a small inset box at `(290,20)`, left of the pan arrows | Starts `ZOOM WINDOW :`. |
| TextDim | Lower orange **v** in the dimension group at `(551,29)` | Starts `DRAW DIMENSION LAYER 217 TYPE VERTICAL :`. The lower **h** at `(539,29)` starts the horizontal form on the same layer. |
| Files | **SAVE DWG** at `(260,32)`, under **UPDATE** | Starts `SAVE DRAWING NAME`. Enter the filename when using this control. The **UPDATE** button at `(260,22)` saves the active name. |
| Files | **OPEN DWG** at `(317,32)` | Starts `OPEN DRAWING NAME`. Type `drawings:roller.xdr` and Return. |

## Timed cues

| Time | Spoken cue | Picture and action |
| --- | --- | --- |
| 0:00 | 01 The gap | Open on the completed plan for a few seconds. Cut to the detail with the 46 mm dimension as the door thickness is spoken. Trace along the door with the native pointer. Cut back to the blank drawing for cue 02. |
| 0:30 | 02 Set out the plate | Open Files, click **NEW**, and enter the name. Set A4. Keep the lower readout long enough to see `MM`. Open Vector, click the rectangle icon, then type and submit the two corners. Hold on the result while the two plate sizes are read. |
| 1:12 | 03 Place the rollers | Move to the circled **r** button and enter the radius. Enter each centre as its own visible action. Keep the pointer between the centres as the spacing is spoken. |
| 1:52 | 04 Mark the holes | Enter radius 4 and put the axle holes into the circles. Enter radius 4.5 and place the four anchor holes, first on one long side and then on the other. Leave time to see the first hole appear. |
| 2:31 | 05 Bring the door through | Change to layer 7. Draw the two coloured edges, the direction arrow and its label. Hide the layer, hold on the clean plate for two seconds, then show the layer again. |
| 3:16 | 06 Read the gap | Click the Base zoom-window button and frame around the two facing arcs. Open TextDim and click the orange **v**. Enter the two exact tangent points and the placement point. Close the strip and hold on the 46 mm figure with both door edges legible. Leave the pointer beside the number while explaining the 3 mm on each side. |
| 4:06 | 07 Give the shop its drawing | Return to the plan framing. Place 40 mm across the door at the left and 128 mm below the plate. Add the title as the last drafting action. |
| 4:45 | 08 Save and return | Use Files → **UPDATE**. Close, then reopen through **OPEN DWG**. Cut over a restart if needed. End on a steady view of the reopened drawing. |

Record the native Amiga view with its proportions intact, within a 1920 × 1080 frame at 30 fps. Crop at the application’s edges and keep the lower console when entering commands. For cue 06 keep the number and both inner roller rims in frame together. Read the script in cue order. Match the pauses to the new geometry, using quiet gaps for the cursor moves and repeated points. Record one clean master take and take the cold-open and detail inserts from it. Use `shared/voice/speak OUT.wav "TEXT"` for the narrated cues.

## Coordinate recipe

All coordinates below are in millimetres from the bottom-left of SHEET. Enter the full command lines if a menu is unavailable. For the film, click the controls in the table where their commands match a recipe line. Typing and menu clicks can be mixed in the same command.

### 02 Sheet and floor plate

```text
OPEN NEW NAME drawings:roller.xdr
DEFINE SHEET ISO A4
SELECT ENVIRONMENT AUTORETURN ON
SELECT ENVIRONMENT ARCQUALITY FINE
ECHO LAYER LAYER 5-7,217
SELECT LAYCOLOUR COLOUR 1 LAYER 5-6 COLOUR 3 LAYER 7 COLOUR 2 LAYER 217
SELECT LAYER LAYER 5
ZOOM ALL
DRAW LINE RECTANGLE : X 60 36 X 188 156
ZOOM WINDOW : X 20 14 X 252 194
```

This is a 128 × 120 plate on layer 5. `(20,14)` and `(252,194)` are the working and final view corners. Check the chosen palette with the actual emulator before recording. The plate and rollers should read as the same solid colour, the door and its arrow as a second colour and the dimensions as a third. If a palette pen is hard to read, choose a visible one in Display or use `SELECT LAYCOLOUR` before drawing.

### 03 Roller rims

```text
SELECT LAYER LAYER 6
DRAW CIRCLE RADIUS 16 : X 124 57 X 124 135
```

If the circle command is still at `Loc` after the first centre, enter the second there. Otherwise re-enter the radius command for the second centre. The centre spacing is 78. The two rims approach most closely at `(124,73)` and `(124,119)`.

### 04 Axles and fixing holes

```text
SELECT LAYER LAYER 5
DRAW CIRCLE RADIUS 4 : X 124 57 X 124 135
DRAW CIRCLE RADIUS 4.5 : X 84 57 X 164 57 X 84 135 X 164 135
```

The two axle bores are Ø8, concentric with the roller rims. The four Ø9 holes form an 80 × 78 drilling rectangle, 24 mm in from each plate end and 21 mm in from each long edge. The radius-based tool accepts multiple centres. For the shot, let the audience see the first centre entry before moving on to the next.

### 05 Door representation

```text
SELECT LAYER LAYER 7
DRAW LINE : X 30 76 X 226 76
DRAW LINE : X 30 116 X 226 116
DRAW LINE : X 148 90 X 179 90
DRAW LINE : X 172 94 X 179 90 X 172 86
DRAW TEXT TEXT "DOOR TRAVEL" PARAMETERS FONT STANDARD HEIGHT 5 WIDTH 3 ANGLE 0 JUSTIFY LEFT : X 143 99
SELECT LAYER LAYER 5
ECHO LAYER LAYER 5-6,217
ECHO LAYER LAYER 5-7,217
```

Layer 7 shows the door and direction of travel. Finish each line command before starting the next one so the two door edges stay independent. Select layer 5 before hiding layer 7 because the active layer stays visible. The door faces are at Y=76 and Y=116. The clearances are `76−73 = 3` and `119−116 = 3`.

### 06 Clearance close-up

```text
ZOOM WINDOW : X 96 59 X 231 133
SELECT LAYER LAYER 217
SELECT TEXT PARAMETERS FONT STANDARD HEIGHT 6 WIDTH 3.5 ANGLE 0 JUSTIFY CENTRE
SELECT DIMENSION PARAMETERS UNITS MM TEXT POSITION HORIZONTAL BREAK PRECISION 0 SUFFIX " mm"
DRAW DIMENSION LAYER 217 TYPE VERTICAL : X 124 73 X 124 119 X 211 96
```

The expected measurement is **46 mm**, with the vertical witness line at X=211. The first two positions are the inner points on the roller rims, so enter them numerically. The third places the witness line and can be picked with the mouse after entering the first two. If the text lands awkwardly, leave the measurement intact and use the optional fourth location `(211,96)` for its text origin. Keep dimension text at least 6 mm high for the close-up, and preserve the real rendered number. As a check before the take run `MEASURE DISTANCE : X 124 73 X 124 119` and read 46 in the console.

### 07 Plan dimensions and title

```text
ZOOM WINDOW : X 20 14 X 252 194
DRAW DIMENSION LAYER 217 TYPE VERTICAL : X 30 76 X 30 116 X 46 96
DRAW DIMENSION LAYER 217 TYPE HORIZONTAL : X 60 36 X 188 36 X 124 23
DRAW TEXT LAYER 217 TEXT "BARN DOOR GUIDE" PARAMETERS FONT STANDARD HEIGHT 8 WIDTH 5 ANGLE 0 JUSTIFY LEFT : X 60 174
```

Expect **40 mm** at the left and **128 mm** below. The left dimension denotes the door faces. The bottom dimension denotes the plate ends. If the default dimension text shows decimals or loses the suffix, check `SELECT DIMENSION PARAMETERS` and the unit readout before capturing the shot.

### 08 Save and reopen

1. In Files choose **UPDATE** or type `SAVE DRAWING`. Use `SAVE DRAWING NAME drawings:roller.xdr` if the active name differs. Confirm the save, then type `CLOSE DRAWING QUIT` only once the save completes. Accept the close confirmation if shown.
2. Use `EXIT XCAD` and relaunch the editor for the cold check. Choose **OPEN DWG** or type `OPEN DRAWING NAME drawings:roller.xdr`. Decline the optional backup requester if it appears. Apply the full-view zoom box again if the view opens elsewhere.
3. Compare with the reference sketch. Check for the outer rectangle, two rims, two concentric axle bores, four fixing holes, two door edges, direction arrow and label, title and the three dimensions. Check that the door layer is visible and that the 46 mm number is readable in the ending crop.
4. Take the native file from the volume behind `DRAWINGS:` and capture its reopened picture for the filming job’s `testdata/`. Keep export trials off camera. The GFX-CAD guide gives syntax for DXF, IFF, plot and device outputs. Suggested starting commands are `OUTPUT DXF NAME dxfs:roller.dxf`, `PLOT IFF SOURCE DRAWING TO iffs:roller.iff` and `PLOT HPGL TO plts:roller.hpg`. Use fresh names. Document the exact geometry and reopen or read back each successful output in the recording job.
