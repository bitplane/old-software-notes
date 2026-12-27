# Screen sequence and voice cues

The target is 5:15. The times are starting points for the edit. The numbers
match [script.txt](script.txt). Let the pointer arrive and leave the prompt
or reading visible while the narrator talks. Use the blank sheet prepared
in [rehearsal-notes.md](rehearsal-notes.md).

| Time | Line | Action |
| --- | --- | --- |
| 0:00 | 01 | Open on the finished part for a few seconds. Move along its three holes toward the pull tab. Cut to the blank sheet as line 02 starts. |
| 0:17 | 02 | Show the UltraDesign banner. Open Setup → Margins, pause on X/Y Snap and View Max, then Cancel. In the drawing, move the crosshair to the first vertex and let the top readout settle. |
| 0:37 | 03 | Open Draw → Lines. Click outline points 1 and 2. |
| 0:54 | 04 | Pick points 3 and 4. Hold at the new shoulder and show the beginning of the tab. |
| 1:09 | 05 | Pick points 5 through 9. Keep the pointer visible down the two clipped corners and back up to the main body. |
| 1:29 | 06 | Pick points 10 and 11, then right-click on the canvas. The prompt returns to Set Start Point of Line. |
| 1:45 | 07 | Open Draw → Ellipse/Circles. Pick the first center and move to the first radius point. |
| 2:02 | 08 | Hold on the Radii reading and green preview. Click the radius point, then the ink-and-quill Render gadget. |
| 2:19 | 09 | Pick the second center and its radius point, then Render. Let the green preview sit briefly before each render. |
| 2:36 | 10 | Repeat for the third hole. Move along the center row once the three holes are on screen. |
| 2:57 | 11 | Open Draw → Dimensioning. Pick the first two centers. Move above the plate to the line pick and show Dim Text 40.0 before clicking. |
| 3:15 | 12 | Render. Pick the middle and last centers, place the second dimension line and Render. Hold long enough for both 40.0 labels to be read. |
| 3:38 | 13 | Open Draw → Text. Use ABC, type and confirm the title. Place it above the dimensions and Render. |
| 4:00 | 14 | Use ABC for each of the three diameter strings and the units. Show the first entry and placement in full. Allow the other three to appear as they are named or indicated. |
| 4:30 | 15 | Switch to Draw → Lines and repaint. Hold the full part, then cut in closer to the two pitch labels and three drill sizes. |
| 4:48 | 16 | Save As and load the UVW again. Allow the reopened full view to hold to about 5:15. |

## Menus and picks

Hold the right mouse button on the top strip, move to the menu item while
holding, then release over it. All other picks and gadgets below are left
clicks. In the rehearsal, Draw's heading was near (286,25) in the 960×720
FS-UAE window. Holding there and releasing at X=335, with Y=51, 65, 78 or
91, chose Lines, Ellipse/Circles, Text or Dimensioning. Pause for the menu
item to highlight before releasing and confirm the new mode in the title
strip. The Draw entries
show F1–F4 but use the menus in FS-UAE. F4 quit the emulator in rehearsal.

Each drawing row gives the exact CAD point and the corresponding **window**
pixel. Confirm the readout before committing, since it can skip some
millimeter values between adjacent screen rows. Apply any window offset
only if driving absolute X screen coordinates. For example, for the first
vertex, use:

    xdotool mousemove --window "$window" 183 410

Use the mouse, or move smoothly between targets if driving it remotely.
For reliable scripted X events, let the pointer settle and leave each
button down for about 0.1 s before releasing. Reframe in the edit and keep
the calibrated full view in the emulator during all coordinate picks.

### Outline in Lines

Use the plain line tool, the slanted single stroke around (76,379) on its
toolbar, if a different mode is active. Start the outline as one chain.
Click the start again to close it, then right-click within the canvas
at a free spot such as (250,475) to end the chain.

| Point | CAD X,Y | Window X,Y |
| --- | --- | --- |
| 1 | 20,43 | 183,410 |
| 2 | 176,43 | 700,410 |
| 3 | 176,50 | 700,393 |
| 4 | 198,50 | 773,393 |
| 5 | 206,58 | 800,375 |
| 6 | 206,70 | 800,348 |
| 7 | 198,78 | 773,329 |
| 8 | 176,78 | 700,329 |
| 9 | 176,85 | 700,313 |
| 10 | 20,85 | 183,313 |
| 11 | 20,43 | 183,410 |

### Holes in Ellipse/Circles

The first click is the center and the second is the point whose X and Y
differences are the two radii. Read Radii at the top before clicking the
second point. The default sweep is a full turn. After the radius pick,
the top says Select Option or Render. Use the ink and quill near (76,454).
Each render returns to Set Center of Ellipse. If a radius needs correcting
before rendering, click the second ellipse gadget at (76,267) and enter
the radius point again.

| Diameter | Center CAD / window | Radius point CAD / window |
| --- | --- | --- |
| 6 | (48,64) / (276,362) | (51,67) / (286,353) |
| 12 | (88,64) / (408,362) | (94,70) / (428,347) |
| 18 | (128,64) / (541,362) | (137,73) / (571,341) |

### Pitch in Dimensioning

The prompts are Set First Witness Point, Set Second Witness Point,
Set Dimension Line, then Select Option or Render. Use the same center
coordinates as for the holes. The first dimension goes from (48,64) to
(88,64). The third pick is (68,101), window (342,275). Then click the
Dimensioning ink and quill at (76,488). The second goes from (88,64)
to (128,64), with its third pick at (108,101), window (475,275).
Click the same ink and quill again.

### Title and hole labels in Text

The ABC gadget is at (76,256). The requester remembers the previous string.
Hold Backspace until the entry is empty, then type the new string and press
Return. When the prompt says Place Text Handle, pick the position below.
The default alignment is centered. If it has changed, use the button with
two arrows facing inward at (76,331). The Text ink and quill is at
(76,516). Click it after each position pick.

| String | CAD handle | Window X,Y |
| --- | --- | --- |
| SEED METERING SLIDE | 113,117 | 492,240 |
| DIA 6 | 48,29 | 276,441 |
| DIA 12 | 88,29 | 408,441 |
| DIA 18 | 128,29 | 541,441 |
| ALL IN MM | 182,29 | 719,441 |

### Save and reopen

1. Switch back to Draw → Lines. Use Display → Repaint or lowercase R. In
   Project → Save As, the requester should say Save Drawing File and the
   Path should be Test:. Click Entry around (300,458), type
   **metering-slide**, and press Return to commit the field. Then click
   **Save** at (332,479). The program appends .uvw.
2. For the on-camera reopen use **Project → Load**. Select
   **metering-slide.uvw** in Test: and click **Load**. Wait for **File Loaded Successfully** in the title strip. The last caption
   can appear several seconds after the first lines. If the old view persists or looks empty, choose **Display →
   Zoom → Full**. Confirm the three holes, the two 40.0 labels and the row
   of diameter labels. This gives the closing view. Use a separate
   off-camera restart and load for the preservation screenshot.

## Framing

Keep the mouse pointer, menu title, and selected menu item visible through
each menu action. The full take is the 960×720 emulator window, with the
program running from about X=52 to 906 and Y=19 to 702. At edit time, the
working strip across the lower middle is about X=172 to 801, Y=227 to 447.
A tighter crop there makes the two pitches and the diameter labels legible.
For the radius and dimension preview readings, keep the top prompt strip
in frame and hold long enough to read it. Cut back to the full film view
before showing an ink-and-quill click, so the viewer can see where it is.
Keep audio with the cursor action rather than reading over a completed
drawing. Use 1920×1080 at 30 fps for the film master.
