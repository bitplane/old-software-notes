# Screen steps

Start at the measurement chart in a fresh session. These are source coordinates at **1024 × 768**, with the origin at the upper left. The crop suggestions are `(x, y, width, height)` for editing. Use the full source for clicks and switch between the wide view and closer crops when a control or result needs to be read. Each cue matches [the narration](script.txt). Time the mouse travel and redraws to the corresponding words and hold long enough to read the new value.

## 01 · 0:00–0:25 · Open on the chart

- Start on the main window titled **Pattern Master: Boutique v. 2.2 Demo**. Frame `(0, 0, 800, 544)` so the name and chart are both in view. Keep the mouse off the fields while the narrator names the program. [Starting chart](rehearsal/01-measurements.png)

## 02 · 0:25–0:53 · Show how a measurement is taken

- Click the **40** in **Bust Circumference** `(349, 205)` to bring up the tape photograph and its instruction. Crop `(197, 86, 594, 320)` for the two together. Keep both body-shape rows on **Average** and leave the sample values in place. [Measurement help](rehearsal/02-bust-help.png)
- Return to the wider view and click **Next** `(704, 511)`. Wait for Blouses. **Back** on the chart ends the program in this demo.

## 03 · 0:53–1:27 · Change a coat into a cape

- On the wide view, click **Coats** `(35, 620)` on the left. It rises to the second row when selected. The default **Darted Classic** shows its back in green and front in blue. Give the viewer time to see the waist and bust darts. [Darted Classic](rehearsal/03-coat-default.png)
- Click **Cape** `(99, 211)` in the **Silhouette** group. Keep the two pieces and sketch together when they redraw in a crop around `(77, 82, 720, 495)`. Point to the curved shoulder and widening side, then to the small sketch at lower right. [Cape at defaults](rehearsal/04-cape-default.png)

## 04 · 1:27–2:02 · Length and closure

- Open **Center Back/Neck to Hem Length** at its arrow `(288, 409)`. With **24** selected, press **Down** 14 times and **Enter**. Watch the draft change proportions while the window fits it to the same space. Show the final **38** in a crop around `(80, 380, 310, 160)`. If driving with `xdotool`, `key --repeat 14 --delay 75 Down` followed by `key Return` is the tested sequence. [Length list](rehearsal/05-length-list.png)
- Open **Closures** `(288, 453)`. From **Single Breasted**, press **Down** twice, passing **Double Breasted**, then **Enter** for **Front Zipper**. Confirm the field and the disappearance of the buttons from the sketch. Hold the list open briefly before making the choice. [Closure list](rehearsal/06-closure-list.png)

## 05 · 2:02–2:31 · Allow for a coat underneath

- Open the **Fit Options** list `(460, 411)` from **Close**. Press **Down** three times and **Enter** for **Loose**. The options passed on the way are **Fitted** and **Semi Fitted**. The chest, waist, and hips change from **6 / 3 / 6** to **12 / 9 / 12** inches. Show the right half of the window around `(336, 88, 465, 488)` for the changing draft and move to `(334, 376, 290, 135)` to read the numbers. [Fit list](rehearsal/07-fit-list.png) · [Loose](rehearsal/08-loose.png)

## 06 · 2:31–3:22 · Hood, seam allowance, and zoom

- Leave **Jewel** selected on Torso. Click **Collar** `(35, 255)` in the Coats part bar, then **Hood** `(99, 294)`. Give the sketch time to redraw. The front and back facings in the big pane give way to a single purple hood draft. The hood also appears on the sketch. [Before](rehearsal/09-collar-default.png) · [Hood](rehearsal/10-hood.png)
- Open **Seam Allowances** `(385, 62)`, pause on **0.625 in**, then press **Down** once and **Enter**. Confirm **0.75 in**. For the number use about `(206, 45, 202, 139)` before returning to a view that shows the resulting draft. [Allowance list](rehearsal/11-seam-list.png)
- Click **Show Full Screen** `(99, 62)` and show the whole hood. Click **Zoom Window** `(77, 62)`, then drag from `(241, 296)` to `(562, 572)` in the canvas and release. The black triangular dart and the two purple edges near the bottom should fill the frame. Point toward the dart `(377, 295)`, then between the two edges near `(635, 350)`. Around `(144, 89, 530, 488)` shows both features after the zoom. [Full hood](rehearsal/12-hood-full.png) · [Dart detail](rehearsal/13-hood-detail.png)

## 07 · 3:22–4:01 · Compare the shape and inspect the two panels

- Click **Zoom All** `(55, 62)`, then **Show Small Screen** `(121, 62)` and **Torso** `(35, 139)`. [Finished Torso settings](rehearsal/14-final-torso.png)
- Click **Show/Hide Sloper**, the red-outline square `(148, 62)`. Keep the mouse on the button long enough to show where it is, then point to the end of the red fitting shape near `(678, 261)` and down to the cape hem. Crop to about `(339, 84, 458, 292)` for the overlay. [Fitting shape over the cape](rehearsal/15-sloper.png)
- Click that square again to clear it. Click **Show Full Screen** `(99, 62)` and trace the green back and blue front with the pointer. Keep the bottom hems in view. The black lines inside the panels are visible at this scale. [Full cape panels](rehearsal/16-cape-full.png)

## 08 · 4:01–4:43 · Keep the design sheet

- Click **Show Small Screen** `(121, 62)`, then **Print Design Sheet**, the blue **i** `(176, 62)`. The **Print : DesignFile** preview starts at **Full Scale**. This click also writes `DesignFile.dxf`. [First preview](rehearsal/17-print-preview.png)
- Open the scale arrow `(100, 45)`, press **End**, then **Enter** for **Fit to Paper**. Leave **All to Black** clear and line weight at **Normal**. Cut in to `(259, 190, 435, 448)` to show the sketch and values, or `(549, 290, 145, 338)` when reading the values. Point to **Closure = Front Zipper**, **Finished Length = 38**, and **Collar Style = Hood** as the narrator names them. The rough overlap of the heading and hood is present in the program's output. [Fit to Paper](rehearsal/18-fit-preview.png)
- Click the **printer** `(524, 45)`. Confirm **PSFile**, **Pages: 1**, **Page Area: 8.50 X 11.00**. Click **Yes** `(416, 446)`. In **Print to File**, click the **Output File Name** box `(135, 111)`, type `CAPE.PS`, and click **OK** `(338, 82)`. This writes the PostScript page to the program folder. [Print confirmation](rehearsal/19-print-confirm.png) · [Print to File](rehearsal/20-print-to-file.png) · [Output name](rehearsal/21-output-name.png)

## 09 · 4:43–4:59 · End on the cape

- Close the print preview with the purple **X** `(555, 45)` in its toolbar. End on the final Torso view, with the body panels above the cape sketch. Move the pointer into the clear area around `(798, 575)` and let the image hold through the last line. A closing crop around `(336, 85, 463, 490)` gives the sketch and outlines more space. [Closing view](rehearsal/23-closing.png)
- After the take, **File** `(17, 39)` shows only **Exit** `(36, 60)`. Click it when ready to reset. Keep the generated files before opening another design sheet. [File menu](rehearsal/22-file-menu.png) · [Collection instructions](setup.md#collect-the-files-from-the-take)
