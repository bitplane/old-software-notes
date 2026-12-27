# Film plan for Generic CADD 6.0

Use the English retail DOS release from 1992. The drawing is a flat drill jig for laying out two sizes of drawer pull on the same row of drawers. Start with the finished sheet in CADD, then return to a blank drawing and make it on screen. Aim for 5½ to 6 minutes. Use [script.txt](script.txt) for narration and [commands.txt](commands.txt) for the complete input order. The longer narrated scenes are split into shorter input cues so the drawing can follow the words.

## Start the retail editor

Run these from the workshop root. Replace the two bracketed values with your private work directory and assigned hidden display number. The installer creates a new guest directory and unpacks the retail floppies already in the workshop. It needs 7-Zip with FAT support. The launcher uses Xvfb, DOSBox-X, libseccomp and the workshop's Landlock wrapper. Leave it running in its own terminal.

```sh
plan="$PWD/programs/generic-cadd/new/film/plan"
guest="<your private work directory>/generic-cadd-guest"
display="<your assigned hidden display number>"
"$plan/install-retail.sh" "$PWD" "$guest"
"$plan/run-hidden.sh" "$PWD" "$guest" "$display"
```

Wait for `GENERIC 6.0` and the yellow `Enter a command >` prompt with `UNTITLED` below. This setup uses VGA at 640 × 480. DOSBox-X doubles that to a 1280 × 960 X11 window at (0,0). Set keyboard focus on the DOSBox-X window. Keep the default stock Root Menu and Tandem cursor ON. The settings under `[prep]` go in before recording and select the DOS font and drawing directories, absolute input, an initial window and white line color.

The starter picture can come from the end of the filming take. For a reference before that take, copy `rehearsal/PULLJIG.GCD` into the guest's `c/WORK`, run `prep` to configure the font path, then load it with the `reopen` cue, then clear with `DX`, Y. Move the reference file out of the guest before the filming take or use a fresh guest so Drawing Save has a free stem. The reboot check uses a guest in which the actual take has been saved.

## Keyboard and mouse

The lower-left line shows the current prompt. Type two-letter commands with no Enter. Enter submits a typed value or accepts the displayed default. `commands.txt` uses `type` for bare commands and menu choice letters, `value` for typed input followed by Enter, and `key` for standalone keys. A menu row reads as native Y coordinate and label. A drawing pick reads as native X and Y from the upper-left of the editor. Exact geometry and dimension points are typed numerically. The two mouse picks in Mirror Copy only need to bracket the holes.

In this DOSBox-X setup with the three-button driver, use the middle button for the right-hand video menu and the left button for drawing picks. The green crosshair and white menu highlight move together in Tandem mode. Select when the intended row highlights. Brief clicks work best. Holding the middle button on a submenu can activate the item under the same row in the next menu. `middle_unlock=none` lets the guest receive that button. The replay helper takes native editor coordinates and moves the actual mouse in this configuration.

In another terminal, use `replay.py` one cue at a time to match the voice and leave time to see each change. It uses xdotool on the assigned hidden Xvfb display. The typed characters and pointer movement are visible in the editor. For example, run the prep cue, then the outline once the narration reaches Draw.

```sh
"$plan/replay.py" "$display" prep
"$plan/replay.py" "$display" outline-base
```

If the preview shows a different menu heading or prompt, pause and restore the expected state before sending the next inputs. If a line is drawn across the plate unexpectedly, start again with `DX`, Y and `prep`. That command clears memory and resets the zoom. At a point or file prompt, Escape backs out. `OO` undoes a completed edit. At `[MI]`, Escape cancels a selection that has picked a different number of objects.

## Screen cues

The target starts are approximate. Leave room for the prompt to settle and for the viewer to read each result.

| Start | Cue | Picture and action |
|---|---|---|
| 0:00 | opening | Begin on the completed drawing. Let the camera take in the white blank and green centerline, then the four cyan holes. Show the 3-inch size above and 4-inch size below with their witness lines visible. Cut to a blank editor when Generic CADD is named. |
| 0:23 | outline | `outline-base` opens Draw → Line and draws the straight lower edge. Send `outline-top` on “clip the two upper corners,” `outline-notch` on “halfway across,” and `outline-close` on “back around to zero.” The finished outline has two clipped upper corners and a V at the top center. |
| 1:02 | holes | `holes-first` picks Draw → Circle 2 and enters the center and rim. Let the first cyan circle sit until “the next center,” then send `holes-second`. The rim X is the center X plus 0.09375. Typed numbers are decimal inches here. |
| 1:30 | mirror-select | Root Menu → Edits → Mirror Copy. Press W. Use the two left clicks around the cyan circles. Stay wide enough to show the mouse sweep and `# objects = 2`. The circles use CADD's stippled selection highlight. |
| 1:52 | mirror-axis | Enter accepts the two selected circles. At the two reference-point prompts, type `3,0` and `3,2`. The cyan pair appears on the right. Hold the four-hole view before clicking Root Menu. |
| 2:10 | centerline | Name and activate layer 1, choose green and set line type 3, then draw the dashed centerline to the notch. Return current layer and line type to zero. |
| 2:30 | dim-settings | Use `dim-format` to show Linear changing to Fractions. Use `dim-style` when the narrator mentions the lettering and arrows, then `dim-layer` as he names the layer. The new Zoom Window leaves space for the sizes. Condense repeated settings if the take runs long. |
| 3:01 | span-inner | Root Menu → Dimensions → Horizontal. Type the inner centers. Hold on `# = 3"` in the prompt. Accept it and place the line at Y=2.78. Leave both witness lines and the inner holes in the shot. |
| 3:28 | span-outer | Repeat LX for the two outer centers. Hold on `# = 4"`, then show the new line below the blank. Keep both pairs visible so the viewer can follow the dimensions back to the holes. |
| 3:51 | blank-width | Put the 6-inch overall width below the 4-inch spacing. Hold long enough to read the two distinct lines. |
| 4:03 | hole-row | Click Vertical in the still-open Dimensions menu. Give the lower left corner and the leftmost hole center. Hold on `1 1/8"` at the left, with the extension reaching toward the hole. |
| 4:22 | blank-height | Keep LX in Vertical and measure from the bottom-right corner to the top edge. Show the 2 1/4-inch label at the right. |
| 4:33 | lettering | `lettering-title` opens Text → Line Place and adds the title. At “down here,” use `lettering-note` to set the smaller cyan lettering and place it under the dimensions. Hold on the footer. |
| 5:01 | hide-sizes | Hide layer 2. Hold on the clean white outline, green centerline and cyan holes. |
| 5:10 | show-sizes | Display layer 2 and redraw once. Hold on the complete view. |
| 5:19 | save | Show Rename and then Drawing Save. Keep the filename and confirmation readable at the bottom. |
| 5:31 | reopen | Remove the in-memory drawing with `DX`, Y. Load the saved GCD and show the insertion box before Enter commits it at the origin. Restore the same wide view. |
| 5:52 | closing | Show the final sheet and both drill spacings together. Hold at least two seconds past the last word. |

## Capture and verification

- Capture the 1280 × 960 DOSBox-X window on the assigned Xvfb display at 30 fps. For a full-interface shot on a 1920 × 1080 timeline, preserve aspect ratio, scale to 1440 × 1080, and center horizontally. Keep the menu and bottom prompt in frame for clicks and typed values. Begin capture after DOS startup and hide the host cursor so the program's cursor is the one that moves.
- The finished drawing fills roughly x=15–514, y=55–390 of the native 640 × 480 editor. For the pair of spacings, crop roughly x=105–435, y=82–337. For the V and the four holes, use roughly x=115–430, y=137–245. These are native coordinates. Double them against the captured window. Return to the full picture for save and reopen. A crop should include each witness line when the narrator names its holes.
- Check the 3-inch and 4-inch labels, 1 1/8-inch height to the hole row, 6-inch blank width and 2 1/4-inch blank height at delivery resolution. Keep the active menu or prompt visible while an action is underway. Follow the narration before advancing to the next action and let the dimensions sit on screen.
- Expect `PULLJIG.GCD` in the guest's host-side `c/WORK` directory. Reopen from a clear drawing. Opening is additive in this editor. Enter accepts the default insertion point after the bounding box appears. If the picture looks too small, repeat the last `ZW` from the reopen cue.
- Stop the film before the DOS close or any export screens showing paths outside the drawing. Stop the launcher with Ctrl+C in its terminal when done. It owns the two processes it starts.

## Drawing files for the filming take

Collect output from the actual filmed drawing in `programs/generic-cadd/new/testdata/`. Make each output from the native sheet with layers 0 through 3 visible and the complete sheet framed. Use the unused DOS names below. Save a picture from each reopen or from an independent viewer for the device and image files. Record any conversion changes in the fixture README.

| File | Write it | Open or check it |
|---|---|---|
| `PULLJIG.GCD` | Rename and save as shown in the film. | Restart retail CADD, run prep to set the font path, then use the reopen cue. |
| `PULLJIG.DWG` | `SA`, L, then `C:\WORK\PULLJIG`, Enter. This selects the older Generic CADD Level 3 drawing format. | Clear the drawing, then use `DL`, the explicit `.DWG` filename, Enter, Enter. Verify the outline and hole locations. Dimensions may be exploded. |
| `PULLJIG.DXF` | `SA`, X, then `C:\WORK\PULLJIG`, Enter. Let AutoConvert finish. | Clear the drawing, `LO`, X, then the explicit `.DXF` filename, Enter. Accept placement at zero if it asks. Compare the four holes, outline, and annotations. See `ACON.RPT` in `C:\CADD6` if AutoConvert reports a problem. |
| `PULLJIG.MCR` | `SB`, then `C:\WORK\PULLJIG`, Enter. | Set the retail font path with `FP`, F before running it. In a clear drawing run `LB`, the explicit `.MCR` filename, Enter. Fit the result and check the strokes and circles. |
| `PULLJIG.PCX`, `.TIF`, `.BMP`, `.IMG`, `JIGMSP1.MSP`, `JIGMSP2.MSP` | Start each with `SA`, I. Choose PCX, TIFF, BMP, GEM IMG, MSP 1 or MSP 2 from the format menu. Keep the same full-sheet view, select white background where offered, Enter to continue, and give the DOS output path with an unused stem. | Open as images. Match the outer strokes and four holes before copying to test data. The two MSP versions need distinct stems. The workshop's retail export previews are under `programs/generic-cadd/new/notes/tools/`. |
| `PULLJIG.DPF` | Open `DP`, choose 1 then 1 for Plotter. Choose HP 7475A under device setup. On the plot main menu pick 2 then 6 for Disk file, 7 to start. Give the path when asked. | Preview the HP-GL pen paths with `show_hpgl.py` from the same tools folder. |
| `PULLJIG.PRF` | `DP`, 1 then 2 for Printer. Use the Epson 8-pin high-resolution driver, 2 then 6 for Disk file and 7 to start. | Render the ESC/P stream with the retail export preview helper. |
| `PULLJIG.DEV`, `.EPS` | `DP`, 1 then 3 for PostScript. Use Device file (6) and EPS (7) in the PostScript device options on separate runs, then start the output from the main menu. | Render both with a PostScript viewer. |

For the plot and print files, use Current view and verify Page Setup before starting. GCD, Level 3, DXF and MCR were written during the jig rehearsal. The image and device routes are from the workshop's Generic CADD output checks. This jig uses ordinary lines, circles, text and dimensions, so there is no separate component, custom font or attribute definition to save.
