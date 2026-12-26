# Rehearsal and recording

## Start the private Amiga

From this directory, run `./prepare.sh ~/tmp/oc-atcad-max-film` and launch `./launch.sh DISPLAY_NUMBER` from the new work directory. Substitute your assigned free Xvfb number, with no colon. Keep the launcher running in its own terminal. It owns both the emulator and its authenticated hidden display. **F11** in the FS-UAE window quits the emulator and the launcher shuts down Xvfb.

The setup uses the shared Workbench 3.1 system, the workshop FS-UAE binary and Kickstart, and a clean copy of ATcad Max 3.35 from `programs/atcad-max/original/x/ATcadMAX`. The second argument to `prepare.sh` can point at another configured private Workbench. By default it reads only the driver and printer setup files from `~/tmp/oc-try-atcad-max/system`. If that directory has moved, the exact UAEGFX and IFF_Printer ingredients are in [the setup notes](../../notes/setup.md). The launch script mounts the copied `system` as **System:** and the copied `work` as **Work:**. The guest boot script runs `CD Work:ATcadMAX`, `Assign ATcad: Work:ATcadMAX` and `Execute CAD-Start`.

Capture the 1280 × 720 FS-UAE window only. Coordinates below are pixels within that window, with its upper left at (0,0). They work at that exact size with mouse integration. In the work directory, `./replay.sh DISPLAY_NUMBER STAGE` performs a stage with visible mouse and keyboard input. Use it to check or recover a take. For the recording, make the pointer travel between controls and pause on the active tool and changed geometry. Avoid cutting directly from a tool click to a finished result. The final edit is 1920 × 1080 at 30 fps.

The startup **Version** box is dismissed at (640,376). Leave it off camera. For the opening shot, copy [cart-wheel.atc](drawings/cart-wheel.atc) into the private `work/ATcadMAX` drawer as `opening-wheel.atc` and open it with **Zeichnung laden**. Hold it for the first couple of sentences. Restart the emulator for the build from a blank 2.00× drawing. Begin the build with `spoke.ats` and `cart-wheel.atc` available as new filenames, so the Save requesters advance as rehearsed. If the FS-UAE software OpenGL notice is still visible after boot, wait for it to clear.

## Enter points and use requesters

- Toolbars use the left button. Hold the right button at the top edge for **Dateien**, **Zeichnen**, **Editieren**, **Ansicht** and **Service**. Drag to the German menu entry and release. Use the toolbar positions below for repeatability.
- Once a drawing tool is asking for `1.Punkt`, click the small bottom-right coordinate readout at (1187,695) until the **>** prompt appears. Enter **X**, **Return**, **Y**, **Return**. Click that same readout for the next point. Leave the pointer at the readout between two typed points. Keep the decimal point and enter each coordinate as written.
- On the way from point entry to a new tool, park on the blank top strip near (115,23) before moving to the next icon. Check the prompt after each tool click. An initial click while leaving the canvas can simply return focus to the toolbar.
- The large central entry strip used by rotation and text is at (540,343). Click in the strip, type, then press **Return**. In the text and dimension format boxes, click the appropriate numeric field and use Return after each number. Accept the whole format box with **OK**.
- In the top-left ARP file requester the **File** field is at (128,127) and **OK** is at (68,143). Click the field, use **Right Amiga+X** (right Super+X) to clear it, and type the basename. Leave **Drawer** as first shown to use the program's working drawer. Save and insert the same basename `spoke.ats`. If redoing a take and asked about overwriting, confirm only your own rehearsal file.

## Screen actions by take

| Script cue | Stage | What to show |
| --- | --- | --- |
| 01, 0:00–0:25 | Opening | Reopened wheel. Let the viewer read 250, see the six yellow spokes, and find the central bore. Cut to a blank canvas before the circle tool comes in. |
| 02, 0:25–1:18 | `start`, `circles` | Grid off, the circle icon, the first X and Y entries, then the four rings. Punch in briefly on the coordinate readout while typing the first point. Return to the canvas as the rim appears. |
| 03, 1:18–2:02 | `seed` | Press layer 8. Show the Line tool, then each of the two spoke edges. Let the pair sit on screen before making the symbol. |
| 04, 2:02–2:51 | `symbol`, `turn` | Show the small selection box around the pair, the hub insertion point, and the symbol filename. For Rotate, pause on the hub as the upper-left selection corner and on 60 in the angle strip. Let the downward spoke settle before the cut. |
| 05, 2:51–3:43 | `repeat` | Show one full insert-and-turn cycle for 120. Cut the repeated requester keystrokes for 180, 240 and 300. Keep each turn and the return of the final lower-right spoke on camera. |
| 06, 3:43–4:27 | `dimension`, `letter` | Set the dimension size, give the three points, then hold on 250. Show one text entry and let the right-hand notes appear over the last sentence. |
| 07, 4:27–5:10 | `fit`, `save`, `reopen` | Window Zoom, the native Save requester, and the drawing opened again. Allow a short read of the overall sheet. For a close shot of the bore and dimension, show two separate 16:9 crops from the application picture. |

### Circles and the first spoke

1. Click **Raster aus** at (1268,326) and check `Raster: Aus`. Click pale layer **0** at (250,22). Choose **Zeichnen > Kreis** or the left circle icon at (10,106).
2. Give center **(265,155)** for every circle. Give the radius points **(390,155)**, **(377,155)**, **(298,155)** and **(275,155)**, in that order. Each radius point completes a circle. The radii in millimetres are 125, 112, 33 and 10.
3. Click yellow layer **8** at (410,22). Choose **Zeichnen > Linie**, (10,46). Draw the first edge from **(290.102,176.421)** to **(358.856,216.116)** and the second from **(296.102,166.029)** to **(364.856,205.723)**. These are the intersections of two parallel lines, each 6 mm from the spoke axis, with the hub and inner rim. The 30° seed points down and right because Y increases downward.

### Save a symbol and use the hub as the pivot

1. Choose **Dateien > Symbol ausschneiden**, (91,22). Give the bounds **(268,158)** and **(370,220)**. The box encloses both spoke edges. Give **(265,155)** as the third point for the symbol origin. Save `spoke.ats`. Both yellow lines remain in the drawing.
2. Choose **Editieren > Drehen**, the curved arrow at (1268,126). Give **(265,155)** and **(370,220)**. The upper-left corner is the hub center and therefore the pivot. The strict interior of the box contains both lines and excludes the centers of the four circles. In **Drehwinkel eingeben**, enter **60**. Positive angles turn clockwise in this view. The pair now points straight down.
3. Choose **Dateien > Symbol einfügen**, (70,22). Give **(265,155)** and select `spoke.ats`. The seed reappears down and right. Repeat the same Rotate box, with **120** this time. The other spoke stays put.
4. Insert again and rotate by **180**, **240**, then **300**, one fresh insertion per turn. Each previously turned pair lies outside the lower-right box. Insert one last time and leave it at its original 30°. Press **Neuzeichnen**, pencil at (211,22), to clear transient point marks. There should be six pairs evenly spaced at nominal angles 30°, 90°, 150°, 210°, 270° and 330°.

### Dimension, notes and framing

1. Choose **Service > Bemaßungsformat**, (511,22). Set **Texthöhe** 8 at (660,303), **Textbreite** 5 at (660,319), and **Pfeiltyp** 2 at (660,351). Leave the stock font at **2**. Click **OK** at (583,375).
2. On layer **8**, choose **Zeichnen > Bemaßung H**, (10,146). Give the outside extremes **(140,155)** and **(390,155)**, then **(266,294)** to locate the dimension. The result reads **250**. Redraw.
3. On layer **0**, use **Service > Textformat**, (491,22). Set height 12 at (660,319) and width 8 at (660,335). Leave stock font **1** and accept at (583,375). Choose **Zeichnen > Text**, (10,126), give **(425,56)**, then type `CART WHEEL` in the large central strip. Each label takes a fresh click on the Text icon.
4. Use layer **8**, change the text height to 7 and width to 5 in the same dialog, then put `FRONT VIEW` at **(425,79)**. Switch to layer **0** for the following text, with x = 425 throughout.

   | Y | Lettering |
   | --- | --- |
   | 114 | `250 OUTSIDE` |
   | 130 | `224 INSIDE` |
   | 153 | `66 HUB` |
   | 169 | `20 AXLE BORE` |
   | 192 | `6 SPOKES AT 60 DEG` |
   | 208 | `12 WIDE` |
   | 239 | `ALL SIZES MM` |

5. Use gray layer **2**, (290,22), and **Linie** from **(425,98)** to **(538,98)** for the divider. Redraw.
6. Choose **Ansicht > Fenster Zoom**, (190,22), and type the corners **(110,22)** and **(550,300)**. Redraw and check the right-hand notes and lower dimension. Keep this zoom for the save. Choose **Dateien > Zeichnung speichern**, (31,22), and save `cart-wheel.atc`. Reopen it with **Dateien > Zeichnung laden**, (10,22). Use the reopened view as the closing hold.

## Drawing files for the film

Pull the files written by the filmed run from the private `work/ATcadMAX` drawer. Keep `cart-wheel.atc` and `spoke.ats`. Capture the reopened ATC after a clean start. To check the ATS by itself, start blank, turn off the grid and use **Symbol einfügen** with insertion point **(265,155)**. This should show only the two yellow lines. The project icons and UAE filesystem metadata are separate from the drawings.

The standalone **DXF_Out**, **Plotter** and **Printer** programs produced the rehearsal exports. Do these after the drawing take. In the **Workbench > Execute a File** requester (Right Amiga+E), you can run a private guest script in the same drawer with the commands below. The normal editor boot script is `work/command`, which can also be replaced in the private guest before reboot for this pass. The boot-time `Pages:` assign comes from `prepare.sh`.

```text
CD Work:ATcadMAX
Echo "cart-wheel.atc" >RAM:dxfout
DXF_Out
Echo "cart-wheel.atc" >RAM:plot
Plotter
Echo "cart-wheel.atc" >RAM:Druck
Printer
```

1. At **DXF File NAME**, enter `cart-wheel.dxf` and press Return. The file is written to the current drawer. When the prompts come back, two blank Returns close DXF_Out. The file contains four native circles and the other geometry and lettering as lines. It flips the sign of Y.
2. In **Plotter**, right-drag from **Projekt** to **Plotfile Ausgabe**. At 1280 × 720 these are near (24,5) and (77,25). Click **OK** at (584,367), clear the default `cart-wheel.atc` in **File** with Right Amiga+X, and type `cart-wheel.plt` before accepting. The preview draws a red plot limit. Check the exported geometry against the editor view. Quit with **Projekt > Ende…** at about (58,35) and confirm at (584,367).
3. In **Printer**, the handoff loads the drawing by basename so the printed footer has the basename and date/time only. Hold the right button over **Projekt** and highlight **Drucken** before releasing. On the rehearsal PAL image hosted in the 1280 × 720 window, the menu opened near (165,51) and **Drucken** was at (195,100). The actual menu position can shift with PAL overscan. Check the menu text. Click **OK** on the print confirmation at about (643,392). Copy `work/pages/Page.00001` as `cart-wheel.iff`. The configured IFF_Printer wrote a 1920 × 2400 ILBM. View the page off camera and verify that the full drawing is present. `ffmpeg -i cart-wheel.iff -frames:v 1 cart-wheel-print.png` decodes a preview.
4. For the exchange-format screenshots, use the standalone **DXF_in** and **HPGL_In** tools, each first taking its source file and then a destination `.atc` basename. Open the result in the editor and click **Auto Zoom** at (150,22). The round-trip is for inspection. Retain the original exported bytes as the fixtures. In rehearsal the DXF reimport displayed in white. The HPGL reimport showed polygonal circles and dashed linework.

## Readability in the edit

At full size, the sheet shows the relation between the rim and the notes. For the coordinate entry, crop toward the bottom-right readout before returning to the wheel. For the diameter, use a temporary crop around the bottom of the wheel while the number is spoken. For the bore, hold a different crop around the hub long enough for both concentric circles to register. Keep the pointer and the control being operated together in the action shots. Hold on the reopened drawing for the end.
