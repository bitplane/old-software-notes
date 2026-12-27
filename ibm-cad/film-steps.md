# Draw a boot jack in IBM CAD/3SX

The targets are about 6¼ minutes and a single visible drawing session. Use the cue IDs in [script.txt](script.txt). The screenshots were taken from the 640 × 480 DOS editor. Coordinates in backticks are typed inside CAD. Screen picks are marked **px** and measured from the top left of the editor, including the status line.

## Set up the recording

Start IBM CAD/3SX 3.0.1 from the DOS archive at `programs/ibm-cad/original/ibmcad.zip`. `tools/prepare-dos.py` and `tools/dosbox.conf` here are the tested copies from the workshop notes. There is no installed master for this release.

From a new private filming work directory, set `plan_dir` to this directory, and `workshop_dir` to the workshop root. Use the hidden display assigned to the filming session. The rehearsal used `:1050`.

```sh
cp "$workshop_dir/programs/ibm-cad/original/ibmcad.zip" .
python3 "$plan_dir/tools/prepare-dos.py" ibmcad.zip guest
cp "$plan_dir/tools/dosbox.conf" .
mkdir -p guest/IBMCAD/HPGL guest/IBMCAD/IMAGES

source "$workshop_dir/shared/tools/hidden-display.sh"
# Set display_num to the integer assigned to this session.
Xvfb ":$display_num" -screen 0 640x480x24 -nolisten tcp -extension GLX &
xvfb_pid=$!
hidden_ready "$display_num" || exit 1
export DISPLAY=":$display_num" SDL_MOUSE_RELATIVE_MODE_WARP=1
dosbox-x -conf dosbox.conf -nomenu -exit &
dosbox_pid=$!
```

Start capture after the shareware notice. Press Space at that notice, wait for the **Menus** screen, then move the DOSBox-X window to the display origin. This is required on Xvfb without a window manager, where the window otherwise appeared 40 pixels down. For example, with exactly one DOSBox-X window on the assigned display, use `xdotool search --class dosbox-x windowmove %@ 0 0`. The top of the editor should be visible and the prompt should sit on the very bottom line. Capture with the host cursor hidden. Click once in blank space to capture the mouse and then move it to confirm the small green CAD tracker follows. Ctrl+F10 releases it. Mouse selections in rehearsal used about 0.15 seconds between button down and up.

Begin the take with a fresh working database so the active view is **VIEW 1**, layer is **LAYER 1**, and units are stock decimal inches. To reset between takes, close the editor, copy `guest/IBMCAD/SYSTEM/DATA.BAK` to `guest/IBMCAD/WORKING/DATA`, and restart. Make sure the private DOS output names you plan to use are available for the take. Click the blue **IBM CAD** title at the upper right to go back to **Menus** from any tool. The bottom prompt determines what to type next. Press Enter after each value, point pair, text line or filename below.

Show the native screen and tracker while making selections and entering values. Hold briefly when the prompt changes. At a popup, cross the blank space next to it first, then move onto the intended row. The popup opens over the drawing and may hide the tracker until the row is picked. Give the lines and circles time to appear as the narrator describes them.

For delivery, target 1920 × 1080 at 30 fps. A full 640 × 480 view scales to 1440 × 1080 with nearest-neighbor scaling and black padding at the sides. Use the two in-editor close-ups in cue 08, with the tracker still visible. For a final hold on the whole drawing, an optional native crop of `520:330:0:85` scaled 3× shows all three dimensions and the title. Bring the full screen back for the next menu action. Use clean cuts and keep the DOS startup, host desktop and file management outside the recording.

## 01 The job · 0:00–0:25

01a. Start on [the finished view](picture.png) for just long enough to identify the open end and where the riser sits. This can be a separate live take of the reopened file. Cut to the blank editor for 01b and pick **Draw** from **Menus**. In the blank editor the Draw menu is the first row, near **(545,54) px**.

## 02 The board · 0:25–1:36

02a. Select **Draw → Zoom**, right of **Pattrn** at **(616,86) px**. At **LOCATE CENTER** enter `8,4.5`. At **ENTER NEW WINDOW SCALE** enter `0.46`. The scale should read **Magn: 0.460**. Leave this view in place through the dimension picks.

02b–02d. Choose **Line**, left at **(545,166) px**. **LOCATE FIRST POINT** takes a position. **LOCATE NEXT POINT** takes a displacement unless you prefix the pair with `A` for a position in the current view. Enter the rows in order. See the [straight outline](rehearsal/02-outline.png).

| Cue | Type | Result |
| --- | --- | --- |
| 02b | `4.75,3.375` | Start at the lower junction with the future arc. |
| 02b | `-2.75,-0.625` | Slant left to the bottom lip of the mouth. |
| 02c | `A2,2` | Lower left outside corner. |
| 02c | `A10.5,2` | Lower shoulder of the standing end. |
| 02c | `A14,3` | Lower corner of the narrow end. |
| 02d | `A14,6` | Upper corner of the narrow end. |
| 02d | `A10.5,7` | Upper shoulder. |
| 02d | `A2,7` | Upper left outside corner. |
| 02d | `A2,6.25` | Top lip of the mouth. |
| 02d | `A4.75,5.625` | Upper junction with the future arc. |

## 03 The heel seat · 1:36–2:13

03a. Click **Arcs** at **(545,198) px** to leave Line. The bottom prompt starts **LOCATE CENTER POINT OF FULL CIRCLE**. Click **ARC OPTIONS** around **(412,470) px**, then **RADIUS ARC** in the purple list, second choice below the heading, near **(367,246) px** at the rehearsal zoom. The prompt becomes **ENTER BEGIN AND END ANGLES**.

03b. Enter `-90,90`, then `4.75,4.5` for the center and `1.125,0` for the radius point. Show the [right-hand semicircle](rehearsal/03-jaw.png) meeting the endpoints on both sides.

## 04 The holes · 2:13–3:01

Click **Arcs** again to get back to full circles. Each circle starts with an absolute center. The radius point is a displacement from that center.

| Cue | Circle | Center | Radius point |
| --- | --- | --- | --- |
| 04a | Lower countersink rim | `6.75,3.25` | `0.25,0` |
| 04a | Lower through-hole | `6.75,3.25` | `0.125,0` |
| 04b | Upper countersink rim | `6.75,5.75` | `0.25,0` |
| 04b | Upper through-hole | `6.75,5.75` | `0.125,0` |

[The outer and inner rings](rehearsal/04-holes.png) are concentric at each position.

## 05 The riser · 3:01–3:25

05a. Open **IBM CAD → Customize → Line Type**. Pick **SHORT-DASH**, the fourth style after the popup heading. It appeared near **(368,342) px**. The right panel shows **SHORT-DASH** in green. Return via **IBM CAD → Draw → Line**. Enter `6.25,2`, then `0,5`. Pick **Line** again to start another shape. Enter `7.25,2`, then `0,5`. The two [hidden edges](rehearsal/05-riser.png) should run the full width of the board, one on either side of the rings.

## 06 The sizes · 3:25–4:31

06a. Open **IBM CAD → Dimension → Dimen Text**. In the purple **DIMENSION TEXT PARAMETERS** list, select **Height** and enter `0.34`, then **Width** and enter `0.26`. At this zoom the picks were about **(219,102) px** and **(219,118) px**. The list stays up between changes. Select **REMOVE LIST** at its bottom, around **(165,422) px**. Keep the default terminator.

Choose **Linear** around **(551,278) px**, then **HORIZ** at **(236,470) px**. The first two inputs of each dimension are mouse picks. Move just beyond the intended corner until the endpoint diamond shows. Near the outline the whole chain can turn red. Wait for the diamond before clicking. For the third input at **LOCATE POSITION FOR DIMENSION TEXT**, type the placement pair.

| Cue | Mode | First point | Second point | Placement | Result |
| --- | --- | --- | --- | --- | --- |
| 06a–b | **Linear → HORIZ** | Lower left outside corner `2,2`, near **(56,332) px** | Bottom corner of narrow end `14,3`, near **(471,297) px** | `A8,0.7` | **12.000** beneath the board. |
| 06b | **Linear → VERT** | Lower lip `2,2.75`, near **(56,307) px** | Upper lip `2,6.25`, near **(56,185) px** | `A0.72,4.5` | **3.500** left of the mouth. |
| 06c | Continue in **VERT** | Lower shoulder `10.5,2`, near **(351,332) px** | Upper shoulder `10.5,7`, near **(351,159) px** | `A15,4.5` | **5.000** on the right. |

To change from HORIZ to VERT, select **Linear** again, then **VERT** around **(296,470) px**. After a placed dimension the tool returns to **SELECT FIRST POINT TO DIMENSION** with the same direction. Leave the mouth figure near the edge for now. The overview zoom in cue 08 restores the margin.

## 07 The notes · 4:31–5:18

07a. Open **IBM CAD → Text Menu**. Select **Justification → Bottom Left**. Set **Text Width** to `0.34` and **Text Height** to `0.5`. The fields are in the upper right at **(552,70) px** and **(552,102) px**. Go through **IBM CAD → Draw → Text**, at **(545,214) px**. Enter `2,8.25`, then `BOOT JACK`.

07b. Return to **Text Menu** and set **Text Width** `0.23`, **Text Height** `0.34` and **Line Spacing** `0.50`. The Line Spacing selector is around **(554,262) px**. Return to **Draw → Text** and enter `8,5.05`, then the three lines below. Press Enter once after each. The next baseline drops automatically.

```text
2 HOLES .25 THRU
.50 C'SINK AT FACE
2.50 C-C
```

07c. Click **Text** again for each new location. Enter `5,7.35` and `RISER BELOW`, then pick **Text** again and enter `9,8.25` and `PLAN / INCHES`.

## 08 Check the sizes close up · 5:18–5:45

Choose **Draw → Zoom** once. The center prompt returns after each scale. In each shot move the tracker onto open black space after entering the scale so it leaves the dimension or outline unhighlighted.

| Cue | Center | New window scale | Show |
| --- | --- | --- | --- |
| 08a | `3.375,4.5` | `0.95` | [Mouth and heel seat](rehearsal/10-mouth-close.png). Give **3.500** a clear hold. |
| 08b | `7.9,4.5` | `0.9` | [Riser and drill note](rehearsal/11-holes-close.png). Keep both rings and the three cyan lines in frame. |
| 09a | `7.85,4.65` | `0.43` | [The full layout](rehearsal/09-framed.png) with the far-left and far-right figures visible. |

## 09 Save, reopen and plot · 5:45–6:28

09a. Choose **IBM CAD → Files → Compress+Save**, around **(575,134) px**. Type `BOOTJACK.DWG` and wait for **DRAWING HAS BEEN SAVED**. The file is in `guest/IBMCAD/DRAWINGS`.

09b. Pick **Get Drawing** around **(554,150) px**. At **CURRENT DRAWING WILL BE ERASED — CONTINUE?** click **YES** around **(486,470) px**. Then type `BOOTJACK.DWG` at **ENTER DRAWING NAME** and wait for [**DRAWING HAS BEEN RETRIEVED**](rehearsal/14-get.png). The saved framing already fits.

09c. Choose **IBM CAD → Plot → Area** around **(544,134) px**, then **Drawing** at the top of the purple list. Leave **Plot View** set to **All Views** and choose **Start Plot**, near **(558,70) px**. Wait for [**PLOT COMPLETED**](rehearsal/13-plot.png). The HP-GL driver writes `guest/IBMCAD/HPGL/HPGL.000`. Copy that file out as `BOOTJACK.PLT` before making another plot. **Drawing** fits the result to the sheet. End on the whole drawing, with the three numbers visible.

## Files to keep with the finished film

- Keep the actual take's `BOOTJACK.DWG` and `BOOTJACK.PLT`. Make the filmed Compress+Save the first DWG save in the take. IBM CAD can embed the previous DOS filename in a subsequent DWG.
- At the overview zoom choose **Files → Save Drawing → SAVE RASTER IMAGE**. The second choice is on the bottom line of the name prompt around **(386,470) px**. Enter `BOOTJACK.TIF` and wait for TIFF generation. The file is in `guest/IBMCAD/IMAGES`.
- To get a clean picture after restart, exit the editor, reset the private working DATA and add ` C:\IBMCAD\DRAWINGS\BOOTJACK.DWG` to the end of the final line of a copy of `dosbox.conf`. Start with that config and press Space at the notice. Move the tracker into blank space so it clears any highlighted edge. The [cover picture](picture.png) was taken this way.
- To close a finished editor session, choose **Files → QUIT**, then **EXIT** on the bottom prompt. Stop the private Xvfb using the ID of the process you started.
