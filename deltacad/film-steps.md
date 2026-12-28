# Blank-sheet take

Use the 1120 × 630 private display from [setup](setup.md). Fill the DeltaCad window and maximize its drawing child window. At that size the menu bar is near y=32, the active tools near y=53, the tabs near y=75, and the command prompt and entry are along the bottom. Pixel positions in these steps refer to this view. Use the UI labels if the window has moved. Begin with the startup notice dismissed and a blank sheet visible.

Let the viewer see the pointer travel from the tab to the button and the request change at the bottom. Hover just long enough to read the tooltips for Continued, Three Point Arc and Ellipse. Type a few of the coordinate pairs at a readable speed. On repetitions, leave enough time to see each finished segment before entering the next pair. The [script](script.txt) uses the same cue numbers below.

## 01–02 | 0:00–0:46 | Show the job and set up the sheet

1. Open with a short look at the completed native drawing from rehearsal, or record this insert after finishing the take. Show the whole profile while the narrator mentions the two tips and the bobbin opening. Cut to the blank DeltaCad window as he starts the new sheet.
2. Click **File → New**. In **Create New File from template**, keep `default.dc` and Drawing Scale `1.000`. Click **OK**. The bottom-right Scale is the view scale and can change independently of the drawing scale.
3. Click **View → Box**. Enter `-1.15,-3.25` for the first corner. The second prompt starts in Offset, so enter `15.3,7` to reach the opposite corner at `14.15,3.75`. This is the whole-drawing view used throughout. Its view scale is about `1.684`.

For drawing input, a pair or number in these steps means type it and press **Enter**. **Enter alone** means the entry is empty. For the point sequences below, first pair is absolute and subsequent pairs are **Offset** where indicated. The status line says **Offset** at the left when relative input is on. If it differs, press **F2** before entering a pair. After the first point, watch the rubber band preview but keep the pointer outside the sheet when you want a clean view.

## 03–04 | 0:46–1:41 | Draft both straight sides

1. Click the **Line** tab. Choose **Thick** in its weight list at the right and leave the color black and the style solid. Click **Continued**, the second tool, with the connected segments icon at about (83,53). The menu path is **Draw → Line → Continued**.
2. Give the upper chain in this order.

   | Step | Type | Mode |
   | --- | --- | --- |
   | Start by the left tip | `3/16,1/4` | Absolute |
   | First shoulder | `2.8125,0.75` | Offset |
   | Six-inch straight | `6,0` | Offset |
   | End beside the right tip | `2.8125,-0.75` | Offset |
   | End the chain | Enter alone | |

3. Still in **Continued**, give the lower chain. Hover near the first shoulder on screen as it appears so the viewer can relate the two chains.

   | Step | Type | Mode |
   | --- | --- | --- |
   | Start by the left tip | `3/16,-1/4` | Absolute |
   | First shoulder | `2.8125,-0.75` | Offset |
   | Six-inch straight | `6,0` | Offset |
   | End beside the right tip | `2.8125,0.75` | Offset |
   | End the chain | Enter alone | |

## 05 | 1:41–2:08 | Round the tips

1. Click the **Circle** tab and set its separate weight control to **Thick**. Keep black and solid. Click the **Three Point Arc** button at about (202,53), sixth from the left, or **Draw → Circle → Three Point Arc**.
2. Start at one end of a side, pass through the tip and end at the other side. Both of the last two entries are offsets from the immediately preceding point.

   | Tip | Start (absolute) | Through (Offset) | End (Offset) |
   | --- | --- | --- | --- |
   | Left | `3/16,-1/4` | `-3/16,1/4` | `3/16,1/4` |
   | Right | `11.8125,0.25` | `3/16,-1/4` | `-3/16,-1/4` |

3. Leave the cursor at a tip for a beat as the outline closes.

## 06–08 | 2:08–3:25 | Lay out and revise the pocket

1. On the **Circle** tab click **Ellipse**, seventh button at about (229,53). Give its center `6,0`, then **Enter alone** at the angle prompt to accept zero. Give first radius `2.5` and second radius `3/4`. This makes the first version of the opening, 5.00 × 1.50 inches.
2. When the full outline and first ellipse are visible, choose **View → Box** again. Enter `2.9,-1.35` absolute, then `6.2,2.7` in Offset. The view scale is about `0.682`. The ends run out of the frame. Both straight shoulders and the oval are in view. Trace the top and bottom strips with the pointer.
3. Click the **Edit** tab. Its red **E** tool is **Edit Object** and is normally already active. Move over the oval's top near (550,232) until the whole oval highlights red. Click it. The dialog is titled **Edit Circle** even for an ellipse.
4. In the **Radius** row, click the right-hand **Y** field, initially `0.7500`. Use **Home**, then **Shift+End**, then type `0.625`. Wait long enough to see the new value before clicking **OK**. The X radius stays `2.5000`. Let the audience see the top and bottom of the oval move inward while the outside edges stay still. Keep the close view for the first dimension.

## 09 | 3:25–3:52 | Dimension the pocket in close view

1. Click **Dimension**. Choose the navy swatch in the color list, between olive and purple near the bottom. The precision box should read `.01`. Click **Font** at the right and set Arial, **Bold**, size **20**, **Always Horizontal**, then **OK**. This setup can be cut tightly before the spoken instruction if it runs long.
2. Click the **Vertical** tool (second button, about (129,53)). Enter the first row of the table below while zoomed in. The settings apply to all four dimensions. Each row starts with an absolute point, continues with an offset from that point, and ends with an offset from the **second** point. Hold the close view on **1.25** while the narrator reads the number.

   | Cue and measurement | Tool | First (absolute) | Second (Offset) | Text (Offset) |
   | --- | --- | --- | --- | --- |
   | 09 Pocket width 1.25 | Vertical | `6,-0.625` | `0,1.25` | `0.85,-0.625` |
   | 10 Pocket length 5.00 | Horizontal | `3.5,0` | `5,0` | `-2.5,1.85` |
   | 10 Overall length 12.00 | Horizontal | `0,0` | `12,0` | `-6,-1.85` |
   | 10 Overall width 2.00 | Vertical | `9,-1` | `0,2` | `4.15,-1` |

## 10 | 3:52–4:31 | Give the remaining sizes

1. Press **Ctrl+B** once for **View → Previous**. The full view returns at about `1.684`. If you made extra view changes, repeat the whole-drawing Box from cue 02.
2. On **Dimension**, click the **Horizontal** tool (first button, about (101,53)). Enter the two horizontal rows in order. Click **Vertical** for the last row. Show each number as it is spoken. End with the pointer beside the 2.00 at the right, a few pixels clear of the label. The outside numbers are about 15 pixels high at this capture size.

## 11 | 4:31–4:59 | Letter the sheet

Click **Text**, then **Text** again if the first tool is inactive (the red **Tx** button, about (56,53)). Use black and the default left alignment. Set Arial and the style and size below from the toolbar lists. Each point opens the text prompt. Type the lettering and press Enter. The size list scrolls. In the tested toolbar, five clicks on its down-scroll button brought 28 into view from the default size 12.

| Style and size | Insertion (absolute) | Text |
| --- | --- | --- |
| Bold 28 | `0,3` | `BOAT SHUTTLE` |
| Regular 20 | `0,2.6` | `TOP VIEW - INCHES` |
| Regular 20 | `0,-2.6` | `3/8 IN. OF WOOD EACH SIDE AT CENTER` |

## 12 | 4:59–5:27 | Save and reopen

1. With the whole drawing visible, set **Options → Drawing Init Size and Pos. → Set to Current Size and Position → OK**. The dialog should show about X `6.5`, Y `0.25`, Scale `1.684`. This may be a short insert before the save dialogue.
2. Choose **File → Save As**. Keep **Drawing File (*.dc)** and type `SHUTTLE.DC` into **File Name**, then click **Save As**. The initial **Save** item can be disabled on an unnamed sheet, so use **Save As**.
3. Choose **File → Close**, then **File → Open** and type `SHUTTLE.DC`. Maximize the inner window if it opens with its own title bar. On the last line of narration, leave the whole drawing visible with the mouse away from the text. Hold on the final layout for a beat.
4. Follow [setup](setup.md) after the take to make the DXF and verify the files. The [rehearsal](rehearsal/README.md) has copies for comparison.
