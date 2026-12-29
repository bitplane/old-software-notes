# Screen steps

Coordinates are in **1024 × 768 source pixels** from the upper-left corner. Start with the two title-bar rows and the tabs laid out as in the reference frames. A New sloper opens maximized in this setup. If it opens as a child window, maximize the child before filming. Use the mouse for all tab and menu changes.

The timings are a guide for a continuous take. Each numbered beat matches [the narration](script.txt). Use the full screen to show where controls live. After clicking a tab, cut closer while the values are being read or entered. Each crop below is `x, y, width, height` in source pixels. Keep the mouse moves and the field changes in the same order as the spoken lines.

## 01 · 0:00–0:30 · Start the sloper

- Start on **CADTERNS Custom Patternmaking Tutorial** ([frame](rehearsal/01-start.png)). Hold the program title in view for the spoken introduction. For the tutorial buttons, crop to `160, 225, 704, 396` if useful.
- Click **3 Program** (539, 529). Return to the full frame and click the blank-page **New** toolbar button (11, 59). Wait about two seconds for **Sloper Definition** and `Untitled.ctn`.

## 02 · 0:30–1:03 · Define the skirt

- In the left-hand lists click **Womenswear** (287, 165), **Skirt** (280, 221), **Close** (280, 341), and **cm** (280, 405), one at a time.
- On the right, click **Height** (647, 214), key `165`, and press **Tab**. Repeat at **Bust** (647, 262), `92`; **Waist** (647, 310), `72`; and **Hip** (647, 358), `98`. Leave User's Name and Weight empty. A number already in an edit box can be selected with Home, Shift+End before typing.
- Frame both sets of controls with `112, 111, 704, 396`. Hold the filled form several seconds, then show the mouse move to **Measurements**. The four numbers should read 165.0, 92.0, 72.0 and 98.0 ([frame](rehearsal/02-definition.png)).

## 03 · 1:03–1:43 · See the estimated draft

- Click **Measurements** (182, 89). Point to **Waist to Knee** and the **58.9** on its row in **Personal Measurements** (450, 360). Show the row and value in the `70, 105, 736, 414` crop ([frame](rehearsal/03-measurements-default.png)).
- Return to the wide shot and click **Sloper Preview** (307, 89). The three pieces first appear in the lower left at **100%**. Click the zoom arrow (198, 60). From the highlighted 100%, press **Up eight times**, then **Enter** to select **180%**. The list runs from high to low. Confirm the toolbar actually reads 180%.
- Identify the pieces at 180%. Point at the back with two darts (245, 240), the front with one dart (558, 220), then the upright waistband (747, 430). Hold the full preview as the comparison frame ([frame](rehearsal/04-estimated-preview.png)).

## 04 · 1:43–2:15 · Set the measured length

- Click **Measurements** (182, 89). In **Personal Measurements**, click **Waist to Knee** (450, 360), press Home, Shift+End, type `54`, then Tab. Show **54.0** in the left numeric column ([frame](rehearsal/05-knee-length.png)).
- Click **Sloper Preview** (307, 89). Keep the same scale and framing as the previous preview. At 180%, the green dashed lines at the bottom remain near y=692 while the waist drops from about y=140 to y=184. The blue hip line also comes down. Both panels shorten. The waistband stays put ([frame](rehearsal/06-shorter-preview.png)).

## 05 · 2:15–3:06 · Add room at the hips

- Click **Measurements** (182, 89) before opening the options. Click **Tools** (145, 37), then **Options...** (169, 57). On the first opening, **Overlay slopers** was grey. Click **Cancel** (649, 574), click the Hip measurement on the left (450, 190) to put focus back on the form, and reopen **Tools > Options...**. On the **View** tab, tick **Overlay slopers** (266, 451), confirm the checkmark and click **OK** (730, 574). Leave **Group sloper pieces** unchecked ([frame](rehearsal/07-overlay-on.png)). Options crop `124, 151, 816, 459`.
- Still in Measurements, follow the **Hip** row. Point to **98.0** (450, 190) on the left and **8.2** (730, 190) under **Ease Allotments** on the right. Replace the right-hand number using Home, Shift+End, `12`, Tab. Keep the crop long enough to read **12.0** and the waist ease of **2.0** one row above ([frame](rehearsal/08-hip-ease.png)).

## 06 · 3:06–3:50 · Compare and clear the overlay

- Click **Sloper Preview** (307, 89). The zoom stays at **180%**. The old and new patterns should both show. Cut to `145, 152, 704, 396` after the click. Follow the paired back side-seam lines down toward the blue hip line around (430, 365). The outer of the two black side cuts on the back is the wider draft. The right pieces shift sideways in the layout as the back grows ([frame](rehearsal/09-overlay.png)).
- Return to the full frame, click **Measurements**, then **Tools > Options...**. Untick **Overlay slopers** (266, 451) and click **OK** (730, 574) ([frame](rehearsal/10-overlay-off.png)).
- Click **Sloper Preview**. The old pair may still be visible. Click the zoom arrow (198, 60), press **Down once** and **Enter** for **170%**. This redraws the current outline alone. Click clear canvas (834, 480) to remove the highlight in the zoom box. Confirm there is one crescent on each piece ([frame](rehearsal/11-final.png)).

## 07 · 3:50–4:18 · End with the fitting pattern

- Hold the clear final preview. While the narrator names them, point to the green dashed stitch and black outer cut lines on the back side around (410, 475). The full program window works for the finish. A brief close view of the two lines can use `204, 279, 512, 288`.
- Move the pointer off the pieces, let the final three outlines read, and hold through the last sentence. A fit in scrap cloth is the next step, after the film.

## Reset and after-take checks

For another take, close the sloper without saving and restart the session. With the program closed, settings live at `$WORK/cadterns-wine9/drive_c/users/<user>/AppData/Roaming/Cadterns/Cadterns.ini`. The rehearsal used the CADTERNS default colours, `HemSetting=1`, `SeamSetting=1`, and **2.0 cm** piece spacing. If the last run ended with overlay on, set `Overlay=False` in that file before relaunching. Keep `GroupMode=False`. On every fresh preview, read the zoom value before applying the eight Up presses. They count from 100%.

After capturing the final screen, confirm the draft still matches the recipe. On the available Limited Version **File > Save As...** (30, 37 then 63, 143) was disabled on selection, with no file in the sloper folder. Clicking **Print** (79, 59) produced the **LV Limitation** warning. Acknowledging it closed the draft and returned to the tutorial box. Keep that test after capture. A filmed print attempt would end the take before the closing shot.
