# DynamicCAD faceplate rehearsal

Use [script.txt](script.txt) for the narration and [description.md](description.md) for the drawing and video description. Allow about four and a half minutes. Start with the finished plate for the first two lines, then cut to the blank screen. Record the actual build on that blank screen.

## Start and frame

From the workshop root, run this with the film session's own path and assigned display number.

```sh
programs/dynamiccad/new/film/plan/setup.sh /path/to/private/session ASSIGNED_DISPLAY_NUMBER
```

Use a new session directory. The launcher copies the program and libraries disks and boots FS-UAE 3.2.35 with an A1200, Kickstart 3.1 and 8 MiB of fast RAM. The first disk is in DF0, and the second is in DF1 and DF2. The private host `out/` directory appears to the Amiga as `Drawings:`. Keep its three seed drawings in place during the recording. The file requester has failed when its directory held just one drawing. Wait for the gray **DYNAMIC-CAD 2.10** screen, for the boot overlays to fade, and for the magenta busy pointer to finish. FS-UAE **F12+Q** shuts down the emulator. The launcher then stops its own Xvfb.

The coordinate pairs in the right column below are input targets on a **1024 × 768 Xvfb** screen. They were checked using [input.py](input.py), which moves FS-UAE's captured pointer via relative motion. When doing the film by hand, use the live crosshair and the drawing for alignment. Geometry snaps a few pixels away from the host input targets. The pairs in the middle columns are the inch readings on the title bar when main-prompt `M` is on. Move the mouse and read them, then press `M` again before clicking. Add ⅛ inch to the on-screen Y readout for the absolute DRW position. Widths, heights and offsets agree.

For a quick rehearsal, call [replay.sh](replay.sh) with the private session path, its X display (including the colon), and one stage name at a time. Run `setup outline slot holes width letter save clear open` in order, one stage per invocation. The `open` and `open-fresh` stages leave the file list ready for you to choose the name. Watch the resulting screen after each stage. The helper repeatedly returns the pointer to a screen corner to aim, so use manual movement for the screen take if available. When using the helper for a take, cue each passage to its line of narration. Pause on prompts and on the finished shape after each feature.

- For the opening shot, copy the reference `.drw` and `.dbm` into a separate private playback volume, using the same prepared layout. Open the pair with the restart instructions below. The stage screens in [rehearsal/](rehearsal/) are framing references.
- A raw capture of `854x554+85+55` contains the CAD title, drawing and toolbox. In FFmpeg x11grab, use `-framerate 30 -draw_mouse 0 -video_size 854x554 -i :DISPLAY.0+85,55`, substituting the assigned number. The program paints its own pointer. Fit this crop proportionally on the 1920 × 1080 timeline.
- Use tighter crops for red requester text and the small computed dimension. For a plate-only close-up start at about `760x428+88+174`. It shows both ends of the slot, all four holes and the full dimension. Use the wider crop again for menu actions. Use nearest-neighbor scaling for the linework. Keep host dialogs, boot messages and desktop out of the cut.

## 01 · 0:00–0:22 · The old plate

For **a1**, hold the reopened drawing and point at the four holes in two pairs. For **a2**, trace the slot, then the clipped corners. Keep the DynamicCAD title visible. Cut to the blank screen.

## 02 · 0:22–0:58 · Set up the drawing

For **b1**, hold the right mouse button along the top edge, slide to **File → New** (first item), and release. In **Information for New Drawing**, leave paper B, **Unit Size 625**, **Drawing Percentage 100**, and **Alpha/Numeric ratio 1**. At **Directory** (445,188) clear `DynCAD_files:` with Backspace and type `Drawings:`, then press Return. At **File** (240,215) type `letterbox` and press Return. Click **Do** (182,262). Wait for the drawing prompt. Before making a second take, move the previous take's pair to a different private directory or start another fresh volume so New can use the same name.

For **b2**, right-drag **Parameters → Grid Set** (fifth item). Choose the first square **grid Unit** (122,102) and **Do** (185,281). Keep the boot view at 33%, row 1, column 0, level 1 and **Any angle for line placement**. If the diagonal previews are locked to horizontal or vertical, choose that option under **Parameters → Set Line Snap**, the sixth item. Press `O K` for the coarse dots.

## 03 · 0:58–1:42 · Clip the shoulders

For **c1–c2**, press `E L` once. This is the ordinary solid-line entry tool and takes **two left clicks per edge**. Move clockwise around the piece, beginning at A. Click A then B, B then C, C then D, D then E, E then F, F then A. At a shared corner click once to finish its incoming line and again to start the outgoing line. Hold long enough to see the short diagonal after B–C and F–A. The bottom is a single straight line for the width calculation later.

| Vertex | X | Y | Screen target |
| --- | ---: | ---: | --- |
| A · upper-left end of top | .625 | 1.75 | (145,210) |
| B · upper-right end of top | 7.875 | 1.75 | (794,210) |
| C · right shoulder | 8.25 | 2.125 | (827,249) |
| D · lower right | 8.25 | 5.25 | (827,529) |
| E · lower left | .25 | 5.25 | (112,529) |
| F · left shoulder | .25 | 2.125 | (112,249) |

For **c3**, press `X` and click **REDRAW** (903,471). The outline should have six continuous edges.

## 04 · 1:42–2:40 · Lay out the slot

For **d1**, press `E L` and click the endpoints of the top rail. Click the endpoints of the bottom rail in reverse order, then `X N`. Both segments run between X1.25 and X7.25.

| Slot point | X | Y | Screen target |
| --- | ---: | ---: | --- |
| Left upper tangent | 1.25 | 3 | (200,326) |
| Left lower tangent | 1.25 | 4 | (200,419) |
| Left center | 1.25 | 3.5 | (200,370) |
| Right upper tangent | 7.25 | 3 | (734,326) |
| Right lower tangent | 7.25 | 4 | (734,419) |
| Right center | 7.25 | 3.5 | (734,370) |

For **d2**, aim at the **left lower tangent** and press `E`. Move to the **left upper tangent** and press `R`. The title then reads **ARC, select center with (R)**. Move down to the **left center** and press `R`. Press `X N` to leave entry and repaint. Keep the mouse button up throughout those three arc points. If using the helper, the two relative moves are `move:0,-67` and `move:0,32`.

For **d3**, aim at the **right upper tangent**, press `E`, then aim at the **right lower tangent**, press `R`, move to the **right center** and press `R`. Finish with `X N`. The helper moves for this side are `move:0,67` and `move:0,-35`. Both arcs should bow outward and meet the rails. If an arc bows inward, leave entry, point on the arc and press `R`, then `D` at the edit prompt. Redraw and reverse the two tangents when re-entering it.

## 05 · 2:40–3:22 · Match the holes

For **e1–e2**, pause at the upper-left hole. For a full circle, the first two points coincide. Aim at the rim point, press `E R` without moving, move one eighth inch left to its center, and press `R`. Press `X N`. The helper's relative move from rim to center is `move:-8,0`. Repeat for the other three during **e3**, with a short pause at each row.

| Hole | Center X,Y | Center target | Rim X,Y | Rim target |
| --- | --- | --- | --- | --- |
| Upper left | .75, 2.25 | (156,260) | .875, 2.25 | (167,260) |
| Upper right | 7.75, 2.25 | (783,260) | 7.875, 2.25 | (794,260) |
| Lower left | .75, 4.75 | (156,484) | .875, 4.75 | (167,484) |
| Lower right | 7.75, 4.75 | (783,484) | 7.875, 4.75 | (794,484) |

## 06 · 3:22–4:02 · Measure and letter

For **f1**, hover at the middle of the bottom line (470,529) and press `L`. The title shows the selected line and **(F)**. Press `F H`, then move below the plate (470,584). For **f2**, press `C` to center the figure and `C` again at **Type 'C' to compute dimension**. Press `X N` to leave and repaint. Hold on **8.0** with both arrowheads visible.

Aim above the plate at (470,140), press `E F`, type `LETTER BOX FACEPLATE` and press Return. Use `X N` again. At (470,175), use the same centered lettering command for `7 X 1 SLOT    4 HOLES DIA 1/4`. The numbers in the drawing are in inches. The default lettering uses a slashed O.

## 07 · 4:02–4:35 · Save and open again

For **g1**, right-drag **File → Out** (third item). Verify **Directory** shows `Drawings:`, **File** shows `letterbox`, and the status shows **NEW**. Click **OUT** (144,263) and wait. This writes `letterbox.drw` and `letterbox.dbm`. After saving, use **File → Clear** (fourth item), select **All** (122,161), then **Do** (185,195). The screen should be blank. Use **File → In** (second item) and select `letterbox` in the list. Check the name in the File field, then click **IN** (144,263). Once the CAD screen has repainted, use the finished view for **g2**. Hold at least three seconds after the last line.

For a verification after restarting FS-UAE, **File → In** may default to `DynCAD_files:`. Click the end of the **Directory** field (440,224), clear it, enter `Drawings:` and press Return. Wait for the list to refresh. Select `letterbox` by its row, confirm it is in the **File** field, and click **IN**. The drawing list order can change after a restart. Keep the native pair together.

## Still image and file handoff

After reopening, right-drag **Plot → Save Screen** (fifth item). Its **Save IFF format** box has one **File** field (260,99). Enter `Drawings:letterbox`, press Return, and click **Do** (191,126). It writes `letterbox.pic`, a 640 × 400 IFF view. The raster can be checked with `ffmpeg -i letterbox.pic -frames:v 1 letterbox.png`. The editable drawing opens through **File → In**.

The film session should retain the pair saved on camera, its screen capture and a picture of the reopened drawing with the [drawing notes](drawings/README.md). Keep the Amiga metadata sidecars and the three seed drawings in the private session. The plate is mechanical linework, so the program's schematic net-list operation falls outside this build. Plotter and printer requesters target configured external devices.
