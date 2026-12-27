# On-screen build

The cue numbers follow [script.txt](script.txt). This build starts on a blank sheet with the stock inch settings, layer 0 and style 1. The dimensions are a 1.56-inch opening for a 1.50-inch square, a 9-inch overall length and a 0.375-inch hanging hole. This is a flat profile. The nose is on the left.

At **READY**, press **Insert**, type one command line below and press **Return**. Wait for **READY** again. The top-line cross and the active point diamond are different. Press **S** at READY to end the current line. Each line of a command block is a separate entry. Prompts such as **diameter** take their answer directly, followed by **Return**.

| Cue | Target time | What the picture follows |
| --- | --- | --- |
| 01 | 0:00–0:25 | Start on the blank JIL2D screen. A short opener over the completed profile also works if you cut back to the empty sheet before cue 02. |
| 02 | 0:25–0:53 | Turn off the dot grid and frame the blank drawing. Pause briefly on the Insert prompt with the menu and icon pad in view. |
| 03 | 0:53–1:29 | Enter the first and second groups while the narration describes the upper jaw and the step back out. |
| 04 | 1:29–2:04 | Lay in the lower shoulder with straight segments, then draw the lower handle and its clipped end. |
| 05 | 2:04–2:33 | Bring the top edge back to the first point. Let the closed outline register before ending it with S. |
| 06 | 2:33–3:13 | Enter the hole center. Show the right-button traverse, the circle hint, the diameter prompt and the resulting hole. |
| 07 | 3:13–3:57 | Go in close on the mouth, then enter the reference points and place the vertical dimension. Hold on **1.56** for the clearance sentence. |
| 08 | 3:57–4:36 | Return to the wide view. Show the 9.00 size appearing below the wrench, then the hole callout above the right end. |
| 09 | 4:36–5:02 | Fit by menu. Show the final framing and save under WRENCH.DWG. |
| 10 | 5:02–5:27 | Open the saved copy and restore the wide framing. Hold the drawing for the closing sentence. |

Adjust these cue boundaries to the recorded voice. Cut routine wait time and repeated typing where needed, keeping the start of each input and the resulting change on screen. Keep the two jaw movements in cue 03 distinct, and keep the circle icon hint visible before release. Hold on a drawing or prompt only while the narration is about that view.

## 02. Frame and clear the grid

Hover **System1**, click **SETUP**, then hover the new **Setup** title and click **draw grid** once. Confirm the dots are gone. With the menu closed, enter the two commands below. The first command sets the view center to (5.25, 2.65) and zoom to 0.60. The second repaints. Use this frame before placing any points so the full outline grows inside the drawing area.

```text
.zoom 5.25 2.65 0.60
redraw
```

## 03–05. Draw the outline

At cue 03, enter these two groups. The first point is the top of the left nose, and the next two define the upper inside face. The third point is 1.50 inches back from the opening. The second group drops to the lower inside face and returns left to the lower nose.

```text
add (1 4.25) (1 3.78) (2.5 3.78)
add (2.5 2.22) (1 2.22) (1 1.75)
```

At cue 04, continue the **same** line around the lower shoulder and down the handle.

```text
add (2 1.5) (3.25 1.5)
add (4.5 2.5) (9.5 2.5) (10 2.75)
```

At cue 05, go around the right end and back to the nose. The last point repeats the first one and closes the outline. Press **S**.

```text
add (10 3.25) (9.5 3.5) (4.5 3.5)
add (3.25 4.5) (2 4.5) (1 4.25)
```

## 06. Drill hole

```text
add (9.25 3)
```

The diamond is the hole center. Press **2** for **Geometry**. With the cross somewhere in the drawing, hold the right mouse button and steer through the pad. Select **Circle**, the first icon in the fifth row of the full pad (x560, y162 on the 640 × 400 image). It sits under **arc+** and to the left of the two-point and three-point circles. The reverse-video icon and the scroll hint **makes circle with current point at center** are the checks. The highlighted icon moves with the held mouse and can be offset from the host pointer. Release when the hint is right.

At **diameter**, enter `0.375` and press **Return**. When the circle appears, press **S**. If the wrong tool opens a prompt, press **Delete** to leave the prompt and try the icon again. If you need to recover a take, with the center still current use Insert and `circle 0.1875` to make the same hole by radius, then press **S**.

## 07. Dimension the mouth close up

```text
.zoom 1.55 3 1.15
redraw
add (1 2.22) (1 3.78) (0.35 3)
vdims
```

Start the reference line after the hole's **S**. The first two points are the lower and upper tips of the actual jaws. The last point puts the dimension line to the left of the opening. The temporary diagonal is a reference line while placing the dimension. Press **S** after `vdims`. Leave the mouth filling the canvas while the narrator reads **1.56**. Keep the dimension and both extension-line origins visible. See [jaw close-up](rehearsal/jaw-close.png).

## 08. Dimension the length and hole

```text
.zoom 5.25 2.65 0.60
redraw
add (1 1.75) (10 2.75) (5.5 0.8)
hdims
```

The two endpoints tie the length to the left nose and right end, and the third point places the dimension below the part. Press **S** after **9.00** appears.

```text
set-dimformt 6
add (9.4375 3) (9.25 3) (8.25 4.35)
diamdim 1
```

The first point is the right rim of the hole, the second is its center, and the last places the leader. The fraction format displays the full drill size as 3/8. Press **S** again. For the hole line in the narration, keep the right end and its callout easy to read. Enter `.zoom 8.6 3.6 1.15` and `redraw` for a close frame. Then show the whole sheet again.

## 09–10. Fit, save and reopen

Use [setup and file steps](setup.md) to post **View**, choose **fit**, save **WRENCH.DWG** and reopen a copy. Keep the filename in view. End on the reopened sheet with the framing and selection cleared as described in the file steps. Save the other native formats after the take and make their reopened pictures.
