# Filming the clothesline apron

About five minutes, following cues 01–09 in [script.txt](script.txt). The time ranges are editing targets. Put each click or drag under its spoken phrase and hold only long enough to see the response. Coordinates are absolute on the 1024 × 768 hidden display. Start with a fresh program session in default inches, and **Paper** set to **US Letter**. Use [setup.md](setup.md) for launch and print capture.

## 01 · 0:00–0:28 · Welcome

Open on a short view of the finished apron sketch and bellows pocket in the main window. Shoot this insert at the end or in the dress rehearsal. Cut to the welcome screen for the spoken program name, platform and year. Click **Create Wild Things!** `(510,223)` after the introduction. The main screen starts on **Sun Hat** with **No Pocket**. Keep the mouse visible.

## 02 · 0:28–0:52 · Choose Apron

Click **Apron** under **Wraps** `(245,430)`. Finished Length becomes 35, Finished Width 20. Pause on the bib shape and the narrow strip in the upper right, then point at each. At lower right the blue sketch shows how the straps go on the finished apron. Its little rectangle is part of the generic sketch. The live pocket drafting window is the one immediately to its left.

## 03 · 0:52–1:27 · Fit the apron

Click the **Finished Length** arrow `(325,490)`. With the list open, press `Page Up`, `Up`, `Up`, `Enter` (xdotool names `Prior Up Up Return`). This goes from 35 through 28 to **26**. Click **Finished Width** arrow `(325,517)`, then `Up`, `Up`, `Enter` for **18**. The finished measurements are top of bib to hem and width across the hem. Get a close view of the 26 and 18 boxes at `152x257+220+357` with enough extra room below when the list is open. Cut back wide for the upper-right piece changing shape. The keyboard sequence assumes the default 35 and 20 and uses the open list. Check the final box values if you rehearse in the same session twice.

## 04 · 1:27–2:08 · Choose the pocket

1. Under **Pocket**, click **Patch** `(473,285)`. Open **Height** with `(539,496)` and use `Down` four times, then `Enter` for **6**. Open **Width** with `(539,517)` and use `Down` eight times, then `Enter` for **7**. Both controls step by half an inch. These counts start at 4 and 3.
2. Give the finished-size patch outline a moment on screen. It has rounded lower corners. Click **Bellows** `(473,330)` and hold on the redraw. It keeps the 6 and 7 values, draws square corners, and adds three vertical lines around the middle of the piece. Point to that extra fold. Leave **Flap** `(479,462)` unchecked. Frame `448x330+453+234` for the options, both values, and the pocket and apron sketch together. If filming the open dropdowns, include y=640.

## 05 · 2:08–2:38 · See the cut and seam lines

Click **Print** on the main menu `(166,103)`. In **Print Setup**, keep **Paper**, **US Letter** and **Portrait** and click **OK** `(596,518)`. In the print screen click the **POCKET** tab `(150,78)`. Point to the outer magenta cut line and its inner sewing line at the left side, then to the dark hem line across the top, approximately `(300,271)`. A close crop of `360x195+202+153` shows that area well. The outer and inner outlines are 3/8 inch apart. Return wide enough to show both red page borders and the vertical red dashed join.

## 06 · 2:38–3:19 · Print the pocket on one sheet

In the POCKET tab click the **Print Setup** icon `(468,45)`, choose **Landscape** `(638,466)`, then **OK** `(596,518)`. Stay on POCKET. The red join disappears and the scale control still shows **Full Scale** `(58,45)`. Point to it before clicking the **Print** icon `(514,45)`. The confirmation shows `Drawing: POCKET.las`, `Pages: 1`, `Page Area: 10.66 X 8.16`. Give the `Pages` line a close view and click **Yes** `(415,446)`. Collect `POCKET.PS` before printing the next tab.

## 07 · 3:19–4:25 · Fit the apron on nine sheets

1. Click **PATTERNS** `(55,78)` and keep **Piece Select** (the default) and **Full Scale**. The apron's initial arrangement is three columns by four rows on Letter Landscape. Click **Print** `(514,45)` to show **Pages: 12**, then **No** `(514,446)`. The apron and strip are both outlined and just the apron will turn red when selected.
2. Click inside the blue apron `(447,375)`, then click the **Rotate** icon `(231,45)`. The selected apron turns 90 degrees counterclockwise, bib to the left. Keep the print grid and toolbar in frame as the mouse moves.
3. Slowly drag the red apron from `(490,335)` to `(490,295)`. Release and click the gray area `(860,500)` to deselect, then click inside the strip `(550,633)`. Slowly drag the strip straight up from `(550,633)` to `(550,513)`. Release. The view refits to three columns by three rows. The strip remains below the apron with a white gap. Click the gray at `(90,515)` if any piece is still red. Keep the drag visible. For exact stepped mouse movements, see the commands below.
4. Click **Print** `(514,45)` again. Hold on **Pages: 9** and click **Yes** `(415,446)`. Collect `APRON.PS`. After the prompt, trace across the red grid with the pointer as the narrator describes matching the little black corner squares that the printer puts on the sheets. The squares are on the printout. The displayed red grid is the tiling preview.

```bash
export DISPLAY=:$DISP
# With the rotated apron selected
xdotool mousemove 490 335 mousedown 1
for y in 331 327 323 319 315 311 307 303 299 295; do
    xdotool mousemove 490 "$y"; sleep .07
done
xdotool mouseup 1
"$WORK/tools/ui.sh" click 860 500
"$WORK/tools/ui.sh" click 550 633
xdotool mousemove 550 633 mousedown 1
for y in 625 617 609 601 593 585 577 569 561 553 545 537 529 521 513; do
    xdotool mousemove 550 "$y"; sleep .08
done
xdotool mouseup 1
```

If the gesture misses, **Close** `(567,45)` then reopen Print from the main screen and go to PATTERNS. Paper orientation stays Landscape for the session. The pieces return to their original positions, and you can repeat from step 1. Once the outline starts moving, keep the pointer path smooth. A single jump often moves nothing.

## 08 · 4:25–4:50 · Keep the sizes

Click **STYLESHEET** `(248,78)`. Show the sketch and the records `Finished Length = 26`, `Finished Width = 18`, `Pocket Style = Bellows`, `Pocket Height = 6`, `Pocket Width = 7`, and `Seam Allowance = 0.375`. A crop like `435x340+303+289` keeps the illustrated apron and numbers together. Click **Print** `(514,45)`, then **Yes** `(415,446)` for the single style sheet. Collect `STYLE.PS`. Retain the print screen long enough to see what was just printed.

## 09 · 4:50–5:08 · See the finished pieces

Click **Close** `(567,45)` to return to the main screen. Frame the three right-hand drawing panes together (about `354x480+553+68`). Move the pointer from body and strip to the loose Bellows piece, then rest beside the finished apron sketch. End on the apron with the pocket drawing still visible. The pocket is sewn onto the apron at a comfortable hand height. Wild Things! drafts that piece separately and does not set its position on the apron.
