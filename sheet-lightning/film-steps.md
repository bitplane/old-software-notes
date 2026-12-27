# Recording steps

Use the matched beat IDs in [script.txt](script.txt). Target 5:20–5:45, including the pauses to read the dimensions and the final page. Show the pointer arriving at each control. Shorten the waits during pointer corrections, computation and file writes. Keep each menu open long enough to read and let the narration reach the result before moving on.

## Setup

Start a private copy of Sheet Lightning 3.60 in DOSBox-X. The tested settings are 16 MB, VGA, 60,000 fixed cycles, locked mouse emulation, scan codes enabled, and a doubled 1280 × 960 application window at the origin of the hidden X display. The capture is that 1280 × 960 rectangle at 30 fps. For a 1920 × 1080 frame, centre the 4:3 picture on a dark matte. Cut to tighter crops for the dimension entry, the Parametric System's length row, and the pattern edges. Use nearest-neighbour scaling for the DOS pixels.

The exact keystrokes and mouse movements can be driven by [replay.sh](replay.sh). Use your assigned display, a fresh private copy for each complete take, and the workshop path when initialising the copy. Run `start` in a dedicated terminal. Wait for the title page before running `desk` in a second shell with the same exported values.

```sh
export SL_WORK="/absolute/path/to/a/private/work-folder"
export SL_DISPLAY=:860   # use the hidden display assigned to the recording session
./replay.sh init /absolute/path/to/oldcad-data
./replay.sh start
```

```sh
./replay.sh desk
./replay.sh body
./replay.sh spout
./replay.sh taper
./replay.sh raise
```

Pause between commands for the corresponding beats. Take additional cuts manually with `./replay.sh keys …` using the words below. The helper's `a:x,y` selects a DOS position in the 640 × 480 image. `r:dx,dy` sends relative host mouse counts. `l:TEXT` types and presses Enter, `L` is left click, `k:KEY` presses a key, `w:SECONDS` waits and `s:NAME` takes a native-size still. The `keys` action uses the copied workshop helper. A jog left can free an arrow trapped in the room. A filename already present produces a prompt. Start from a fresh copy or use a new filename before recording.

To close the private emulator, use **File → Quit** (`Alt+f`, `q`). Choose **No** to the save prompt if the drawing is already saved, then press Space on the final screen. The launcher exits from DOS and closes its hidden X display.

## 01 · Opening · 0:00–0:33

Open on the finished model from beat 06, with a brief closer look at the joint. Cut to the empty blue room when the narrator introduces Sheet Lightning. Start the take by pressing Space on the title page and Enter on **Design System**. Click once to lock the DOS mouse. The whole interface is useful here so a new viewer sees the left commands and top menu bar.

## 02 · Body · 0:33–1:23

1. On page 1 of the left commands, click `next..` at (75,344). Page 2 contains **ORTHOG** at (90,168). Turn it on so it is magenta. X, Y and Z start enabled.
2. **Scene → Room Size** (`Alt+s`, `r`). Enter `220`, `300`, `160` in order. The room redraws. **Compute → GRID → Default** (`Alt+c`, `g`, `d`). Enter `60` for diameter. Escape dismisses the menus. Keep room size and diameter boxes readable.
3. Click **V3D** (75,40). Home sets the cross to a known position. F5, enter `60,60,120`, then Home. The rehearsed replay uses the initial downward direction from this position. F5, enter `100`, and left-click to set the other end. Hold on the upright cylinder. Its other centre is at (60,60,20). [Body frame](rehearsal/02-body.png)

## 03 · Branch · 1:23–2:13

1. **Match → Copy Face** (`Alt+m`, `o`). Confirm the menu now reads **Off**, then Esc. Set **Compute → GRID → Default** to `26`. Click **X** (75,72) once so it is dark. Movement stays in the YZ plane for the spout.
2. On left page 1 select **SLIDE** (90,168). Enter selects element **1**. With the cross in the drawing room, press F5, enter `60`, and left-click to fix the point on the body axis. The distance is measured down from the first end at the rim.
3. Turn **ORTHOG** off. Back on left page 1 click **ANGLE** (90,184), Enter for the initial angle choice, then enter `60`. The mouse now determines the direction on the cone of possible angles. From the replay's starting cross after the angle entry, move right (relative `100,0`), then slightly up (`0,-15`), and click. F5, enter `90`, click again. Briefly hold on the **Match Up Element (Yes/No)** prompt, then type `n`. The replay switches **ORTHOG** back on before the taper. [Branch frame](rehearsal/03-branch.png)

## 04 · Taper and save · 2:13–2:50

1. Select left page 1 **SECTION** (90,152), then Enter for **CIRC**. Get the cross into the room. F5, enter the free end position `60,138,105` and left-click. This selects the spout at a place where the body is clear. F5, enter `0`, click, then F5 and enter `14`. Answer `n` to the next **Match Up Element** prompt. The spout is now Ø26 to Ø14.
2. **File → Save As** (`Alt+f`, `v`), type `SEED90`, Enter. Record the short design as a checkpoint. The 90 mm length rises 45 mm from the starting height of 60, so the centre of the mouth is at 105. The actual side-by-side comparison comes in the next beat. [Short drawing](rehearsal/04-short.png)

## 05 · Raise the spout · 2:50–3:50

1. **File → PARAMETRIC → Transfer Design**. Keyboard sequence `Alt+f`, `p`, Down four times, Enter. This analyses the live design. The window initially shows four group headers. Click **EXPAND** (178,392), then **ZY** (47,424) to see the height in profile. The first group is the body. Zoom the edit on the second group's **Length 90.00**, at (180,152), and keep the top of the body and the short mouth visible in an adjacent or following crop. [90 mm profile](rehearsal/05a-short-profile.png)
2. Click that **Length** value. Type `136` and Enter. Click **ZOOM ALL** (68,376) so the new mouth is in frame. Check the value **136.00**, the two diameters **26.00** and **14.00**, and the 60° angle. Give the new profile a moment so the viewer can see the opening rise above the rim. [136 mm profile](rehearsal/05b-long-profile.png)
3. Click **TRANSFER** (382,392) and **Yes** (228,248) to **Replace Parametric In Designer?**. The Design System comes back in profile. **File → Save As** (`Alt+f`, `v`) under `SEED136`. The profile is a useful before-cut view with the spout drawn through the wall. [Transfer prompt](rehearsal/05c-transfer.png)

## 06 · Cut and unfold · 3:50–4:46

1. **Compute → Cut_3D_Model** (`Alt+c`, `u`), Enter on **ALL**. Wait until the cyan spout stops at the cylinder wall. Keep the profile long enough to see what disappeared, then click **V3D** (75,40) and press Esc to show the isometric cut model. Take the opening shot here. [Cut model](rehearsal/06a-cut-iso.png)
2. On left page 3, click **FLAT** (90,184). The element chooser starts on **1**, so Enter gives the body. The top-left rectangle is the body unfolded, with the hole cut in it. The bottom-right view is the rolled body. Zoom into the hole and leave time for the eye to find it. [Body flat](rehearsal/06b-body-flat.png)
3. Escape returns to the room. Use **FLAT** again and choose **2** (Down, Enter). Hold on the curved boundary of the unrolled spout where it fits into the hole. The shorter arc is the mouth. [Spout flat](rehearsal/06c-spout-flat.png)

## 07 · Plotter file and page · 4:46–5:39

1. Esc out of the viewer. **Output → FILES OUTPUT → HPGL Pattern** (`Alt+u`, `f`, `g`). Type `SEEDF.HGL`, Enter. Let the export complete and dismiss the completion screens with Enter then Space. This output stacks the two unfolded patterns. [Files Output menu](rehearsal/07-output.png)
2. Bridge from the native pattern to the [A4 cutting page](seedling-can-a4.pdf). Show the page itself, without a PDF-reader window. First show the whole page, then move in on the body hole, the wide edge of the spout, and the 100 mm rule. End with a short hold on the full sheet. The narration describes a dry assembly. The finished page is ready to print at Actual Size.
3. After the filmed take, use the same Files Output menu for **DXF Pattern** (`p`, `SEEDF.DXF`) and **DXF 3D-Design** (`f`, `SEEDM.DXF`). Use the final GRD with a fresh **Cut_3D_Model → ALL** if the save has been reopened.

## Exact commands after `raise`

```sh
./replay.sh keys a:228,248 w:1.5 s:long-wire save:SEED136 cut:u s:cut-model
./replay.sh keys c:V3D w:.6 k:Escape s:cut-iso c:FLAT w:1 k:Return w:2 s:body-flat
./replay.sh keys k:Escape c:FLAT w:1 'k:Down Return' w:2 s:spout-flat
./replay.sh keys out:5,SEEDF.HGL out:4,SEEDF.DXF out:3,SEEDM.DXF
```

To pick up mid-take, copy `SEED90.GRD` or `SEED136.GRD` from [drawings](drawings/) to the private DOS `c/SHEET/` directory. In **File → Load** (`Alt+f`, `l`), decline saving the current drawing if asked, then type the base name and press Enter to show the preview. Click **OK** (172,344) to load the selected drawing. Use **Scene → Centre View** (`Alt+s`, Down five times, Enter) to bring it into frame. Reload the short model for beat 05 and skip that beat's Save As if the short file is already present. Reload the final design for the cut and flat shots and run the cut again before exporting.
