# Recording the clock face board

[Description and drawing sizes](description.md) · [Narration](script.txt) · [Timed shots](timeline.tsv)

## Start on a private display

Work from this directory. Use an unused work directory and a display number assigned to your session. The following starts the original installer from the archived disk images, with the Microsoft Bus Mouse, HP 7475 and 800×600 graphics. It installs the 2D module and its translators. Keep the terminal running. The installer snapshots under the work directory show the chosen devices and the end of the install.

```bash
./session.sh install ~/tmp/oc-film-versacad DISPLAY_NUMBER
```

In another terminal set `WORK` to the same directory and `D` to the assigned display number. A whole rehearsal takes about two minutes. For the film, call the stages a few at a time from the timeline and give the narration room between the prompts.

```bash
./rehearse.sh "$WORK" "$D" start base outline arch dial seed repeat dimension-style width height lettering save
```

Use `./session.sh run "$WORK" "$D"` when restarting an already installed copy. To stop the copy, use `./session.sh stop "$WORK" "$D"` from another terminal or press Ctrl-C in its terminal. Leave the session window on its private display.

## Controls for the take

- The capital letter in each left-menu item is its hotkey. With this mouse driver the menu is operated by keyboard. The visible small crosshair is the program's pointer for picking and placement.
- F1 then A puts points in absolute keyboard mode. Type **X Enter Y Enter** for each pair in the tables. F1 then M restores mouse mode so the letter keys operate menus again. Enter alone ends an empty `Text:` prompt.
- Q keeps completed commands and goes up a menu. Escape can undo work, including dimensions. In DOSBox-X use the supplied `vk.py` for reliable F-key codes and repeatable mouse motion. `goto` homes the device before moving, so use it at the beginning of a shot or allow that move in the edit. The subsequent `move` operations are relative.
- The source is 800×600. In the active drawing, X=−2 is roughly screen x=80, Y=−1½ is screen y=532, and one inch is about 40 pixels. Coordinates below are pixels from the top left of the **emulator window**. The Y direction in the drawing points up.
- Start each full take in a fresh installed copy or from the DRAFTING base view with the old workfile cleared, still in inch units with quarter-inch increment. Filer > New keeps settings. For a second full take a fresh DOS drive copy should omit `V2D.WRK` and the prior `FACE.2D`, or use a different save name and check the properties. During install or replay, if a prompt differs, stop feeding keys and look at a screenshot before proceeding.

## 1–4 · Set the view, draw the profile and opening

From the VersaCAD launcher, **D** opens Drafting. Wait for the graphics screen, then click inside once to capture the mouse. In DRAFTING choose **F**iler > **N**ew > **Y** > **Q**. Set the view via **U**nits > **B**ase. Enter left `-2`, right `16` and bottom `-1.5`. Press **Q**. **F2 N** sets snap None.

| Beat | Where to go | Points in order | End state |
|---|---|---|---|
| 2 | DRAFTING > **A**dd > **L**ine | (1,7), (1,1), (9,1), (9,7) | F1 M, **Q** leaves the three joined sides and returns to ADD. |
| 3 | ADD > **A**rc, **THREE PTS** default | (9,7), (1,7), (5,11) | The semicircle appears and the menu returns to ADD. F1 M. |
| 4 | ADD > **C**ircle > **D**iameter | (2.5,6.5), (7.5,6.5) | A 5-inch circle, with no horizontal line drawn across it. F1 M returns the menu keys. |

Start entering points only once that command's prompt is ready. For the arc, the first two picks are its ends. The third pick gives the crown.

## 5 · One hole, then three copies

1. ADD > **C**ircle. Keep **CENTER/RAD**. **F2 I** selects ¼-inch increment snap, visible as the second status letter. Move to screen (240,392). The status reads (2,2) in inches. Click for the lower-left center.
2. At the second circle menu press **R**adius. Enter `.1875` at `Enter new circle radius:`. Move a little to show the locked circle, then click to commit it. Move away to reveal it.
3. **Q** to DRAFTING, then **M**odify > **C**opy > **R**epeat > **T**wo dir. Modify starts with the last object, the new hole. Enter `2` and `2` at the total-count prompts.
4. On `define the change in the X direction`, move to screen (480,392), read (8,2), then click. Move up and left to (240,192), read (2,7), then click at the Y prompt. Display checkpoints are [the X pick](evidence/04b-x-step.png) and [the Y pick](evidence/04c-y-step.png).
5. Move the crosshair away so the copies are easy to see. **Q Q** keeps them and returns to DRAFTING. The original plus three copies give centers (2,2), (8,2), (2,7), and (8,7).

## 6 · Put the two outside sizes on the board

Set the dimension color and text before opening Dimension. In DRAFTING > **P**roperties > **C**olor enter `3` (green). **T**ext sets width and height. Enter `.35` for each, then Enter for font, column and row. **Q**.

- **Width.** DRAFTING > **D**imension > **L**inear > **S**ingle > **O**bject. Click near the left end of the bottom edge at screen (208,432), then near the right end at (512,432). The program uses the line's exact ends. At **LIN HGHT**, press **X**axis. Move down to about (360,472) and click to set depth. On **DIM TEXT** press **I**nches. Lock and Center are on by default. Move slightly and click to place `8"`.
- **Height.** Back in **LIN SINGL** select **T**wo pts. F1 A. Enter (9,1) for the bottom and (5,11) for the crown. F1 M, then **Y**axis at **LIN HGHT**. Move to (560,231), click, press **I**nches at **DIM TEXT**, move slightly right and click to accept `10"`. **Q Q Q** returns to DRAFTING and commits both sizes.

The height number is vertical. The 0 in the standard lettering is slashed. Read the numbers aloud and keep each on screen long enough to read.

## 7–8 · Letter, save and verify

Set Properties > Color `1` for white lettering. For the title, Properties > Text width `.21`, height `.34`, then keep the other three values with Enter. Go to DRAFTING > Add > Text. Type `CLOCK FACE BOARD`, Enter, then F1 A and (10.75,10.4); F1 M. Press Enter at the empty `Text:` and Q for DRAFTING. In Properties > Text set width `.185`, height `.29`, then keep the other three values. Return to Add > Text. Repeat the same enter-text, F1 A, coordinates, F1 M cycle for each line below. Their shared X is 10.75.

| Y | Text |
|---:|---|
| 9.7 | 3/4 IN PINE |
| 8.85 | ARCH RADIUS 4 IN |
| 7.85 | DIAL OPENING |
| 7.35 | 5 IN DIAMETER |
| 6.85 | CENTER 4 IN FROM |
| 6.35 | LEFT, 5 1/2 UP |
| 5.35 | 4 SCREW HOLES |
| 4.85 | 3/8 IN DIAMETER |
| 4.35 | 6 X 5 IN CENTERS |
| 3.6 | LOWER LEFT HOLE |
| 3.1 | 1 IN FROM LEFT |
| 2.6 | AND BOTTOM |

Enter at the empty text prompt, then **Q K** for DRAFTING and a fresh redraw. Save with **F**iler > **S**ave > **A**ll. Type `FACE`, Ctrl-End, Enter, then **Q Q**. The saved file is `C:\VCAD53\V2D\DRAW\FACE.2D`. If asked whether to replace, choose the name that belongs to this take. Exit Drafting with **X Y**, then restart the emulator. Start Drafting again and use **F**iler > **N**ew > **Y**, then **G**et > `FACE` > Ctrl-End > Enter > **Q**. Clearing the workfile before Get proves the reopened picture comes from the named file.

## Picture and sound

- Record the DOSBox-X client window at 30 fps. On its hidden display, `xdotool search --onlyvisible --class dosbox` gives the window ID. FFmpeg can take `-f x11grab -framerate 30 -draw_mouse 0 -window_id "$ID" -i ":$D"` at 800×600. The thin CAD crosshair remains in the capture. The main DOS launcher is text mode at 720×400. Capture it as a separate opening clip or start with the Drafting screen if the recorder cannot follow the mode change.
- Fit the 4:3 drafting picture into 1920×1080 with black side bars, using nearest-neighbor scaling for the bitmap text. Use a close view of the actual prompt and its menu when selecting Radius and Repeat, and brief close views of the width and height after clicking the depth. Width is around (350,486), height text around (574,231). The lettering sits at x≈590–790. The [reopened preview](picture.png) is the opening and closing reference.
- Begin each spoken instruction just before its corresponding menu key or pick. Use the staged script to stop between actions. In manual shots, move smoothly between the first pick and the next. The two-point circle and the array can finish quickly, so keep both cursor moves and the result. Give the two dimension values and the screw-hole notes time on screen.
- Narrate with the workshop voice from `shared/voice/speak`, following `script.txt` in plain delivery. Keep the menu and filename within the program's window, and leave the desktop, host paths and terminal out of frame.

## Drawing files for the film handoff

After saving the filmed take, `./rehearse.sh "$WORK" "$D" spool leave export` makes the HP-GL spool and three interchange copies. From DRAFTING choose Output > Create spl, name `FACE`, accept paper A, velocity 15 and the default plot spec. This produces a page-fit check plot. For a full-size cutting pattern, use the drawing dimensions and set the print scale explicitly. Exit both Drafting and the launcher with **X Y**, then **X Y**. The exact DOS commands are:

```text
cd \vcad53\v2d\draw
dlink /d face.2d face.dxf
ilink /i face.2d face.igs
vlink face.2d face.twg /t
```

Use the filmed `FACE.2D`, `FACE.DXF`, `FACE.IGS` and `FACE.TWG` from `V2D\DRAW` and `FACE.SPL` from `VCAD53\SPOOL`. Place those with the reopening picture and a contents note in `new/testdata/` during film production. The tested plan files and evidence are described in [check.md](check.md).
