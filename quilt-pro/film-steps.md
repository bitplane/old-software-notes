# Screen steps and timing

Use [setup](setup.md) for the blank, maximized 640 × 480 screen. All pixel pairs below are **(x, y)** in that screen. The numbers assume the original palette and floating toolbar positions. Menus and dialogs are named for another screen size. These are pacing targets. Vary the pauses so the mouse and the narration stay together.

## 1. The rocker · 0:00–0:33

Start on the whole blank **Draw Block** screen. Let the pointer pass over the half-inch grid. As the narrator says “Snap,” click **Snap** in Tools **(610, 120)**. The default grid spacing is 0.50 inch and one inch is 96 pixels at Actual Size.

## 2. The blue blades · 0:33–1:23

Click **Right Triangle** in Patches **(620, 211)** and **Color 2** in the palette **(30, 454)**. It is the dark blue swatch near the left. For each triangle, click the square corner, release, move to the second point, and click again. A dotted preview follows the pointer between the clicks.

Build the first blade at **(211, 123) → (67, 123)** and let that dotted preview hold for the line about the other leg. Continue round the center clockwise. The center is **(211, 267)**, or **(2, 2)** on the rulers.

| Blade | First click in inches | Second click in inches | First click in pixels | Second click in pixels |
| --- | --- | --- | --- | --- |
| Upper left | (2, 0.5) | (0.5, 0.5) | (211, 123) | (67, 123) |
| Upper right | (3.5, 2) | (3.5, 0.5) | (355, 267) | (355, 123) |
| Lower right | (2, 3.5) | (3.5, 3.5) | (211, 411) | (355, 411) |
| Lower left | (0.5, 2) | (0.5, 3.5) | (67, 267) | (67, 411) |

Keep the whole block in frame and cut in closer after the first click if needed. The blue blade in each quadrant should touch the other three at the center.

## 3. Fill the block · 1:23–2:05

Click **Color 16**, white **(310, 454)**. The Right Triangle tool stays active. Click each square corner below, then the common center. Hold a beat on the completed pinwheel before opening the save menu.

| White patch | First click in inches | First click in pixels | Second click in pixels |
| --- | --- | --- | --- |
| Upper left | (0.5, 2) | (67, 267) | (211, 267) |
| Upper right | (2, 0.5) | (211, 123) | (211, 267) |
| Lower right | (3.5, 2) | (355, 267) | (211, 267) |
| Lower left | (2, 3.5) | (211, 411) | (211, 267) |

Open **Block > Save** **(106, 27), (120, 82)**. Type `PINWHEEL` in **Filename**, click **Title** **(297, 225)**, type `Rocker pinwheel`, and click **Save** **(454, 322)**. The title bar becomes **PINWHEEL.BLK 100%**.

## 4. Lay out the quilt · 2:05–2:57

Click **Color 5** **(89, 453)**, dark red, immediately before choosing **Layout > Quilt Layout** **(275, 27), (305, 47)**. Quilt-Pro uses the current color for the plain border and sash frames.

| Field | Pixel location | Value |
| --- | --- | --- |
| Block Width | (266, 120) | 12 |
| Block Height | (266, 155) | 12 |
| Blocks Across | (266, 192) | 3 |
| Blocks Down | (266, 228) | 4 |
| Border | (143, 263) checkbox, (266, 265) width | checked, 2.00 |
| Sashing | (143, 299) checkbox, (266, 300) width | checked, 1.00 |
| On Point | (143, 335) | unchecked |

On a fresh run Width is selected. Type `12`. For other changed entries click the field, press **Home**, then **Shift+End**, then type. The initial values for Across, Border and Sashing already match. The initial Block Settings are Single Block. Confirm the dialog reads **55 inches high, 42 inches wide**. Crop roughly **x=110–529, y=72–405** for the fields, preview and readout. After the spoken dimensions, return to the full screen and click **Ok** **(190, 374)**.

Let the layout draw. It should show a 3 by 4 grid of twelve blue-and-white pinwheels at about 6%. Choose **File > Save Project** **(19, 27), (66, 82)**. In the dialog type `ROCKER` in **Filename**, type `Rocker lap quilt` in **Title** **(297, 225)**, and click **Save** **(454, 322)**. The project has no separate border or sash design files.

## 5. Count the cloth · 2:57–3:49

Click **Layout** **(275, 27)**, click **Calc Yardage…** **(309, 118)** to open its submenu, then click **All Except Backing** **(483, 119)**. **Yardage Settings** should show **Seam Allowance 0.25** and **Fabric Width 44**. Let the viewer read these before pressing Return or clicking **Ok** **(240, 293)**.

Punch in on the results around **x=130–508, y=58–421**. Move the mouse alongside each row as it is read. The on-hand quantities belong to the film’s scenario.

| Color | Patches in the report | Estimated yards for the top | Cloth on hand |
| --- | ---: | ---: | ---: |
| Color 2 · Blue | 48 | 1½ | 2 |
| Color 5 · Red | 41 | ⅝ | 1 |
| Color 16 · White | 48 | 1½ | 2 |

Click **Print** **(407, 377)**. In **Print To File**, click **Output File Name** **(407, 219)**, enter `C:\YARDAGE.PS`, and click **OK** **(596, 202)**. Use the guest file dialog as part of the take if it fits the narration. This print returns to the results. Close results with **Ok** **(229, 378)**.

## 6. The cutting line · 3:49–4:46

Click **Select > Patch Template** **(333, 27), (372, 82)**. Click inside the blue triangle in the top-left corner of the top-left block **(58, 97)**. The status must read **1 Selected**. The patch outline is dashed.

Choose **Block > Template** **(106, 27), (130, 119)**. In **Template Settings**, the gray finished dimensions are **12.00 × 12.00** and **Seam Allowance** is **0.25**. Crop roughly **x=165–477, y=79–402**. After the allowance line, click **Ok** **(247, 366)**. In **Print To File**, click the field **(319, 174)**, type `C:\TRIANGLE.PS`, and click **OK** **(486, 158)**.

Cut to the rasterized template from the take for the last three lines. Match the [rehearsal proof](rehearsal/TRIANGLE.png). First show the small inset with patch A identified, then zoom to the two lines at its right angle. The solid sewing legs are six inches. The dashed line is offset a quarter inch and forms the cutting edge. The PNG is a 105 dpi preview. Use the original PostScript at actual size for a physical pattern.

## 7. Back to the rocker · 4:46–5:08

Switch off **Select > Patch Template** and use the **Unsel** button at **(611, 106)** if a patch remains selected. Choose **File > Open Project** **(19, 27), (54, 64)**. Click `rocker.prj` in the left list **(135, 252)**, then **Ok** **(408, 320)**. Cut from the open dialog to the result once it has redrawn. If the program asks to save a change from the print selection, choose **No** since the finished quilt is already on disk.

Hold on the reopened quilt with no selection and the cursor resting in the blank area to its right. For a closer look, crop the quilt on the left from roughly **x=0–305, y=54–429**, with a little margin around the red outer edge. Finish on the recognizable twelve-pinwheel pattern.

## Extra proof for the handoff

The project also prints through **File > Print** **(19, 27), (48, 185)**. Leave **Fit to Page** selected, click **Ok** **(253, 344)**, then type `C:\QUILT.PS` in **Print To File** **(410, 238)** and choose **OK** **(595, 223)**. This can be done off camera. Retain the two native files and the three prints from the filmed take.

To rasterize a print with Ghostscript, copy the small PostScript file to a temporary directory under `/tmp` first. The workshop Ghostscript process can read and write there.

```bash
qp_print_dir=$(mktemp -d /tmp/quilt-pro-print.XXXXXX)
cp C/TRIANGLE.PS "$qp_print_dir/"
gs -q -dSAFER -dBATCH -dNOPAUSE -sDEVICE=png16m -r105 \
   -sOutputFile="$qp_print_dir/triangle.png" "$qp_print_dir/TRIANGLE.PS"
cp "$qp_print_dir/triangle.png" shots/
```
