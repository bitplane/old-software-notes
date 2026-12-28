# Recording the canoe paddle pattern

## Start in a private DOS drive

Run [start.sh](start.sh) from a shell with DOSBox-X, Xvfb and unzip available. Give it the workshop root, a fresh private work directory and an assigned hidden display. Replace the three example arguments below with yours. The launcher uses the workshop's archived `programs/cnc-cad-cam-3/original/cadcam3/cadcam3.zip`. It runs the installer on the private C: drive and launches Trailblazer in `C:\PADDLE`. Keep the launcher running while you work.

```sh
./start.sh "$workshop" "$work/film-take-1" "$film_display" new
```

1. At **File not found, make an output file**, press Enter. At the next screen, press Enter eight times to accept the directory and seven fields. The tested output fields are X, Y, I, J, 0, G20 and 5.
2. At **Window Size**, leave the **Not Registered** notice visible while you enter **-2**, **26**, **-7**, **7**, each followed by Enter. The active fields are Min X, Max X, Min Y and Max Y. Escape here exits Trailblazer. These bounds also fix the framing for the click table.
3. Move the mouse into the drawing pane once after the switch to VGA. The blank drawing should match [the reference screen](screens/01-blank.png). Start the take here.
4. Use a fresh directory for another take. The same launcher with `draw` reopens Trailblazer in an existing take directory. A preceding Transedit F9 can leave a file selection that Trailblazer automatically loads on launch. Use `list` to open Transedit directly. At its full-screen registration notice, press Escape and wait for the list before pressing a function key.

All Trailblazer pixel positions below are relative to the top-left of the 640 × 480 DOSBox-X **client**, with the emulator menu hidden by the launcher. If using automation, focus that window and move with `xdotool mousemove --window "$window" X Y`. Let each move settle for about 150 ms before clicking. The rehearsal held the left button for about 130 ms and paused about 200 ms on release. For the take, move continuously between targets at a pace the viewer can follow. The guest draws its own cursor.

## Screen and narration

Use the eight paragraphs of [script.txt](script.txt) in order. Times are targets for a roughly five-minute edit. The voice and the mouse can pause briefly at each finished feature.

| Time | Paragraph | Screen action |
|---|---:|---|
| 0:00–0:32 | 1 | Open on the blank Trailblazer window with a title overlay giving the program, platform and year. A short insert of the finished outline while naming the blade and neck can establish the shape. Make a single cut back to the blank drawing for the first inputs. |
| 0:32–1:28 | 2 | Draw the two uprights and four horizontal lines in order. Frame the left prompt so the typed values can be read, then show how they land in the work area. |
| 1:28–1:58 | 3 | Click Circle, enter the center and radius, then point out the two contacts and the tip. |
| 1:58–2:51 | 4 | Select the pencil. Click points 1–4 below as they are described. Hold briefly on the little circle at the lower tangent. |
| 2:51–3:36 | 5 | Toggle direction, plot the arc, and close points 6–9. Keep the right edge visible as the arc appears. Rest on the closed green path. |
| 3:36–4:06 | 6 | Click the disk, enter the name and save. Click the hand and open Transedit. Cut the idle startup and any registration or communications setup screens. |
| 4:06–4:42 | 7 | Load `PADDLE.CNC` in the editor and frame the upper-left code. Pause on the move to X21 Y−3 and the following G03 row as the narrator calls them out. |
| 4:42–5:10 | 8 | Exit the editor to the list and press F9. Hold on the reopened drawing, with a crop of the blade if needed to show the clean join. |

## Construction inputs

Click each icon once and press Enter after each number. The icon stays active for repeated inputs.

| Icon | Pixel | Numbers in order |
|---|---|---|
| Vertical line, first row left | (26, 80) | `0`, `6` |
| Horizontal line, first row middle | (79, 80) | `-3`, `-.75`, `.75`, `3` |
| Circle, first row right | (131, 80) | `21`, `0`, `3` for center X, center Y and radius |

The result has two vertical lines, four horizontal lines and one circle. Compare [the blue construction](screens/02-geometry.png). The circle reaches X24. The straight parts and green route will appear when you plot.

## Plot the blade

Click the **pencil** at (27, 212). Plot along the lower edge first. The green path and **Plot Path #** advance with the table. The world coordinates describe the snapped point. Use the listed click positions for the two tangent selections.

| Path # | Snapped point | Client pixel | Expected result |
|---|---|---|---|
| 1 | (0, −0.75) | (195, 253) | Start at the lower left corner of the shaft stub. |
| 2 | (6, −0.75) | (297, 253) | Lower shaft edge. |
| 3 | (6, −3) | (297, 291) | Lower shoulder. |
| 4 | (21, −3) | (589, 274) | Click on the lower-right part of the circle, above and to the right of the contact. The straight edge ends at the lower tangent. Check for **Heading H-LINE**, **Origin CIRCLE** and the small circle beside the arrows. |
| 5 | (21, 3) | (573, 192) | First click the **curved arrows** at (119, 211) once so the lower arrow is blue. Then click on the circle just right of the upper contact. The right half of the circle turns green. |
| 6 | (6, 3) | (297, 188) | Return along the upper blade edge. |
| 7 | (6, 0.75) | (297, 227) | Turn inward at the upper shoulder. |
| 8 | (0, 0.75) | (195, 227) | Upper shaft edge. |
| 9 | (0, −0.75) | (195, 253) | Close the shaft end. |

Compare [the lower tangent](screens/03-tangent.png), [the right semicircle](screens/04-arc.png) and [the closed path](screens/05-outline.png). If point 4 shows **Heading CIRCLE** with **Origin H-LINE**, press **D** once and repeat point 4 from the lower-right side of the circle. After a wrong sweep at point 5, press **D**, check that the lower arrow is blue, and repeat the upper click. If the tip appears as a straight chord, undo back to point 3, reselect the lower tangent, then plot point 5 with the lower arrow blue.

## Save, inspect and reopen

1. Click the **disk** at (132, 243). At **Register Now!**, press **Esc**. Type `PADDLE` at **Name**. A first save may show **Tool 0** in this panel. Leave the field alone and click **SAVE** at (80, 310). Trailblazer writes Tool 1 as `PADDLE.SRC` and `PADDLE.@01`, with the assembled program in `PADDLE.CNC`. Wait for the drawing tools to return. [Save panel](screens/06-save.png)
2. Click the **hand** at (137, 278), then the **CNC-Transedit** button at (81, 390). On first use **Communication Parameters** asks for port, baud, parity, data bits, stop bits and the file filter. Accept the six defaults with Enter, then wait for the list. Escape dismisses the full-screen registration notice if shown. The list should show `PADDLE.CNC` as the only file.
3. Press **F6** for the editor, then **Enter** at the **LOAD > PADDLE.CNC** prompt. The line after `G01 X21.0 Y-3.0` should be `G03 X21.0 Y3.0 I0.0 J3.0`. That is the counterclockwise semicircle. The last coordinate row returns to X0 Y−0.75. [Editor view](screens/07-cnc.png)
4. Press **Esc** and then **E** at **Save file?** to return to the list. With `PADDLE.CNC` selected, press **F9**. Trailblazer opens `PADDLE.SRC` with the green outline and blue construction in the saved window. [F9 reopen](screens/08-f9.png)
5. End the picture there. After capture, click the hand and **Yes** at (83, 438) to exit. The launcher closes its DOSBox-X and Xvfb session when DOS exits.

For scripted keyboard input, ordinary `xdotool key F6` produced an Alt-modified key on the rehearsal host. Focus the DOSBox-X window and use the supplied raw-key helper with the assigned display. It sends the standard Xvfb keycodes 72 and 75.

```sh
python3 function-key.py "$film_display" F6
python3 function-key.py "$film_display" F9
```

For the final test-data checks, reopen the source with the disk panel's **LOAD** at (30, 310) and Tool 1. To inspect the per-tool block, open Transedit, use **F6**, clear the prefilled filename with Backspace and enter `PADDLE.@01` at the load prompt. The reference screenshots show all three file views. Keep the three new files from `dos/PADDLE` and their pictures with the finished film's test data.

## Framing

Deliver 1920 × 1080 at 30 fps. Keep the whole program window visible for tool selection and mouse travel. At full height, the 640 × 480 drawing becomes 1440 × 1080 with side margins. Use a closer crop of the left controls during numeric entry, of the right tip while the green arc appears, and of the upper-left editor while reading the code. The outline in the 640 × 480 source occupies about x195–605 and y188–292. For the end hold, a crop around the full outline helps separate the green path from the blue guides. Keep the mouse visible as it approaches each icon and plot point. The crop should follow the narration and retain the geometry being discussed. Cut away the DOS setup and the editor exit prompt, then return to the drawing for the final hold.
