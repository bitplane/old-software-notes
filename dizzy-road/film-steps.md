# Screen and recording plan

## Set up a clean take

From this plan directory run `./run-dizzy.sh :NUMBER /absolute/path/to/a/new-take` in a terminal on the capture machine, using an assigned hidden display and a new folder inside your own workspace. The launcher opens DOSBox-X at `C:\>`, with the July 1994 PC executable and the four original inputs from [input/](input/). It uses the workshop’s `programs/dizzy-road/original/dizzy.zip` by default. Supply that ZIP as a third argument if this plan has been copied elsewhere. The DOS session and all its writes are local to the new take. At the end, type `EXIT` at the DOS prompt and the launcher stops its display.

To focus the guest on the hidden display, use `DISPLAY=:NUMBER xdotool search --onlyvisible --class dosbox-x` to identify the window, then `DISPLAY=:NUMBER xdotool windowfocus ID` with that ID. Use `DISPLAY=:NUMBER xwininfo -id ID` for the capture rectangle. On the rehearsal it was 720×400, offset +80+40 inside the 800×480 display. Capture that client rectangle at 30 fps. Start from the full text frame, then crop to the upper-left active text when the menu or a single answer needs reading. Scale DOS text with nearest-neighbor filtering and keep its proportions. Letterbox into 1920×1080 where needed. The DOS program is keyboard-driven. Show typed letters and the prompt changing. A restrained underline or crop can direct attention when the program clears one prompt and opens another.

Menu letters act as soon as you press them. Use **Enter** after typing numbers, filenames and expressions. In the instructions below, **blank Enter** means Enter with no text. Allow the next prompt to appear before pressing another key. In particular, wait for the main menu to return after the point-list write and for `Input first station` to return at the end of an interval pass. Start a new take for a second recording attempt because Dizzy assigns new numbers after the highest point in the coordinate file and rewrites it when it exits.

## 1 · The bend and its inputs · 0:00–0:46

- Start with the left side of [the reference plot](rehearsal/plan.png), framed on the bend, springhouse and travel arrow. Give the viewer a few seconds to locate the road.
- Cut into DOS for the introduction. Type `TYPE SPRING.ASC` and Enter. The fields are point ID, northing, easting, elevation and description. Only the start has a supplied grade elevation. The other elevations are marked unknown here because the profile supplies the grades.
- Type `TYPE SPRING.SEQ` and Enter. The entire sequence is `.1 2 -3 4 5`. Point 2 starts the curve, point 3 is its center, and point 4 ends it. Briefly bring the minus sign into the crop as the narrator explains it. The layout is an 80-foot eastbound tangent, a 60-foot-radius left quarter circle and a 90-foot northbound tangent.

## 2 · Load the profile and slopes · 0:46–1:38

- Type `CLS`, then `TYPE SPRING.PVI`, then `TYPE SPRING.SUP`, each with Enter. Hold the three profile rows during the uphill and leveling lines. Shift attention to the two slope rows beginning `100` and `140` on each side. A side code of `-1` is left, `1` is right. At station 1+20 the left slope is −3% and the right slope is +1%, measured out from the center.
- Type `DIZZY` and Enter. On the startup prompts enter the following. Leave the defaults visible long enough to see the starting station and offsets before accepting them.

| Prompt | Input |
|---|---|
| Enter COGO file name | `SPRING.ASC` and Enter |
| Input first line of sequence file | `1` and Enter |
| Input last line of sequence file | Blank Enter, accepting line 1 |
| Enter PVI file name | `SPRING` and Enter. Dizzy also opens `SPRING.SUP`. |
| Enter first new point number | Blank Enter, accepting point 6 |
| Input station of point #1 | Blank Enter, accepting 0+00 |
| Input horizontal offset | Blank Enter, accepting zero |
| Input vertical offset | Blank Enter, accepting zero |

## 3 · Centerline stakes · 1:38–2:25

- Main menu **O** opens `Odd stations`. Type `120` and Enter. Hold on the result `6  1+20.00\Rt0.00`. Type `0` and Enter for the start (point 7), then blank Enter to leave the station prompt.
- Main menu **A** opens `All stations at a specific interval`. Enter `50` for the interval, `1` for the first station, and `265` for the last. Use plain numbers. Starting at 1 leaves the start stake already placed by **O**. The upper bound includes the road end at 2+64.25.
- Hold on the finished batch while the narrator points out the 0+80.00 and 1+74.25 rows. It includes these curve junctions and 2+64.25 along with the 50-foot intervals. At the next `Input first station` prompt, blank Enter returns to the main menu.

## 4 · Inside and outside stakes · 2:25–3:43

| Pass | Keys and entries | What to hold on |
|---|---|---|
| Left, inside | Main **C**, then **H**, `-8` Enter. **V**, `S` Enter. | Parameters screen with `-8` and `S`. **S** is typed at the vertical-offset prompt. The **S** row in the parameters menu sets the starting station. |
| Left stakes | Parameters **E**, main **O**, `120` Enter, `0` Enter, blank Enter. Then main **A**, `50` Enter, `1` Enter, `265` Enter, blank Enter at `Input first station`. | Point 16 at `1+20.00\Lt8.00` immediately after entering 120. Briefly show the remainder of the left pass. |
| Right, outside | Main **C**, then **H**, `8` Enter. Leave the displayed vertical offset at `S`. Parameters **E**. | Parameters screen with `8` and `S`. |
| Right stakes | Main **O**, `120` Enter, `0` Enter, blank Enter. Then main **A**, `50` Enter, `1` Enter, `265` Enter, blank Enter at `Input first station`. | Point 26 at `1+20.00\Rt8.00` immediately after entering 120. Let the right interval pass finish during the narration. |

## 5 · Export and save · 3:43–4:17

- Main **C**, then **H**, `0` Enter, **V**, `0` Enter, **E**. The exports now use the unshifted alignment.
- Main **T**, then **P**. Type `SPRING` and Enter. At `Is this point list to be transferred using TDS File Transfer? (Y/N)`, press **N**. Wait until the main menu actually returns. This produces the direct-form `SPRING.PL5`.
- Main **T**, then **R**. At `Enter road design file name`, type `SPRING` and Enter to write `SPRING.RD5`. The two TDS formats can share the same stem. The point list depends on the generated coordinate IDs in the ASCII file. The road file adds a start coordinate. Its vertical records end at station 150 in this run, so keep the original profile and use the ASCII stake elevations for the check on camera.
- Main **G**, then `SPRING.RL` and Enter. After it returns to the main menu, press **E** and wait for `C:\>`. This is the exit that writes the coordinates back to `SPRING.ASC`. To hold the roadline on screen, type `CLS` and Enter, then `TYPE SPRING.RL` and Enter. Crop in on `64=-60.000`. Make a short cut between the two TDS exports if needed to keep the roadline and main-menu exit legible.

## 6 · Read back the stakes · 4:17–4:46

- At DOS, type `CLS` and Enter, then `TYPE SPRING.ASC | MORE` and Enter. On page one, rows 6 and 16 are the center and left stakes at 1+20. Advance once with Space to find row 26 for the right stake at the same station.
- Cut between tight crops of those three rows as the narrator reads them. The four columns before the station label are point ID, northing, easting and elevation. Keep the elevations large enough to read at phone size. [The saved first page](rehearsal/saved-page-1.png) and [second page](rehearsal/saved-page-2.png) show what to look for.

| Point | Station | Northing | Easting | Elevation |
|---|---|---:|---:|---:|
| 6 · Center | 1+20 | 1012.84676 | 1117.10219 | 105.625 |
| 16 · Left | 1+20 | 1019.13386 | 1112.15523 | 105.385 |
| 26 · Right | 1+20 | 1006.55967 | 1122.04915 | 105.705 |

## 7 · Show the result · 4:46–5:08

- Make the finished figure after the take with `python3 plot-spring.py /absolute/path/to/take/dos /absolute/path/to/take/spring-plan.png` from this directory. The tool uses Python and Matplotlib. Its 1920×1080 image uses the saved ASCII stakes and exported Geodimeter geometry, with a contextual springhouse footprint. The shot is a companion plot, identified as such in its subtitle and narration.
- Start on the enlarged cross section so the 0.320-foot difference can be read. Finish on the full figure, with the line at station 1+20 linking the cross section back to the bend. Leave a short tail after the last line.

## Before handing in the film

Reopen from the DOS prompt with `DIZZY`. Use the same startup inputs as shot 2, accepting the new default point number of 43. **C** shows that number after reopening. Leave parameters with **E** and exit with main **E** to avoid making extra stakes. Keep a screenshot of the reopened job and the rendered figure with the drawing files. Compare the final data with the [rehearsal drawing manifest](rehearsal/README.md). Package the fresh saved files and their original input companions as the film brief calls for. Record the screen and narration locally and keep hosts, paths and the desktop outside the frame.
