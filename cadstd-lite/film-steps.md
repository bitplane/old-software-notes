# The film: steps, commands and times

CadStd Lite 3.6.4 in a 960x540 window, shown at twice the size, 1920x1080. We tried 1280x720 and the full 1920x1080 too: enlarging by 1.5 blurred the spokes, and at full size the prompt line was too small to read. Every step was done in the real program at hand speed, in one unbroken recording of 317 s of steps. The saved file has 79 objects, which is every one we drew. The words are in `film-script.txt`.

- `[x,y]` is a click at that place on the sheet, in inches, and it snaps to the 1 inch grid. `(x,y)` is a click with no snap.
- "Icon" is one of the buttons on the right. The seven snap buttons are at the right end of the second row.
- Speed is how much the recording was sped up. x1 is untouched.

Before recording, we cleared the program's own settings. Its first window shows the author's name, so we pressed Next there first, and the recording starts at the Startup Wizard.

| Line | Step | Command or mouse action | Seconds | Speed |
|---|---|---|---|---|
| a1 | finished bicycle without figures or grid, the drawing area only, enlarged three times | none | | |
| a2 | finished drawing with its figures | none | | |
| a3 | the prompt line, enlarged three times | Circle icon, pointer along the prompt line, two clicks for a small circle, right click. Recorded by itself | 10.5 | x1.4 |
| b1 | new drawing | Startup Wizard: Blank Drawing, Next | 3.6 | x1 |
| b2 | paper scale | Paper icon. (Paper) `1`, (Real World) `8`, press `=`. The scale shows 0.125 | 5.8 | x1 |
| b3 | zero in the middle | Offset X `-44`, Y `-34`, OK | 4.8 | x1 |
| b4 | grid | Grid icon. X `1`, Y `1`, OK. Home. File > Save Settings | 10.3 | x1.15 |
| c1 | closer | Zoom In icon | 1.8 | x1 |
| c1 | tyre | Layer 4, line type User Defined, width `1` Enter. Circle icon. [0,0] | 8.2 | x1 |
| c2 | its size, typed | X box `12.5` Enter, Y box `0` Enter | 3.2 | x1 |
| c3 | rim and hub | right click. Layer 0, line type Visible. Circle icon. [0,0] [12,0], [0,0] [1,0], right click | 10.7 | x1.4 |
| c4 | one spoke | Line type Thin. Line icon. [0,1] [0,12], right click twice | 6.8 | x1 |
| c5 | array | **Array 1 (Polar)** icon. `23`, `15`, OK. [0,7] picks the spoke, right click, [0,0], right click | 10.9 | x1 |
| c6 | save | File > Save, `C:\cad\wheel.cad` Enter | 5.2 | x1.2 |
| d1 | a new sheet | File > New, Blank Drawing, Next | 5.3 | x1.4 |
| d1 | closer | Home. Zoom Window icon. (-49,-26) (49,24), right click | 6.5 | x1.4 |
| d2 | the back wheel | **Include File** icon, double-click wheel.cad. [-21,-8], angle `5` Enter | 6.1 | x1 |
| d3 | the front wheel | [21,-8], angle `0` Enter, right click | 3.8 | x1 |
| d4 | unselect | Unselect > All | 2.5 | x1 |
| e1 | red, one inch wide | Layer 7, line type User Defined, width `1` Enter | 5.2 | x1.4 |
| e1 | frame | Line icon. [-3,-10] [-11,14]; [-10,11] [11,11]; [10,14] [13,5]; [13,6] [-3,-10]; a right click after each, one more at the end | 13.7 | x1.4 |
| e2 | thinner to the back | width `.7` Enter. Line icon. [-21,-8] [-10,11]; [-21,-8] [-3,-10] | 10.2 | x1.6 |
| e3 | fork | B-Spline icon. [13,5] [15,0] [17,-6] [21,-8], right click | 5.3 | x1 |
| e4 | mudguards | Layer 2, width `.5` Enter. Arc from centre icon. [-21,-8] [-7,-4] [-35,-4]; [21,-8] [25,6] [7,-12], right click | 12.6 | x1.3 |
| f1 | saddle | Layer 6. B-Spline icon. [-17,14] [-17,17] [-11,15] [-5,16] [-5,14] [-11,13] [-17,14], right click | 9.7 | x1.2 |
| f2 | corners only | **Select > Vertex Win**. Box from (-19,12.4) to (-3,18.5) | 4.8 | x1 |
| f3 | move them | Move icon. [-11,14] [-12,17], right click. Unselect > All | 7.7 | x1 |
| f4 | bars | width `.8` Enter. B-Spline icon. [10,14] [14,16] [12,19] [4,17], right click | 7.3 | x1.3 |
| g1 | close up | Zoom Window icon. (-25,-18) (9,0), right click | 5.4 | x1.5 |
| g1 | two chain wheels | Layer 1, width `.4` Enter. Circle icon. [-3,-10] [1,-10]; [-21,-8] [-19,-8], right click | 10.2 | x1.5 |
| g2 | chain | Line icon, pointer into the drawing. **Snap button 2** (line touching two circles). Click the circles near [-21,-6] and [-3,-6], right click | 6.8 | x1 |
| g3 | lower run | Snap button 2 again. Click the circles near [-21,-10] and [-3,-14], right click twice | 6.5 | x1.2 |
| g4 | crank and pedal | Layer 0, width `.7` Enter. Line icon. [-3,-10] [3,-12]; [1,-12] [5,-12] | 11.0 | x1.6 |
| g4 | the trap | Array 1 (Polar) icon. The window still says 23 and 15 | 1.6 | x1.6 |
| g5 | old numbers | OK. Click the crank at (-1,-10.7) and the pedal at (4.6,-12), right click, [-3,-10]. A wheel of cranks appears. Right click | 7.7 | x1.5 |
| g6 | undo | **Undo**, once. All 46 lines go | 1.6 | x1 |
| g7 | the right numbers | Array 1 (Polar) again. Double-click, `1`, double-click, `180`, OK. Same clicks, right click | 12.1 | x1.5 |
| h1 | whole sheet | Home icon | 1.7 | x1.6 |
| h1 | ground | Line type Visible. Line icon. [-36,-21] [36,-21], right click twice | 7.2 | x1.6 |
| h1 | closer again | Zoom Window icon. (-49,-28) (49,22), right click | 4.6 | x1.6 |
| h2 | wheelbase | Layer 3, line type Thin. Horizontal Dimension icon. [-21,-8] [21,-8] [0,-24], right click. It writes 42.000 | 10.1 | x1.25 |
| h3 | wheel | Vertical Dimension icon. [21,-21] [21,5] [39,-8], right click. It writes 26.000 | 5.8 | x1 |
| h4 | no decimals | Dimension settings icon. Accuracy, General `0`, OK. The two figures change to 42 and 26 | 5.5 | x1 |
| h5 | whole sheet | Home icon | 1.5 | x1.5 |
| h5 | title | Text icon. `BICYCLE`, size 5, OK. [-9,27], angle `0` Enter, right click | 10.5 | x1.5 |
| h6 | arrow and note | Arrow icon. [-28,0] [-33,9] [-34,9], right click. Text icon. `24 SPOKES`, size 3, OK. [-43,10], angle `0` Enter, right click | 16.0 | x1.5 |
| i1 | save, and put the figures away | File > Save, `C:\cad\bicycle.cad` Enter. Layer 0. Untick layer 3 | 9.0 | x1 |
| i2 | the bicycle by itself | Zoom Window. (-49,-26) (49,24), right click | 5.1 | x1.3 |
| i2 | dots off | Grid list on the right: Off | 3.0 | x1.3 |
| i3 | look at it | none | 2.5 | x1 |

The film ends on the picture of a1 again, held for three seconds after the last word, and an end card.

## Running time

| Part | Starts at |
|---|---|
| Opening | 0:00 |
| Sheet | 0:24 |
| Wheel | 0:52 |
| Two wheels | 1:38 |
| Frame | 2:03 |
| Saddle | 2:41 |
| Chain | 3:09 |
| Figures | 4:01 |
| Finishing | 4:50 |
| End card | 5:11 |
| End | 5:15 |

## Things to watch

- Right click only when a tool is running. With no tool running, a right click or Escape starts the last tool again.
- One right click ends a spline. A line needs two.
- Zoom Window stays on until a right click. Without it, the next clicks zoom again.
- The snap buttons stay grey until the pointer has been over the drawing.
- Clicks above the drawing area are lost, so the bicycle needs some room over the saddle.
- The layer you are drawing on can't be put away: "Can't turn off the active layer".
- Undo goes grey after saving.
- The crank and the pedal share a point. A second click there unselects the first, so click them well apart.
- The copies from Polar Array are purple only while the tool runs, and the right click that ends it unselects them. A wheel from Include File stays selected after its right click, and so does whatever Move has moved.
