# Filming steps

Aim for 4:20 to 4:50. The times below are approximate starts. Use the keystroke and screen change as each cue's anchor. DeedPlot uses the keyboard. Keep the typed prompt, its echo, and the result in frame while the narrator describes them.

## Calls to enter

Use default clockwise azimuth, zero declination, and feet. Keep the station prefix empty and enable automatic numbering at `00`. Type `Mill yard fence` for the description and `Gate post` for the starting corner remark. North is up on the map. Distances are US survey feet.

| From → To | Type at Direction | First Distance | Corrected Distance | Remark | Approximate endpoint (east, north), ft |
| --- | --- | ---: | ---: | --- | --- |
| `00` → `01` | `90` | `240` | `240` | `South fence` | (240, 0) |
| `01` → `02` | `0` | `120` | `120` | `East fence` | (240, 120) |
| `02` → `03` | `N 36/52/11 W` | `100` | `100` | `Stone wall` | (180, 200) |
| `03` → `04` | `270` | `180` | `180` | `North fence` | (0, 200) |
| `04` → `05` | `180` | `180` | `200` | `Back to gate` | (0, 20) first pass, (0, 0) corrected |

## Picture and narration

**01 · 0:00 · The fence.** Open on the angled corner in the finished scaled preview or its full [preview framing](rehearsal/preview-framing.png). Use a short opening glimpse, then cut to the blank-data command menu. The preview can be captured with cue 10 and placed here in the edit.

**02 · 0:16 · Set up Shoot.** Begin at the main menu after the off-camera startup in [setup.md](setup.md). Press **S**. Choose **N** at **Present prefix is "". Wanna change it?**, **Y** at **Enable auto number?**, then **Enter** for default **N** at **Next station will be 00. Wanna reset?** Type the description and gatepost remark, each followed by **Enter**. Choose **N** at **Do you want an instant map?** Hold at `TO: (01)` before the first call.

**03 · 0:44 · Walk east, then north.** At each call, press **Enter** at **TO** and **FROM** to take the displayed station names. Type the direction, distance and remark, each followed by **Enter**. Show the first two calls in full. The two bare numbers `90` and `0` are azimuths, so east and north respectively.

**04 · 1:12 · Follow the stone wall.** At `03` from `02`, type `N 36/52/11 W` exactly, then `100` and `Stone wall`. Hold the course echo `323.1303` next to the typed quadrant bearing. The [rehearsal screen](rehearsal/diagonal.png) shows where it lands. This is the clipped upper-right corner in the map.

**05 · 1:39 · Finish the first pass.** Enter calls `04` and `05`, including the deliberate `180` distance on the last call. At `TO: (06)`, type `q` and press **Enter**. Press **W**, type `MILLGAP` and press **Enter**. `MILLGAP.PLT` preserves the transcription as entered. Film the confirmation via the return to the command menu.

**06 · 2:05 · Look at the gap.** Press **M**, then **N** at **Send it to the printer?** Use the upper-right crop for the diagonal and the lower-left crop for the break, as described below. Capture the first complete outline, before the moving notice starts to alter the picture. Allow a few seconds to see the two disconnected ends. Off-camera, wait for **Stroke my key** and use **Enter** until the menu comes back. In rehearsal the map sometimes took a second key after the worm reached its prompt.

**07 · 2:27 · Measure the discrepancy.** Press **C**. Press **Enter** at **Do the first and last stations refer to the same physical location? Y**, **Enter** at **You like it?** to accept `00` and `05`, then **Enter** at **Are all the stations on the loop? Y**. Hold the [result and adjustment prompt](rehearsal/gap-closure-prompt.png) together. It says error `20` in direction `0`, then `2.4% of a run of 820`. Press **N** to decline closing the loop on the assumption that its bearings are wrong. This returns to the menu immediately.

**08 · 2:57 · Read the bad call and re-enter.** Press **D** then **Y**, **N**, **Y**, **N** for original data, no declination correction, include remarks, and screen output. Advance through the six station rows with **Enter** until **Enter to continue**. Hold the [last row](rehearsal/gap-display-end.png) with `05`, `04`, `180` degrees and `180` feet in frame. Press **Enter**, then **N** at **Recalculate?** Cut from that row to the same traverse being entered in a fresh program run. Off-camera press **Q**, type `deedplt0` at the DOS prompt, repeat startup and cues 02–04, and enter call `04` again. Start the new shot at the `Distance` field for `05` after typing the direction `180`. Show typing `200`, the remark and `q` at `TO: (06)`. Starting fresh keeps the auto-numbering and previous input strings clean.

**09 · 3:24 · Save and check area.** Press **W**, type `MILLYARD` and press **Enter**. Press **C** and accept the same three defaults as cue 07. Hold `0.0% of a run of 840`. The reported distance rounds to `0`; a residual bearing of `54` appears because the entered bearing is rounded to whole seconds. Press **Y** for the direction closure, **Y** at the area offer, then **Y** to confirm the calls form one complete chain. Hold [the 1.05-acre result](rehearsal/correct-area-result.png) at **Stroke my key**. The file was saved before this in-memory closure step, so its totals come directly from the entered calls.

**10 · 3:54 · Read, check and finish.** Press **Enter** to leave the area result, then **T**, **Y** to clear memory, followed by **R**, `MILLYARD` and **Enter**. **L**, **N**, **N** shows the remarks on screen. Press **Enter** through the six rows and hold at [the complete coordinate list](rehearsal/list-result.png). In row `03`, `NORTH` is `200.0002` and `EAST` is `180.0002`. The `E-04` entries for `05` are fractions of a thousandth of a foot. Press **Enter** to leave the list and plot with **M**, **N**. End on the same lower-left framing used in cue 06 so the joined corner is easy to compare. The final scaled preview used for cue 01 can be recorded off-camera after this map. The exact print keys are in [setup.md](setup.md).

## Framing the actual DOS window

The tested window is 640×400 in text and 640×480 in map mode. Frame from the DOSBox client area and scale with nearest-neighbor. For 1920×1080, the full text screen at 2.5× gives 1600×1000, with space for margins. When the title, prompt or numbers are the subject, punch in on the relevant text rows. Keep the complete prompt and answer in view. Cut away from startup and DOS restart screens, which show the author's name and contact information.

The unregistered program draws registration text across the native map and then starts a moving worm that overwrites screen pixels. Record from before the **N** key on **M**, then use the first settled map for the following inserts. The native screenshots in `rehearsal/` identify the framing. Crop values here are relative to the 640×480 client raster, with the origin at top left.

| Insert | Crop (x, y, width, height) | Intended detail |
| --- | --- | --- |
| Angled corner on screen | `390, 0, 250, 200` | The top-right diagonal joins the top and right sides. |
| Open and closed gate | `24, 380, 400, 100` | The south line starts at about x=64 and y=479. The west line stops at y≈431 in the first plot and reaches the south line in the corrected one. Hold both at the same scale. |
| Scaled preview overview | `200, 0, 440, 302` | From the 40 feet/inch print preview. Crop the author's contact block out, and cover the name on the top text row with a black rectangle at `x=10, y=1, width=166, height=15` relative to the crop. The outline starts at the original first pixel row and remains visible. |

The map supplies linework only. Use the call display or coordinate list to read stations and distances. Give the gap, closure and acreage their own pauses and let each new keyed action follow the narration. Keep the visible registration wording in the crops as part of the working screen. Cut around the moving worm for a steady view, and hold the final connected corner for about three seconds.
