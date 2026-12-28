# Garment Designer 2.1 demo: everything there is, as a checklist

Marks:
- **tried**: used, and what happened is written here.
- **open**: seen (menu opened, dialog opened, list read), but not tried. Most items.
- **from help**: known only from the help file or the program file. Not seen on screen.

Exact wording as on screen. Pictures are in `~/work/garment-designer/shots/`. Help topic
numbers are those of `help-text/gdhelp-2.1.txt`. Each explore agent: put what you did and
what happened beside each item, with the picture, and change the mark.

## A. Screen, style and size bars (help 2-5) - stage 3

Pictures of this stage: `~/work/garment-designer/shots/s3-*.png` (screens) and
`.../s3/*.png` (contact sheets: one tile per choice, labelled, with the status-box text of each
piece under it; `SL` length of all the outline, `H` height, `W` width, all inches, for the piece
as drawn = half a front or back). All with Standard Misses 6 and a new drawing unless said.
How the lists were read: `tools/cb list` (help `how-to.md`); contents below are exact.

### Screen

- tried: title "Garment Designer Demo" (maximised drawing: "Garment Designer Demo - [Untitled1]"), drawing window "Untitled1", labels under the pieces "Front Left", "Left Sleeve", "Back Left" (also "Collar", "Waistband"); sloper green, pattern black; a short green line on the front marks the bust apex (help 42 says the sloper shows its position); construction lines (yoke, collar roll, casing) grey
- tried: style bars by category: Top/Dress = pink+yellow bar, periwinkle body bar (2 rows), green sleeve bar; Bottom = pink+yellow, lilac (2 rows); Top Plus Bottom = all of them (`s3-topbottom.png`). **Boxes come and go with the choices, and the bar closes up**: a row can lose a box and the others move left or up, the bar can shrink to one row. No box was ever seen greyed
- tried: each group box **remembers the style last chosen in it** (Neck Group V with Low, then Scoop, then V again: Low; same seen for Round)
- tried: the drawing is rescaled to fit after every change (Scale To Fit), so piece sizes on screen can't be compared between choices; the green sloper gives the scale
- tried: scroll bars do nothing in Scale To Fit; at 1/2 scale (Ctrl+2) the arrows and the vertical thumb scroll (`s3-half*.png`; redraw leaves fragments, perhaps Wine's)

### Category, Size Group, Size

- tried: **Category**: Top, Dress, Bottom, Top Plus Bottom
- tried: Top Plus Bottom: 'Warning 51:  The Top Plus Bottom category is intended as a limited use preview category only. You should normally work in the Top or Bottom category. See Appendix E.' OK, checkbox "Don't show this message again during this session.". Top and skirt are drawn on top of each other at their body positions (`s3-topbottom.png`); all Top and Skirt boxes are there with the same lists
- tried: **Size Group**: Standard Misses, Standard Petite, Standard Junior, Standard Men's, Tutorial (+ Custom while a custom sloper exists, group E)
- tried: **Size**: the demo has one size per standard group: Misses "6", Petite "18P", Junior "7", Men's "32"; Tutorial "Mary", "Amanda", "Candice", "Abby". Changing size changes no style list. All eight drawn: `s3/sizes.png` (Men's has a narrow, shallow-curved armhole; Amanda, Candice, Abby are Refined Fit and show it in the back waist/hip line and armholes)

### Top (periwinkle bar)

- tried: **Top Group**: Basic, Contoured, Princess, Empire, Vest
- tried: **Top Style**, Basic (`s3/topstyle-basic.png`), front W / H: Very Fitted 9-1/4 / 24-1/4, Fitted 9-1/2, Semi-Fitted 9-3/4, **Average** 10-3/8, Average-Yoke1 10-3/8 (straight yoke line across front and back, grey), Average-Yoke2 10-3/8 (pointed, curved yoke line), Oversized 11-1/8, Cardigan 10-5/8 (H 24-3/8), Oversized Cardigan 11-5/8, Jacket 11-3/8, A-Line 11-1/8 / 24-5/8 (sides slope out, curved hem). Very Fitted to Semi-Fitted also give a shallower sleeve cap and armhole. No front opening or overlap is drawn for Cardigan/Jacket: only more ease
- tried: Contoured: styles **Very Fitted, Fitted** (default Fitted): side seam shaped in at the waist and out to the hip (`s3/top-Contoured.png`); the two differ very little
- tried: Princess: styles "Shoulder-Fit Template" (default), "Shoulder-Fit Template with Second Dart", "Shoulder-Fit Peplum Template", "Armhole-Fit Template", "Armhole-Fit Template with Second Dart", "Armhole-Fit Peplum Template" (`s3/top-Princess.png`). Princess seams are drawn as long darts from the shoulder or the armhole to the hem, front and back; "Second Dart" adds a second waist dart nearer the side; "Peplum" is the shorter length. **No Darts box and no Combo box**
- tried: Empire: styles "Standard" (default), "Tapered", "Tapered Curved Waist" (`s3/top-Empire.png`): bodice cut off under the bust; Tapered = side seam slants in; Curved Waist = lower edge a shallow curve. No Combo box; Darts box stays
- tried: Vest: styles "Standard", "Tip 1" (pointed front hem) (`s3/top-Vest.png`). No sleeve is drawn, though **the green sleeve bar stays with all its boxes and lists** (`s3-vest.png`)
- tried: **Shoulder**: Sloped, Straight (Straight: the shoulder seam is level; sleeve wider, W 7-7/8 for 7-1/8; `s3/shoulder.png`)
- tried: **Neck Group**: Round, V, Boat, Scoop, Square, Tailored Collar. The second box is "Neck Style" (with Tailored Collar it is labelled "Tailored Collar")
  - Round (`s3/neckstyle-round.png`): Fitted (close round the neck of the sloper), High (slightly lower front), Flat (lower, wider), **Standard**, Wide, Wide Deep (front and back), Tab Front (a square notch down the centre front, for a placket)
  - V (`s3/neck-V.png`): High (default), High Curved, Medium, Medium Curved, Low, Low Curved. Curved = the V's edge bows. Back neck unchanged
  - Boat (`s3/neck-BSS.png`): Standard (straight across, front and back, H 23-3/4), Modified (shallow curve)
  - Scoop: Standard, Wide, Deep
  - Square: Standard, Deep, Angled (the side of the square slants)
  - Tailored Collar (`s3/neck-TailoredCollar.png`, `s3-tailored.png`): "Standard Notched 1", "Standard Notched 2". The front gets a wrap extension and lapel with grey roll and notch lines, and a separate "Collar" piece appears. **The Combo box goes**
- tried: **Darts** (`s3/darts.png`; front of the sleeve gets a little narrower with side darts): None; Side Trued (a horizontal bust dart from the side seam to the apex, legs drawn grey inside the outline, the side seam shaped to a point at its mouth: fold lines for a dart sewn into the piece); Side Cut-Out (same dart but its legs are black, part of the outline, SL 77-1/4 for 66-1/4: the wedge is cut out); Body (a diamond waist dart on front and back, grey); Body Plus Side Trued; Body Plus Side Cut-Out; Body Double (two narrower diamonds front and back); Body Double Plus Side Trued; Body Double Plus Side Cut-Out. Side darts are on the front only. A click on a dart selects the dart and the status box measures it

### Dress

- tried: **Dress Group**: Basic, Contoured, Princess. Neck, Shoulder, Darts and the sleeve bar have the same lists as for Top (`s3/dresses.png`)
- tried: Basic: Average (default), A-line (sides flare, hem W 13 for 10-3/8)
- tried: Contoured: only "Fitted"
- tried: Princess: "Shoulder Fit-Template" (default), "Shoulder Fit-Template with Second Dart", "Armhole Fit-Template", "Armhole Fit-Template with Second Dart" (note the different hyphen from the Top names; no Peplum). No Darts, no Combo box

## B. Sleeve bar (green; Top, Dress, Top Plus Bottom) - stage 3

- tried: **Sleeve Group**: Separate, Attached, Sleeveless
- tried: Separate: boxes Sleeve Style, Combo, Armhole, Sleeve Shape, Sleeve Length
- tried: **Sleeve Style** (`s3/slstyle.png`; sleeve H / W): Set-In Standard (22-3/4 / 7-1/8), Set-In Higher Cap (narrower sleeve, W 6-1/2), Set-In Lower Cap (wider, 7-3/4), Dolman (very deep armhole, sleeve flaring to the underarm, W 12-3/4), Drop Shoulder (shoulder seam carried out, straight-topped sleeve, no cap, H 19-1/2), Square (square-cut armhole, flat-topped sleeve)
  - Dolman: Armhole only "Standard", Sleeve Shape only "Slim"
  - Drop Shoulder: Sleeve Shape "Tapered", "Tapered Square Top", "Straight" (`s3/sleeves2.png`). Choosing Tapered Square Top gives (twice seen) 'Warning i:  Be sure to read the Recommendations in the Information And Recommendations Window. Consult Appendix E of your manual for further explanation and alternate pattern corrections.'
  - Square: Armhole "Standard", "Modified" (shallower cut-out, sleeve shorter, H 21-1/8)
  - the Set-In styles: Armhole "Standard", "Dressmaking-Simple-Fit Only"; Shape as below
- tried: **Combo** (`s3/combo.png`, `s3/combo-cross.png`): None; Saddle (a narrow strap of the sleeve runs up over the shoulder to the neck; the body's shoulder seam moves down; sleeve H 28-7/8); Saddle Yoke (a wider strap, and the body pieces are cut straight across below it); Raglan (straight diagonal seams from neck to underarm; the top of the body moves to the sleeve, H 29-1/2). Old lines stay in light grey
  - worked with: all three Set-In, Dolman (both Saddle and Raglan); Raglan also with Drop Shoulder
  - Saddle with Drop Shoulder or Square: 'Error 2:  The Sleeve Style you selected is not currently supported for use with Saddle styles. You may want to try one of the Set-In styles. Consult Appendix E of your manual for further explanation and alternate pattern corrections.' Raglan with Square: 'Error 8:  ... for use with Raglan. ...' (same words). Checkbox "Only show this message when error icon is clicked.". The box keeps the choice, the body is redrawn but **the sleeve disappears** until another style or Combo None is chosen
- tried: **Armhole**: Standard; Dressmaking-Simple-Fit Only (body armhole curves in at the upper part, as in dressmaking; sleeve cap barely changes). Chosen with the Refined-Fit sloper Amanda too: no message, small change (`s3/amanda-dm.png`)
- tried: **Sleeve Shape** (`s3/sleeves1.png`): Tapered (W at wrist narrow), Straight (same width down from the underarm), Flared (wide bell, curved hem, W 12-1/4), Semi-Flared (W 9-3/8)
- tried: **Sleeve Length**: Long (H 22-3/4), Medium (14-5/8, about elbow), Short (above elbow)
- tried: **Attached**: boxes Sleeve Style "Kimono 1", "Kimono 2" and Sleeve Length Long, Medium, Short only. Sleeve drawn in one with the body, no separate sleeve piece (front W 29-1/4 / 21-1/8 / 16-1/4). Kimono 2's underarm curve is a little rounder (`s3/slgroups.png`, `s3/sleeves2.png`)
- tried: **Sleeveless**: only the box Armhole, "Standard"; bar is one row; no sleeve (`s3-sleeveless.png`)
- tried: message icons: after a warning or error an icon (yellow triangle "i" or number, red disc with the number) appears at the bottom left, left of the "+", and pushes the status box right. **Clicking the icon shows the message again** (`s3-error-click.png`). It goes when the cause goes. With "Only show this message when ... icon is clicked" ticked, that message no longer pops up (only the icon); other messages still do (Error 2 ticked, Error 8 still popped up)

## C. Bottoms (lilac) - stage 3

Boxes: Subcategory; Skirt Group/Skirt Style or Pants Group/Pants Style; Waist Treatment; Waist
Darts or Waistband. Pieces: "Front Left", "Back Left" (+ "Waistband"). The sloper shows the whole
upper body above, the skirt hanging from the waist line.

- tried: **Subcategory**: Skirt, Pants
- tried: **Skirt Group**: Straight, A-Line, Wrap, Empire, Six-Gore, Slit (`s3/skirt-others.png`, `s3/skirt-groups.png`; front H / W)
  - Straight: "Standard" (23-1/8 / 9-3/4), "Dirndl" (wider, 11-5/8)
  - A-Line: "Standard" (sides flare, curved hem, 23-1/2 / 11-1/4)
  - Wrap: "Standard" (front gets a wide overlap past centre front)
  - Empire: "Standard", "Curved Waist" (skirt starts above the waist, H 25-7/8). **No Waist Treatment, no Waist Darts box**
  - Six-Gore: "Fitted" (default), "Fitted And Flared", "Gather-Waist Straight", "Gather-Waist Flared 1", "Gather-Waist Flared 2", "Gather-Waist Trumpet". One narrow gore is drawn for front and one for back. **No Waist Darts box.** Every change while it is chosen gives 'Warning 9:  This is a Six-Gore Skirt. Cut three front and three back pieces. Consult Appendix E of your manual for further explanation and alternate pattern corrections.' ("Only show this message when warning icon is clicked.")
  - Slit: "Straight Side Slit" (default), "Straight Back Slit", "Straight Front Slit": a straight skirt with a slit allowance added near the hem at that edge
- tried: **Waist Treatment** (`s3/skirt-waist.png`): No Treatment (shaped side, waist at the body's waist); Elastic (waist not shaped in as much, H 22-7/8; **the Waist Darts box goes**); Elastic With Casing (the same plus a casing added above with a grey fold line, H 24-1/8; no darts box); Waistband Template (adds a "Waistband" piece, a long strip drawn upright, and a second box labelled "Waistband")
- tried: **Waistband** (only with Waistband Template): Front Closure Women, Front Closure Men, Side Closure, Back Closure, No Closure. The strip has a dashed line at the overlap end: top for Women, bottom for Men, Side and Back; none for No Closure
- tried: **Waist Darts**: None, Single Trued, Single Cut-Out, Double Trued, Double Cut-Out: one or two wedge darts down from the waist, front and back (back longer). Trued: grey, waist line shaped over the dart; Cut-Out: black, part of the outline
- tried: **Pants Group**: Women's Template, Men's Template, Children's Template (`s3/pants.png`; with the Misses 6 sloper; front H: 36-1/4, 32, 38-1/8 for straight)
- tried: **Pants Style**: Women's: "Straight High Crotch", "Tapered High Crotch", "Bell-Bottom High Crotch", "Straight Low Crotch", "Tapered Low Crotch". Men's and Children's: the three High Crotch ones only. Front and back each with the crotch curve (back deeper, W 14-3/8 for 12-1/8). Waist Treatment and Waist Darts boxes as for skirts
- tried: **Options > Bottom Length...** (live for Bottom; Top/Dress Length is then grey): "Bottom Garment Length (Inches):", Cancel, OK. Field empty while the standard length is in use. 20 and 40 gave H 20-1/4 and 40-1/4 (measured length slightly more than typed); the value stays when going from Pants to Skirt; emptied + OK, or 0 + OK: back to standard (36-1/4). "abc": OK does nothing, no message, the dialog stays (twice; Esc cancels)
- open: what Waist Treatment / Waist Darts draw was looked at on the Straight skirt only (the boxes and lists are the same for A-Line, Wrap, Slit and pants)

## D. File, Edit, Window, Help menus (help 55-73) - pictures `d-*.png`

- tried: File menu: New (Ctrl+N), Open... (Ctrl+O), Close (Ctrl+W), Save (Ctrl+S, grey), Save As... (grey), Page Setup... (grey), Print... (Ctrl+P, grey), Exit (Alt+F4). No list of recent files (`d-file-menu.png`)
- tried: New makes "Untitled2" and so on
- tried: Open: types "Garment Designer Files (*.gds)" and "Garment Styler 1.0 Files (*.gst)". Copies of New Document Defaults opened both as `.gds` (drawing "ndd", dimensions on) and as `.gst` (drawing "old"; `d-open-gst.png`)
- tried: Open a sloper list renamed `.gds`: 'Sorry, the data in the document "sizes" has been damaged (unrecognized project tag).' (`d-open-sizes.png`). Open a plain text file: "Caution / OS Error Code: 9997" (`d-open-junk.png`)
- tried: Close: no question for a changed drawing; asks only about an unsaved or edited sloper (group E)
- tried: Exit, and Alt+F4, with an unsaved sloper: the same question as Close (`d-exit-unsaved.png`, `d-altf4-after.png`). No: the program ends and nothing is written. (Yes from Exit not tried)
- from help/program: File > Revert to Saved (in the menu resource as grey; not on screen)
- tried: Edit menu: Undo (Ctrl+Z), Cut (Ctrl+X), Copy (Ctrl+C), Paste (Ctrl+V); Undo All Movement Of Selected Points; Undo All Point Movement; label "Garment:" Rotate Right / Left 45 Degrees; label "Pixel-Per-Stitch:" Flip Horizontal, Flip Vertical, Rotate Right, Rotate Left; Edit New Document Defaults.... With no window only the last is live
- tried: Cut, Copy, Paste are always grey in the menu, also with a graphics window in front and a piece selected, so **no graphic goes to the clipboard**. The keys Ctrl+X / Ctrl+V do work inside dialog fields (`d-cut.png`, `d-paste.png`)
- tried: drag a point: the other side of the garment follows; 'Warning i: Be sure to read the Recommendations in the Information And Recommendations Window. Consult Appendix E of your manual for further explanation and alternate pattern corrections.' with "Only show this message when warning icon is clicked."; a warning triangle appears at bottom left
- tried: Undo after a drag, then the item reads "Redo Ctrl+Z" and puts the movement back
- tried: "Undo All Movement Of Selected Points" with front points selected restored the front only (the back kept its movement); Undo reverts that. "Undo All Point Movement" restores all; it is live even before anything has moved
- tried: Rotate 45 Degrees: nothing selected, all pieces turn (twice = 90, Left undoes); a selected piece, only that one (`d-rot-*.png`)
- tried: graphics window (Generate > Pattern Pixel-Per-Stitch Graphics): "Untitled2 Pattern Graphics"; follows the garment rotation; click boxes a piece (selected in the drawing too); Flip and Rotate (90) act on it. First change: 'Warning 101: You have changed the orientation of one or more pieces. Garment Designer users may need to adjust zero points. See Appendix E.' (`d-pps-*.png`)
- tried: Edit New Document Defaults...: window "Garment Designer Defaults", style bars, Cancel, Save; File, Edit, Sloper, Generate, Window menus grey meanwhile. **Save does nothing in the demo**: changed Neck Group to V and Show Dimensions on, Save: no file anywhere in the Wine prefix changed, new drawings still Round without dimensions, reopening the window shows Round (`d-ndd-reopen.png`). Tried twice
- tried: Window menu: Cascade, Tile, Arrange Icons, Close All (no list of windows). Cascade and Tile work; Close All closes all without asking when there is no unsaved sloper (with one: not tried). Arrange Icons: no visible effect in Wine, which shows no icon for a minimised drawing
- tried: Help menu: "About Garment Designer Demo...", "Garment Designer Demo Help" (`d-help-menu.png`)
- tried: About: "Garment Designer Demo 2.1.2 © 1995-2005, Susan Lazear, Cochenille Design Studio. The document 'ndd' was saved by Garment Designer 1.0.9." (the version stored in the file; a new drawing says 2.1.1; `d-about-ndd.png`, `d-about.png`)
- tried: Demo Help: window "Garment Designer Help" with Summary, Index, Back. It opens blank and Summary leaves it blank, but **Index lists the topics and they display**, with their pictures (`d-help-index.png`, `d-help-topic.png`: "Arm Length")
- from help: Show Clipboard (Macintosh only)

## E. Sloper menu, measurements, the data files (help 17-53, 74-80) - **makes files**, pictures `e-*.png`, `re-*.png`

### The menu

- tried: New Simple Fit..., New Refined Fit..., Edit... (Ctrl+E), Save..., Delete..., 'Discard Unsaved Sloper "NAME"'
- tried: with an unsaved sloper (yellow bar "Using Unsaved Sloper: NAME") New, Save, Delete are grey; Edit and Discard are live. Discard acts **at once, without asking**; the size goes back to Standard Misses 6
- tried: after editing a size that already exists the bar says "Using Edited Sloper: NAME" and the item is 'Discard Edited Sloper "NAME"' (`e-edited-menu.png`). OK in Edit with nothing changed changes nothing
- tried: Save... is grey in every state seen. Slopers are saved through Close or Exit

### Dialogs

- tried: Simple Fit, "Simple-Fit Measurements", "Sloper Name:" (new: "Untitled"), in order: Full Chest Circumference, Waist Circumference, Full Hip Circumference, Shoulder Width, Shoulder Seam Length, Shoulder Depth, Back-Waist Length, Waist to Full Hip Length, Arm Length, Armhole Depth, Upper Arm Circumference, Wrist Circumference; "Switch To Refined Fit", Cancel, OK
- tried: Refined Fit, "Refined-Fit Measurements": T before Chest, Waist, Hip with "F/B" boxes; optional (check box) High Hip Circumference (F/B), Upper Chest Width (F/B), High Shoulder to Bust (L/R), Bust Span, Waist to High Hip Length, Waist to Knee Length; "A" before Shoulder Width (F/B), Shoulder Seam Length (L/R), Shoulder Depth (L/R). Every field filled in and checked (`CustomSizes-refined-full` in testdata)
- tried: arithmetic: type F, B becomes total - F (circumferences) or 2 x average - F (averages); L and R likewise; typing B changes F; changing the total splits the difference equally (chest 36 to 38: 19/17 to 20/18)
- tried: an empty box that is shown gives the valid-number warning (`e-empty-optional.png`)
- tried: the check-box button and its texts. All boxes on: "Check boxes may be used to disable optional measurements." None on: "Check boxes may be used to enable optional measurements." After unticking one, button "Hide Unused Measurements", text "Check boxes may now be used to enable or disable optional measurements."; after pressing it, button "Show Unused Measurements", text "To enable or disable optional measurements, first click on Show Unused Measurements." (`e-uncheck-hh.png`, `e-hide-unused.png`). With the maker's SampleCustom (all boxes on) a button "Hide Check Boxes", which gives "To disable optional measurements, first click on Show Check Boxes." and "Show Check Boxes" (`e-hidecheckboxes.png`)
- tried: "Switch To Simple Fit" / "Switch To Refined Fit" keep the values; OK stores which fit is in use

### Values

- tried: empty field: "A valid number must be entered for each measurement shown." (cursor goes to the field). Empty name: "Item must not be blank."
- tried: rejected: "abc", "0", "-5", "36 1/2" (space), "4 15/16", "15,5" (comma), "23/1"
- tried: accepted: "36-1/2", "28-3/8", "38.3", "4-15/16", "16.0625", "8.33", "11.999", "1.325"; **1000 too** (no upper limit; the drawing is absurd, `e-ok1000.png`)
- tried: Inches (Fractional) shows whole sixteenths as fractions (16.0625 as 16-1/16), others as decimals (38.3, 1.325). Inches (Decimal): 36.5, 28.375. Centimeters shows inches x 2.54 unrounded (92.71, 72.0725, 97.282...; long numbers are cut off by the box; `e-cm.png`)
- tried: changing from decimal to fractional display: 'Warning 52: You have switched from a decimal to a fractional display mode. Note that Sloper decimal values previously entered that do not equal standard fractions will still be displayed in decimal form. See Appendix E.' with "Don't show this message again during this session."
- tried: name limit is the width of the box (it doesn't scroll): 36 mixed letters and digits, 73 "i" (with Wine's font; `e-longname.png`, `e-longname-i.png`)

### Saving, deleting

- tried: Close with an unsaved sloper: 'The Unsaved Sloper "Test R" has been saved with this document but has not been saved in your custom sloper list. If you do not save it in this way you will not be able to access it from other documents. Do you want to save the sloper now?' Yes, No ('The Edited Sloper ...' for an edited one). Yes: "Save Sloper As:" (name filled in), Cancel, OK. An existing name: 'Do you want to replace the existing sloper "Test R"?' OK, Cancel. Cancel returns to Save As; Cancel there leaves the drawing open and the file unchanged
- tried (**trap**): after editing a *standard* size, "Save Sloper As:" comes up **empty**, and OK saves a sloper with no name (a blank line under Custom; `e-std-saveas.png`, `CustomSizes-noname`). The sloper dialog itself refuses an empty name
- tried: Delete...: live with a custom size chosen; 'Are you sure you want to delete the sloper "SampleCustom"?' OK, Cancel. OK **writes the file at once**; the size goes back to Standard Misses 6 and, with no slopers left, "Custom" leaves the Size Group list (`e-delete-sample.png`, `e-sizegroup-after-delete.png`)

### The demo's sizes

- tried: Misses "6", Petite "18P", Junior "7", Men's "32", Tutorial "Mary", "Amanda", "Candice", "Abby". Edit on a standard size fills the name with e.g. "Standard Petite 18P", "Tutorial Mary"
- tried: values, in the Simple dialog's order. Misses 6: 34, 26, 36-1/2, 14-1/4, 4-5/8, 1-1/8, 15-1/4, 8-1/4, 22-3/4, 5, 10-1/8, 5-3/4. Petite 18P: 42, 34, 44-1/2, 15-1/2, 4-3/4, 1-1/2, 15-5/8, 8-1/2, 23-1/2, 6, 12, 6-1/2. Junior 7: 34-1/2, 26, 36, 13-1/2, 4-1/4, 1-1/4, 15-1/4, 8-1/4, 22-1/2, 5-1/8, 9-1/2, 5-3/8. Men's 32: 32, 26, 34, 15-1/2, 4-7/8, 1-1/4, 16, 8, 23-1/2, 6-1/4, 9-1/2, 6. Mary (Simple): 36, 28, 38-1/2, 14-3/4, 4-7/8, 1.325, 15-3/4, 10-3/4, 25-1/4, 5-1/2, 10-1/2, 6. Amanda, Candice, Abby are Refined (`e-meas-*.png`, `e-tut-*.png`)

### Files

- done: 15 `Custom Sizes` test files, each reopened after a restart: `../testdata/`
- done: the `GS000000` format: `format.md`, `tools/gdread.py`

## F. Working in the drawing: selection, moving, keys (help 7-14, 71, 154) - stage 3

Coordinates below: maximised new drawing, Misses 6, Top Basic Average. Pictures `shots/s3-f-*.png`,
`s3-u-*.png`, `s3-r*.png`, `s3-a*.png`, `s3/keys-*.png`.

### Selecting

- tried: **click inside a piece**: red outline, all its points as hollow squares and the curve handles as small circles; nothing is "selected" yet; status box = the piece's SL H W (`s3-f-points.png`). On the sleeve: only the half (left or right of the centre line) that was clicked (`s3-f-sleevepts.png`)
- tried: **click a line or curve**: it turns red with hollow end points (curves also show handles), and so does its twin on the other piece (symmetry). Status: SL = sum of **all** selected lines (side seam: "SL 30  H 15  W 20-3/4" = front 15 + back 15), H and W = the box round all of them measured on the garment (W 20-3/4 = from side seam to side seam), not on screen
- tried: **click a point**: solid red (and its twin); status "SL 0  H 0  W 20-3/4" (W = distance between the twins). A centre-front hem point shows an empty status box
- tried: **click away** (empty space): deselects, status empty
- tried: **drag a box** from empty space: dashed rectangle; points inside turn red as it grows, a line with both ends inside is selected, and so is its twin (`s3-f-boxing.png`)
- tried: **Shift+click** adds a line or point to the selection, Shift+click on a selected one takes it out (side seam, + hem = SL 50-7/8, + centre front = 96, - side seam = 65-7/8). Two neighbouring points selected = the line between them is selected
- tried (**trap**, help 14 says the same): in a piece shown whole (Adjacent), a box round **both** halves cancels out, because each twin is selected twice; box round one half selects both (`s3-a2.png`, `s3-a3.png`; done twice)

### Moving

- tried: **drag a point**: while dragging the new outline is brown, the old grey; on release it turns black. The twin on the back follows. Status shows the new figures
- tried: **drag a line**: both its ends move. Drag a selected group (boxed hem): all move together
- tried: **drag a curve handle** (circle): reshapes the curve; the back neck curve changed with the front (`s3-f-handle.png`)
- tried: **arrow keys nudge the selection by 1/16 inch** (8 x Right on the side seams: W 20-3/4 to 21-3/4 = 1/2 inch per side; Left takes it back; Down on the underarm point lowers it). Shift or Ctrl with an arrow: same step. A run of nudges is **one** step for Undo (6 presses with a pause: one Ctrl+Z took all back)
- tried: Delete, BackSpace: nothing (points can't be added or removed). Right click: nothing. Double click on a line: same as click (Delete and double click tried twice)
- tried: sleeve: dragging the wrist corner moves both sides mirrored; the body is not changed. Dragging the cap's top point up makes a peaked cap (warning i)
- tried: moving only the underarm point (by drag, and the side seam as a line) gives 'Error 12:  The two underarm points need to be treated as a unit. Moving one too far away from the other results in an improper sleeve cap. Please adjust the distance between these points to allow for the building of a proper sleeve cap.' with "Only show this message when error icon is clicked.". **The sleeve piece disappears** until it is put right (Undo brings it back). Two points: "underarm" and the bottom end of the armhole curve just inside it
- tried: many moves also give 'Warning i: Be sure to read the Recommendations...' (a shoulder, curve, one-sided or side-seam change; dragging the whole hem down did not)
- tried: **moves are kept when styles change**: a hem dragged down 2-3/8 stayed 2-3/8 lower after changing Top Style, Neck Group, Top Group (Contoured), Size (Petite 18P) and Category (Dress); the skirt (Category Bottom) was not affected, and back in Top it was still there. Only Undo All Point Movement (or a new drawing) takes it off (`s3-f-keep-*.png`)

### Undo

- tried: after a move Edit has Undo (Ctrl+Z), Undo All Movement Of Selected Points, Undo All Point Movement live; Cut, Copy, Paste stay grey
- tried: **one level only**: move A, move B, Ctrl+Z takes back B; Ctrl+Z again puts B back (the menu item reads Redo); A can't be undone that way
- tried: Undo All Point Movement restores everything, with nothing selected
- tried: Undo after a style change takes back the last point move and **leaves the new style** (help 65: menu changes can't be undone)
- tried: Rotate 45 Degrees is **not** undone by Ctrl+Z (use the other Rotate). Points can be selected and dragged on rotated pieces; the move is still there after rotating back (`s3-r1.png`..`s3-r5.png`)
- (Flip / Rotate of Pixel-Per-Stitch graphics and keys x, y, z: group D, stage 2)

### Symmetry from the drawing window

- tried: **S held while selecting** (box, or click on a line) selects only that side: "SL 10-3/8" for the hem instead of 20-3/4, "SL 15 ... W 0" for the side seam; then drag it (S need not be held any more) and only that piece changes. In the test setup about 1 try in 5 selected both all the same: check SL/W in the status box before dragging (`tools/sbox`)
- tried: **the green "+" button** left of the status box is the symmetry switch (help 92). One click: symmetry off (grey), Options > Enable Symmetry unticked, a click on the side seam selects only one; click again: on. **Double-click** opens "Symmetry" (Enable Symmetry; L/R Symmetry, F/B Symmetry, each with "Point Movements:" Mirrored / Give/Take)
- tried: the button's picture: a green "S" on a grey cross = both; horizontal bar only = L/R only (front side seam alone: SL 15); vertical bar only = F/B only (SL 30) (`s3-f-icon-*.png`)
- tried: warning/error icons appear to the left of the "+" (group B)

### Keys in the drawing window (help 155, 215)

Click in a piece first: the key acts on that piece. Each tried from a new drawing.

- tried: **a** adjacent (whole piece "Front" with centre line), **j** joined (no centre line; status SL then leaves the centre out), **i** independent ("Front Right" and "Front Left"; a sleeve becomes "Left Sleeve (Front)" and "(Back)"; same for the back: "Back Left", "Back Right")
- tried: **r** shows the right side instead of the left, **l** the left again
- tried: **h** hides the clicked piece (on a sleeve: the clicked half only, leaving "Left Sleeve (Back)"). With nothing clicked: nothing
- tried: **f** brought a hidden front back; **k** brought a hidden back back; **c** (with another piece clicked) brought back the hidden back, the piece that goes with it
- tried: **s** (help: separate): no visible change on an adjacent or joined front (open)
- tried: **i** with nothing clicked split only the sleeve in a new drawing; after other piece keys it split every piece (seen once): so click a piece first
- tried: **1** Project Options, **2** Garment Options, **3** Knit Options, **4** Yarn Data, **5** "... Full Yarn Calculations" window, **6** "... Full Piece Area", **7** Pattern Layout (after 'Warning 102'), **g** Pattern Graphics, **m** Information And Recommendations, **d** Dimensions/Counts Options
- tried (now tried with them in K: b, e, p all work): **b** (band graphics) nothing without bands; **e** (Edit Custom Additions) nothing without additions; **p** (Print Preview) nothing in Scale To Fit (its menu item is grey). Retried in H and K: all work
- tried: Ctrl+2, Ctrl+J change the scale (group K for the rest)
- from help: Ctrl+M "New Sloper" (help 117): wrong for 2.1, see group E

## G. Options menu (help 81-92) - stage 4, pictures `s4-g-*.png`

Menu order: Project..., Garment..., Knit..., | Top/Dress Length... Ctrl+L, Bottom Length..., Units/Gauge/Sett/Count >, Yarn Data..., User Header Fields..., User Info Fields..., | Enable Symmetry Ctrl+5, Symmetry Options... Ctrl+6 (`s4-g-menu.png`).

- tried: **Project...** "Project Options", buttons Cancel, OK. "Measurement Display Units:" Inches (Decimal), Inches (Fractional)*, Centimeters; "Menu Mode:" Sew, Knit, Universal*; "Margins Around Pieces:" None, Tight, Generous, Automatic* (`s4-g-project.png`)
  - Units change every dimension and the status box at once. Misses 6 front neck width: 2-7/8 (fractional), 2.91 (decimal, 2 places), 7.4 (cm, 1 place); status "SL 167.2  H 61.7  W 26.4" in cm (`s4-g-units-*.png`)
  - Switching from cm to fractional inches: "Warning 52:  You have switched from a decimal to a fractional display mode. Note that Sloper decimal values previously entered that do not equal standard fractions will still be displayed in decimal form. See Appendix E." with OK and "Don't show this message again during this session." (`s4-g-w52.png`)
- tried: **Top/Dress Length...** (Ctrl+L): "Top Garment Length (Inches):" or "(cm):", field empty until a length is set, Cancel/OK. Length is measured from the upper shoulder (neck) point to the hem: 60 cm gave H 60.0 and front 6.8 + 53.2. Front and back change; sleeve doesn't. "24-1/2" accepted (H 24-1/2). **0 puts the style's own length back** (H 24-1/4 for Basic Average, Misses 6). After a unit change the field shows the converted number unrounded (60 cm -> 23.622047244094...)
  - tried (limits, inches): 393 accepted, 394 and up: OK does nothing, no message (dialog stays; same for "abc" and "-5"). 10 accepted (hem 3/4 below the underarm). **Trap: 9, 6 or 5 (shorter than the armhole depth, 9-1/4 here): garment drawn broken and box "Error / An unexpected error has occurred.  Please contact Cochenille. ..." which returns on every redraw** (tried 3 times; `s4-g-len5-again.png`, `s4-g-len-lowerr.png`). Under Wine the box can open behind the main window (program seems frozen; minimise to find it)
- tried: **Menu Mode** (Project Options) changes which items are in the menus (`s4-mode-sew.png`, `s4-mode-knit.png`):
  - Sew: no Knit..., no Yarn Data; "Units >"; Additions: Add Facing, Add Extension, Add Hem, Global and Custom Seam Allowance (no bands); Generate: Pattern Pixel-Per-Stitch Graphics, Area, Pattern Layout, Project Summary, Sloper Measurement Chart, Information And Recommendations (no band graphics, shaping, yarn); Display: no Show Counts, "Dimensions Options..."
  - Knit: Knit..., "Gauge >", Yarn Data; Additions: Standard Bands, Add Band, Add Extension, Add Hem (no facing, no seam allowances); Generate has Shaping Instructions, Yarn Calculations, Band Pixel-Per-Stitch Graphics but **no Pattern Layout**; Display: Show Counts, "Dimensions/Counts Options..."
  - Universal: everything; "Units/Gauge/Sett/Count >"
- tried: **Garment...** "Garment Options" (`s4-g-garment.png`; before/after sheet `s4-g-gar-sheet.png`), Misses 6, Basic Average, inches:

  | setting | armhole (front) | side seam | front half width | sleeve cap height | underarm sleeve seam |
  |---|---|---|---|---|---|
  | Average / Average (default) | 8-1/4 | 15 | 10-3/8 | 6-5/8 | 16-1/8 |
  | Armhole Depth: Higher | 7-7/8 | 15-1/2 | 10-3/8 | 6 | 16-3/4 |
  | Armhole Depth: Lower | 8-3/4 | 14-1/2 | 10-3/8 | 6-7/8 | 15-7/8 |
  | Wearing Ease: Minimum | 8-1/4 | 15 | 10 | 6-1/4 | 16-1/2 |
  | Wearing Ease: Average+ | 8-1/4 | 15 | 10-7/8 | 7 | 15-3/4 |
  | Wearing Ease: Average++ | 8-1/4 | 15 | 11-1/4 | 7-1/4 | 15-1/2 |

  - "Square Neckline/Shoulder Angle" (on) and "Square Armhole/Side-Seam Angle" (on): off, the neck curve no longer meets the shoulder at a right angle; the difference is small (`s4-g-sq.png`). Armhole/side-seam box is grey with Drop Shoulder
  - "Set Sleeve to Match Shoulder Slope": grey with Set-In, live with Drop Shoulder. On: the flat top of the sleeve becomes peaked (1-1/8 rise) and the underarm seam shortens 19-1/2 to 18-3/8 (`s4-g-drop-sheet.png`)
  - "Use Average Front/Back Measurements": grey for standard sizes; live with a sloper whose front and back differ (Refined, chest F/B 19/15). On (Set-In sleeve): front and back pieces become the same width; green sloper lines stay as they are (`s4-g-avg-sheet.png`). Choosing Drop Shoulder with that sloper gives "Warning 3:  Due to custom body measurements or asymmetrical user point movements, certain front and back measurements are being averaged to draft the pattern for this style. See Appendix E." (box "Only show this message when warning icon is clicked."; icon "3" bottom left) - the box stays unticked
  - open: "Use Average Left/Right Measurements" stayed grey (would need unequal left/right shoulders; not tried)
- tried: **Knit...** "Knit Options (Shaping Instructions)" (`s4-g-knit.png`): Show Number of Active Stitches*, Show Needle Numbers (Machine), Shaping On Alternate Rows, Strict (grey until Alternate Rows), Show Key Points*, Include Help Text in Instructions* (* = on). Effects in Generate > Shaping Instructions (`s4-g-shaping-def.png`, `-all.png`, `-min.png`):
  - Stitches: the "# Stitches" column; Needle numbers: bracketed columns each side, heading "Shaping (Needle #)"; Key Points: "Top of Shoulder", "Bottom of Neck", "Bottom of Armhole"...; Help text: the "Shaping Instruction How To's for Pattern Pieces:" preamble; "Shaping:" line reads "Any Row" / "Alternate Rows" / "Alternate Rows (Strict)"
  - Front Left of the default top: 7617 stitches (Any Row), 7610 (Alternate Rows)
- tried: **Bottom Length...** (live only for Category Bottom; Top/Dress Length is grey then): "Bottom Garment Length (Inches):". 30 on the straight skirt: centre front 22-7/8 became 30 (`s4-g-botlen30.png`)
- tried: **Units/Gauge/Sett/Count >** submenu: Per Inch..., Per 10 cm..., 40/60..., 30/40..., 20/30... all grey; gauge fixed at 5 x 7 (`s4-g-units-menu.png`)
- tried: **Yarn Data...** "Yarn Data": Yarn Name, Needle Size, Tension, "[ ] Stitches = [ ] Yards", "[ ] Stitches = [ ] Ounces", Cancel, OK (in cm: "Meters" and "Grams"). Test wool, 8, 7, 100 = 5 yd, 200 = 1 oz: Generate > Yarn Calculations (key 5) shows per piece "Yarn: Test wool; 8; 7; 7610 stitches; 380-1/2 yd; 38 oz" (`s4-g-yarncalc.png`)
- tried: **User Header Fields...** "User Header Fields": "All filled-in items will appear in the Project Summary window.  Items that are checked will also appear in Shaping Instructions, Yarn Calculations, and Piece Area windows." Columns Labels, Text; rows Project (checked), Date "<auto date>", Memo, empty. **User Info Fields...** same, rows Material, Care, 2 empty, none checked. Confirmed: summary lists all filled fields, "<auto date>" becomes "Monday, December 28, 2026"; Yarn Calculations lists only the checked ones (`s4-g-summary.png`, `s4-g-yarn-hdr.png`). The printed paper pattern's labels show all filled fields, ticked or not (see K, Print Preview)
- tried: **Enable Symmetry** (Ctrl+5, on by default) and **Symmetry Options...** (Ctrl+6) "Symmetry": Enable Symmetry; L/R Symmetry and F/B Symmetry, each "Point Movements:" Mirrored* / Give/Take (grey if its box is off). Per drawing: a new drawing is back on Mirrored (`s4-g-sym.png`)
  - F/B Give/Take: front right-hand side seam dragged out: front half 10-3/8 to 12-1/4, back to 8-5/8 (also gave Error 12, underarm). Dragged in: front 9-1/8, back 11-5/8 (`s4-g-sym-fbgt.png`, `s4-r-fbgt.png`)
  - L/R Give/Take (F/B off), front made whole with key a, centre-front neck point dragged right: the two halves of the neck went from 2-7/8 + 2-7/8 to 4-3/4 + 1-1/8 and the centre front seam slants (`s4-g-sym-lr-after.png`)
  - The button by the status box is a green "S" on a grey cross (both), a horizontal bar (L/R only) or vertical bar (F/B only); it does not show Mirrored vs Give/Take. Ctrl+5 unticks Enable Symmetry and greys the button; again restores (`s4-g-ctrl5*.png`)

## H. Additions menu (help 93-105) - stage 4, pictures `s4-h-*.png`

Menu (Universal): Enabled Additions... | Standard Bands... Ctrl+D, Add Band... Ctrl+B | Add Facing... Ctrl+F, Add Extension... Ctrl+T, Add Hem... Ctrl+H | Global Seam Allowance... Ctrl+Y, Custom Seam Allowance... Ctrl+K | Edit Custom Additions... (key e) | Delete Selected Additions, Delete All Additions. Add Band, Facing, Extension, Hem, Custom Seam Allowance and Delete Selected are live only with a line selected; Edit and Delete All only when something was added. **Additions never change the dimension numbers.** Colours: black = sewn/finished edge, blue = band and facing, dotted = the old edge under an extension or hem, purple = seam allowance.

- tried: **Enabled Additions...** "Enabled Additions": Bands, Facings, Extensions, Hems, Seam Allowances, all ticked; Cancel, OK. Unticking Bands hid them; ticking brought them back (`s4-h-enabled.png`, `-bands-off.png`)
- tried: **Standard Bands...** "Band Widths": Neck Band, Hip Band, Center Front Band, Armhole Band, Wrist Band, all 0. With 1, 2-1/2, 1, 1, 2-1/2: blue outer edge at the old line, black line inside it (the piece backed off by the band); armhole band is drawn even with a sleeve; the centre front band straddles the centre line (dotted), so half sticks out (`s4-h-bands.png`)
  - **trap:** after switching to Sew mode the bands stay on the drawing, but Standard Bands is no longer in the menu (`s4-h-bands-sew.png`)
- tried: **Add Band...** "Enter Information for New Band:" Name "Band 1", Width 1. On the neckline, "Yoke A" 2 then a second "Band 1" 1: **bands stack** inwards (`s4-h-band2.png`). Width checks: "abc" -> "Item must be a number."; "-1" and "0" -> "Item must not be zero or negative."; **no upper limit** (100 draws a huge quarter circle, `s4-h-band100.png`)
- tried: **Add Facing...** "Enter Information for New Facing:" Name "Facing 1", Width 2-1/4. Neckline: blue line 2-1/4 inside, front and back. Shift+click neckline, shoulder, armhole, then Add Facing: one-piece facing (`s4-h-facing.png`, `-facing3.png`). Facing follows later style changes (Neck Group to V, `s4-h-keep.png`)
- tried: **Add Extension...** Name "Extension 1", Width 1. Click the centre front line: **trap: front/back symmetry selects centre back too, and both get the extension** (`s4-h-ext.png`). For the front only, first untick F/B Symmetry (Ctrl+6): then only the front (`s4-h-ext-cfonly.png`)
- tried: **Add Hem...** Name "Hem 1", Width 2-1/2. Lower edge selected: front and back get the hem, old hem dotted (`s4-h-hem.png`)
- tried: **Global Seam Allowance...** "Global Seam Allowance Width:" 1/2, nothing needs selecting: purple line round every piece, **including centre front, centre back and the sleeve's centre line** (`s4-h-gsa.png`)
- tried: **Custom Seam Allowance...** "Custom Seam Allowance Width:" 1/2 (no name field, though help says there is one). 1-1/2 on the side seam: widened on front and back (`s4-h-csa.png`). **0 on a line removes the allowance from that line only** (did it on centre front/back: how to leave a fold edge without allowance; `s4-h-csa0.png`)
- tried: **Edit Custom Additions...** "Custom Addition Widths ... Setting a width of zero will cause the addition to be deleted when you click OK." Columns Type, Name, Width; only the width can be edited. Lists bands, facings, extensions, hems, **not seam allowances**. Hem 2-1/2 to 1 and Facing to 0: hem narrowed, facing gone (`s4-h-edit.png`, `-edited.png`)
- tried: **Delete Selected Additions**: on the side seam with a custom allowance, the custom width went and the global 1/2 came back (`s4-h-delside.png`). On the centre front it removed the extension; **the global allowance on that line stayed** however often repeated (use Custom Seam Allowance 0)
- tried: **Delete All Additions**: everything gone at once, no question (`s4-h-delall.png`)
- open: additions on the sleeve's own lines (wrist hem etc.) not tried separately; Global Seam Allowance 0 as a way to remove all allowances not tried

## I. Extras menu (2.1 only; help 187-200) - pictures `m-extras*.png`, `sm-*.png`, `ex-*.png`

Stage 5. Pictures `s5-*.png` (screens), sheets in `~/work/garment-designer/s5/*.png`.

- tried: "Collars:" None*, Joined At Back, Joined At Front. Adds a "Collar" piece at the right, and the boxes **Collar Group:** and **Collar Style:** (for hoods **Hood Style:**). All groups/styles, each looked at (`s5/collars-back.png`):
  - Stand: Band 1, Band 2, Mandarin 1, Mandarin 2, Mandarin 3
  - Full-Roll: Convertible, Shirt Collar 1-Piece, Shirt Collar 2-Piece (two pieces, "Collar" and "Collar Stand", `s5-collar-2piece-dim.png`), Wing, Roll-Over
  - Partial-Roll: Standard Round 1, Standard Round 2, Standard Round 3, Standard Round 4, Standard Square 1, Standard Square 1 with Curve, Square Front to Round Back, Sailor 1, Sailor 2
  - Flat: the same nine names as Partial-Roll
  - Hood: Simple Straight, Contoured 1, Contoured 2
  - **Joined At Front** flips the piece (`s5-collar-flatfront.png`). Each style tried: all Stand, Partial-Roll and Flat styles take it, and Roll-Over; **Convertible, both Shirt Collars, Wing and all hoods don't**: clicking it does nothing, and choosing such a style while on Front silently goes back to Joined At Back
  - The collar is edited like any piece: dragged a corner of the 2-Piece collar, both halves moved, status SL/H/W and Show Dimensions follow (`s5-collar-drag.png`). **None** hides it; choosing Back again brings it back **with the edit** (`s5-collar-again.png`)
- tried: **Cuffs** (click again to remove, `s5-cuff-off.png`). Adds "Left Cuff" and **Cuff Group:** Tailored Wrist Cuff / Barrel Cuff (`s5/cuffs.png`)
  - **Tailored Wrist Cuff:** Basic Shirt 1, Basic Shirt 2, Bishop Cuff. The Sleeve Length box goes, the sleeve is shortened and gets slit (black) and pleat (grey) marks. Misses 6 Bishop: cuff 7-5/8 x 4 with fold line (`s5-cuff-dim.png`)
  - **Barrel Cuff:** Narrow, Medium, Wide: a plain strip; Sleeve Length stays
- tried: **"Pockets:"** submenus Top/Dress Chest (Front Left, Front Right, Front Unique), Top/Dress Hip, Top/Dress Hem, Bottom Hip, Bottom Thigh (these four: the same three, then Back Left, Back Right, Back Unique; `s5-pk-hipsub.png`, `s5-bh-sub.png`). Top/Dress ones are grey in Bottom and the other way round (Collars, Cuffs stay live in Bottom). The items are ticked toggles. A pocket is a yellow shape with "+" on the body piece
  - Boxes: "Chest Pocket Group:" (chest), "Hip Pocket Group F:" / "B:", "Hem Pocket Group F:", "Thigh Pocket Group F:"; "Style:"; with a flap also "Flap Style:". **Unique** ticks Left and Right too and gives two lines, "... Group L:" and "... Group R:"; with Left+Right only there is one line for both, and the right pocket is seen only if the right piece is shown (`s5-pk-unique.png`, `-right.png`)
  - Groups: Outer, Inner, Outer With Flap, Inner With Flap, Flap Only; **Bottom Hip also Specialty**. Same lists at every place (chest, hip, hem swept one by one: `s5/pk-chest.png`, `pk-hip.png`, `pk-hem.png`)
  - Outer style: Square, Rounded Square, Chevron, Rectangular, Angled In, Angled Out, Rounded 1, Rounded 2
  - Inner style: Square, Rounded Square, Rectangular (drawn with a V notch in the lower edge at chest/hip), Angled In, Angled Out, Rounded 1
  - Flap Style (and the only box of Flap Only): Rectangular, Rectangular Narrow, Chevron, Chevron with Curve, Angled In, Angled Out
  - Specialty: Angled Trouser-Style, Curved Skirt-Style, Jean Style, Inseam 1, Inseam 2: pocket bag shapes at the side seam (`s5/pk-bhip.png`)
  - tried **Move**: drag a box round the pocket (starting inside the body piece is fine), then drag one of its lines: whole pocket moves (`s5-pk-moved.png`). **Resize/reshape**: drag a point (`s5-pk-resize.png`). Click inside it: its points show, status "SL 15-1/8 H 4 W 4". The body piece does not stop it going over the edge. Group/style choice and edited shape are remembered when the pocket is deleted and added again
- tried: **Separate Pattern Pieces** (Ctrl+/, toggle; live once there is a pocket): adds a piece labelled "Chest Pocket (Left)", "Top Hip Pocket (B. Left)", for Jean Style "Bottom Hip Pocket (F. Left)" and "Bottom Hip Pocket Facing (F. Left)"; the pocket stays on the body as placement mark (`s5-pk-sep.png`, `-back.png`, `-jean-sep.png`). Show Dimensions: chest pocket 4 x 4, hip 5-1/2 x 5-1/2 (Misses 6). It stays on for pockets added later
- tried: **Delete All Pockets**: all pockets gone at once, no question
- tried: **"Edging:"** Top/Dress > Neckline, Hem, Sleeve Hem (`s5-edge-sub.png`); Bottom Hem (Bottom only). Toggles. Adds strips of their own, never drawn on the body:
  - Neckline: "Neck Edging (Front)", "(Back)"; Hem: "Top Hem Edging (Front)", "(Back)"; Sleeve Hem: "Left Sleeve Edging"; Bottom Hem: "Bottom Hem Edging (Front)", "(Back)" (`s5-edge-neck.png`, `-sleeve.png`, `-bottom.png`)
  - Boxes: "Neck Edging Attach:" / "Hem Edging Attach:" 1:1, 1.5:1, 2:1, 2.5:1, 3:1; "... Edging Flare:" the same five; "Seamed At:" Center, Side (**not for Sleeve Hem**); "Width:" 1/2 inch (1.27 cm), 1 inch (2.54 cm), 2 inch (5.08 cm) (default), 3 inch (7.62 cm), 4 inch (10.16 cm), 5 inch (12.70 cm), 6 inch (15.24 cm)
  - Attach makes the strip longer; Flare bends it into a circle (`s5-edge-attach.png`, `-flare.png`). At 3:1 / 3:1 a red **"Requires 3"** / "Requires 2" stands over the piece name (number to cut and join); Seamed At Center gives one piece "Neck Edging (Left)", "Requires 4" (`s5-edge-center.png`)
- tried: **Delete All Edgings**: all gone, no question
- tried: **"Shapes:"** Shape 1, Shape 2, Shape 3 (toggles; pieces "Shape 1"...). Boxes "Shape N Group:" and "Shape N:" in a pink bar. All looked at (`s5/shapes.png`):
  - Roundish: Circle-Small, Circle-Medium, Circle-Large, Oval-Small, Oval-Medium, Oval-Large
  - Squarish: Square-Small, Square-Medium, Square-Large, Rounded Square-Small, Rounded Square-Medium, Rounded Square-Large
  - Triangular: Right-Angle-Small, -Medium, -Large, Equilateral-Small, -Medium, -Large, Curved-Small, -Medium, -Large
  - Show Dimensions: Circle-Large 10-3/4 across, Square-Small 2-1/4, Right-Angle-Small 4-1/2 wide x 2-1/4 (`s5-shapes-dim.png`)
- tried: **Delete All Shapes**, **Delete All Extras** (collar, cuffs, pocket, shape at once): no question (`s5-manyextras.png`, `s5-delall.png`)
- tried: **Enable Extras** (Ctrl+'): unticking hides every extra piece and its boxes; again shows them as they were (`s5-extras-hidden.png`, `-shown.png`)
- tried: dragging a point of a shape works like any piece (circle pulled into an oval, both sides move; `s5-sh-drag.png`). Edging strips not dragged

## J. Generate menu (help 136-145, 221-228) - stage 5, pictures `s5-*.png`, `d-pps.png`, `g-*.png`

Stage 5 test garment: Misses 6 top, V neck, Short sleeve, bands neck 1 / hip 2 / wrist 1, Project
"Test pullover", yarn "Test wool" 8 / 6 / 1000 st = 100 yd = 2 oz. Pictures of every window:
`../testdata/screen/pullover-*.png`.

Menu (Universal): Pattern Pixel-Per-Stitch Graphics, Band Pixel-Per-Stitch Graphics | Shaping
Instructions (Ctrl+I), Yarn Calculations, Area, Pattern Layout | Project Summary, Sloper
Measurement Chart (Ctrl+M), Information And Recommendations. **Sew mode** has no Band graphics,
Shaping or Yarn (`s5-gen-sew.png`); its Area report has no gauge/shaping lines (`s5-area-sew.png`).
Report windows are child windows titled "<drawing> <report>"; Ctrl+W closes them.

- tried: **Pattern Pixel-Per-Stitch Graphics** (also key **g**): "<name> Pattern Graphics", one pixel per stitch and row, purple pieces labelled "Front Left", "L. Sleeve", "Back Left" (bands left off). Click boxes a piece; x, y, z or the Edit items flip / rotate it; a 90 degree turn redraws at the gauge for the new direction (front 52 x 154 becomes about 110 x 72; `s5-pps-z.png`). 'Warning 101:  You have changed the orientation of one or more pieces. Garment Designer users may need to adjust zero points. See Appendix E.' + "Don't show this message again during this session." The orientation is **kept in the drawing**: a sleeve turned in Pattern Layout was still turned in a new graphics window (`s5-gkey.png`)
- tried: **Band Pixel-Per-Stitch Graphics** (grey without bands; key b): "<name> Band Graphics", blue bars "Neck Band", "Hip Band", "Wrist Band (L)" (`s5-bandgfx.png`). Flipping/rotating bands not tried (help and the Shaping text say click and press z)
- tried: **Shaping Instructions**: "<name> Full Shaping Instructions". Order: "Shaping Instruction How To's for Pattern Pieces:" (4 numbered steps: Read from bottom up; Cast-on; follow + and -; bind off); for each piece a header (Project, Size "Standard Misses 6 (Simple Fit)", Top, Armhole/Sleeve, Garment Options, Optional Square Angles; Part, Length, Area, Yarn "Test wool; 8; 6; 6410 stitches; 641 yd; 12-7/8 oz", Horizontal Gauge 5, Vertical Gauge 7, Shaping "Any Row") and a chart "Inches | Row # | -- Shaping -- (two columns, shaded) | # Stitches" with labels such as "Top of Shoulder", "Bottom of Neck", "Bottom of Armhole", "Top of Cap", "Bottom of Cap", "Bottom Side, Bottom Center" (cast-on "+52"); pieces in order Front Left, Left Sleeve, Back Left; then "Tips:" "1. Setting and Using the '0' points"; then "Shaping Instruction How To's for Bands:" and a two-line chart per band (Neck Band +73 sts, 7 rows; Hip Band +104, 14 rows; Wrist Band (L) +67, 7 rows), with Length and Width (`pullover-shaping.png`)
  - with a piece boxed in the graphics window it covers **only that piece**: "<name> Front Left Shaping Instructions"; with the front turned 90 the chart is sideways, starting "0 0 -65 ... Bottom of Neck, Bottom Center" at the top line (`s5-shap-side0.png`; rest of that chart not read)
  - zero point's effect on the chart, and Options > Knit settings' effect: not tried
- tried: **Yarn Calculations**: "<name> Full Yarn Calculations": the same header block for each piece and band (no charts). Front Left 6410 st / 641 yd / 12-7/8 oz, Left Sleeve 2839 / 283-7/8 / 5-5/8, Back Left 6905 / 690-1/2 / 13-3/4, Neck Band 511 / 51-1/8 / 1, Hip Band 1456 / 145-5/8 / 2-7/8, Wrist Band (L) 469 / 46-7/8 / 1. No total is given. Without Yarn Data: not looked at
- tried: **Area**: "<name> Full Piece Area": the same blocks without the Yarn line (Area e.g. "1-1/4 sq ft", "5/8 sq ft", "1-3/8 sq ft")
- tried: **Pattern Layout**: 'Warning 102:  You have not specified a Seam Allowance width. See Appendix E.' (same tick box), then "<name> Pattern Layout": purple pieces on a light blue rectangle (the fabric), under it "Dimensions:  Width 1-1/8 yd (37-7/8 in), Length 5/8 yd (22-1/4 in)." Drag a piece to move it; click then y flips it, z turns it (Edit's Pixel-Per-Stitch items are live); the rectangle and the figures follow (sleeve turned: "Width 1 yd (32-5/8 in), Length 3/4 yd (25-3/8 in)."; `s5-layout*.png`). No fabric width setting. Layout with a seam allowance on, and whether positions are kept after closing: not tried
- tried: **Project Summary**: "<name> Summary": Project, Date ("Monday, December 28, 2026"), Size, Category, Top Group, Top Style, Shoulder, Neck Group, Neck Style, Darts, Sleeve Group, Sleeve Style, Combo, Armhole, Sleeve Shape, Sleeve Length, Armhole Depth, Wearing Ease, Optional Square Angles, Yarn Name, Needle Size, Tension, Horizontal Gauge, Vertical Gauge, Shaping
- tried: **Sloper Measurement Chart**: "Standard Misses 6 Sloper": 'Measurements in Inches for Sloper "Standard Misses 6" (Simple Fit)', Full Chest Circumference 34, Waist Circumference 26, Full Hip Circumference 36-1/2, Shoulder Width 14-1/4, Shoulder Seam Length 4-5/8, Shoulder Depth 1-1/8, Back-Waist Length 15-1/4, Waist to Full Hip Length 8-1/4, Arm Length 22-3/4, Armhole Depth 5, Upper Arm Circumference 10-1/8, Wrist Circumference 5-3/4
- tried: **Information And Recommendations**: "<name> Information And Recommendations": "Sleeve cap and armhole seams:" (Left (F), Left (B): Cap Seam Length, Armhole Seam Length, Ease-In Amount); "Seams where body pieces connect front-to-back:" (shoulder, side); "... at center:"; "Seams where sleeve pieces connect:" (underarm); "Angles where body pieces connect front-to-back:" (e.g. "bottom of shoulder: 206 (103 front + 103 back)"); "... at center:"; "Angles where sleeve pieces connect:" (top of cap, bottom of cap, underarm at bottom)
  - **Red flags** (tried: symmetry off, front hem dragged up): at the top "Points have been moved from their normal positions for this style on the front. / Select the Highlight Moved Points command from the Display menu to make these points visible."; the line "side: 13-1/4 front 15 back 1-3/4 ease-in" in red; under it "Recommendations." "Red lines above indicate pairs of seams to be joined that differ significantly in their length due to user point movements.  It will be necessary to ease one seam into the other, or adjust the pattern to reduce the difference between the two seams. See Appendix E of your manual for more information." (`s5-info-red.png`)
- tried: **getting things out**: none. Cut/Copy/Paste, Save, Save As, Page Setup, Print grey with report, graphics and layout windows in front; dragging over report text selects nothing; right click nothing; Ctrl+A/Ctrl+C leave the clipboard empty (also with a graphics piece boxed; `notes/tools/clip.c` lists the formats). Help 137/140/221-228 (Copy to the clipboard, text file, export to Stitch Painter) describe the full program: **from help**
- note for driving: report windows ignore the mouse wheel and PageDown; click in the scroll bar's track, and Wine doesn't repaint until the window is maximised/restored again (buttons at the top right). The same repaint trouble is Wine's, not the program's

## K. Display menu (help 146-162) - stage 4, pictures `s4-k-*.png`

Menu: Grid Settings..., | Show Grid Ctrl+G, Show Pagination, Print Preview, | Show Dimensions Ctrl+U, Show Counts Ctrl+R, Dimensions/Counts Options..., | Pieces... Ctrl+A, | Show Sloper Ctrl+8, Show Pattern Ctrl+9, Show Both Ctrl+0, | Scale To Fit Ctrl+J, Scale To >, | Final Pattern Ctrl+7, Highlight Moved Points (`s4-k-menu.png`). Sew mode: no Show Counts, "Dimensions Options...".

- tried: **Grid Settings...** "Grid Spacing (Inches):" Horizontal 1, Vertical 1 ("(cm)": 2.54, 2.54). Horizontal = distance between upright lines, Vertical = between level lines (2 and 0.5 checked, `s4-k-grid2.png`). **Trap: 0 is accepted and the pattern pieces vanish** (only grid lines left); enter 1 again (done twice, `s4-k-grid0.png`, `-grid0b.png`)
- tried: **Show Grid**: graph paper behind the pieces (`s4-k-grid1.png`)
- tried: **Scale To Fit** (default) and **Scale To >** Actual Size (Ctrl+1), 1/2 (Ctrl+2), 1/3 (Ctrl+3), 1/4 (Ctrl+4), 1/6, 1/8, 1/10, 2X, 3X, 4X Scale. Fixed scales show a white sheet with grey beyond, scroll bars move about (Wine smears on dragging the bar; a zoom change repaints) (`s4-k-scale4.png`)
- tried: **Show Pagination** (grey in Scale To Fit): dotted page borders with numbers in the top left corner; pages count **down each column**, then the next column (`s4-k-pag4.png`)
- tried: **Print Preview** (grey in Scale To Fit; key p toggles it in a fixed scale): the whole sheet reduced, with page borders; Show Pagination is then ticked and grey (`s4-k-preview4.png`, `s4-k-pv-sheet.png`). Misses 6 default top, Letter portrait (pretend printer): full size 18 pages (6 columns of 3, `s4-k-pv-1-1-end.png`), 1/2 6 pages, 1/4 3; 2X has 6 pages per column. Smaller than 1/4 still shows 3 page columns. (Numbers depend on the printer's paper.)
  - **Paper pattern labels**: each piece carries "Garment Designer Demo", then filled header fields (Project, Date, Memo...), Size, Part, Length, then filled user info fields. **All filled fields print there, ticked or not** (checked twice, `s4-k-label-z.png`, `s4-r-label-z.png`), unlike the report windows
- tried: **Margins Around Pieces** (Project Options) in preview at 1/4: None and Tight make a slightly narrower sheet than Generous and Automatic; the last two looked the same (`s4-k-marg-sheet.png`)
- tried: **Show Dimensions** (Ctrl+U): default Point-To-Point, blue lines and numbers
- tried: **Show Counts** (Ctrl+R): default Cumulative, stitch numbers across (gauge 5 per inch) and row numbers up (7 per inch), 0 at centre and hem; positive teal, negative orange (`s4-k-counts.png`)
- tried: **Dimensions/Counts Options...** "Dimensions/Counts Options": Show Dimensions / Show Counts, each Point-To-Point, Cumulative, and "Without Bands:" Point-To-Point, Cumulative; Detailed Dimensions/Counts. Sub-boxes grey until the Show box is ticked. Initial ticks: dimensions Point-To-Point; counts "Without Bands: Cumulative"
  - Cumulative dimensions: running totals from zero; positive blue, negative crimson (`s4-k-dim-cum.png`). Point-To-Point counts read "stitches (inches)", e.g. "52 (10-3/8)" (`s4-k-both-ptp.png`)
  - Without Bands: a second set of lines ending at the band's inner edge (hip band 2: side 15 and 13, `s4-k-wob.png`)
  - Detailed: adds the flat top of the sleeve cap (3/4 + 3/4) (`s4-k-dim-detail.png`)
  - **Zero point** (help 153): click a cumulative number; it becomes 0 and the others count from it, front and back together, counts and dimensions alike (clicked the underarm row count 105: hem reads 105 in the negative colour; `s4-k-zero-set.png`)
  - **Quick measuring** (help 154): pointing at a number boxes it and marks the two ends on the garment; clicking a point-to-point number selects that line (status "SL 15 H 15 W 0"; `s4-k-qm-hover.png`, `-click.png`)
- tried: **Pieces...** (Ctrl+A) "Garment Pieces": Front (Left, Right), Back (Left, Right), Left Sleeve (Front, Back), Right Sleeve (Front, Back), each with Independent / Adjacent / Joined (live when both halves are ticked). Default: Front Left, Back Left, Left Sleeve Front+Back Adjacent. All ticked: bodies Joined, sleeves Adjacent (`s4-k-pieces-all-dlg.png`, sheet `s4-k-pc-sheet.png`): Independent = separate halves labelled "Front Right", "Front Left", "Left Sleeve (Front)"...; Adjacent = halves touching with a black centre line; Joined = one piece, no centre line. Unticking everything is accepted: blank window
- tried: **Show Sloper / Show Pattern / Show Both** (Ctrl+8/9/0): green body lines only / black pattern only / both (`s4-k-show-sheet.png`)
- tried: **Final Pattern** (Ctrl+7): pieces filled yellow with black notch dots at matching points (`s4-k-show-sheet.png`)
- tried: **Highlight Moved Points**: green circle round each moved point, on front and back (`s4-k-highlight.png`)
- tried: keys p (preview, fixed scale only), e (Edit Custom Additions, once there are additions), b (Band Graphics window, once there is a band; `s4-k-bandgfx.png`)

## The 2002 demo (1.1b2), where it differs

Seen: it starts with dimensions shown; no Extras menu; File menu grey the same way; About says
"Garment Designer 1.1b2 © 1995-2002, Susan Lazear, Cochenille Design Studio". From the program
file: no Rotate 45 Degrees; "Enabled Additions..." sits lower in Additions; "Garment Area" and
"Garment Pieces..." wording. `diff` of the two `exe-resources` files shows it all.

## Suggested explore stages

Four, in this order. Test drawings: **the demo can't save drawings**, so the only files of ours
are `Custom Sizes` (in `../testdata/`). Everything else is pictures.

1. (**done**) **E + D, and the file format.** Sloper dialogs, test `Custom Sizes` pairs with a README and
   reopened pictures, opening files, New Document Defaults, then break the `GS000000`
   encryption from the program and write the reader. The biggest of the four.
2. (**done**) **A, B, C** (all the style lists and what each does) **+ F** (selecting and moving).
3. (**done**) **G, H, K** (options, additions, display).
4. (**done**, stage 5) **I, J** (Extras and Generate, including what can be copied out).

## Stage 6: checks made while writing the guide (pictures `w-*.png` in `~/work/garment-designer/shots/`)

These replace anything above that they contradict.

- **No drawing open:** all ten menus stay; nearly every item is grey (New, Open, Exit, Edit New Document Defaults live;
  some Extras items look live) (`w-nowin-menus.png`). The File menu has no "Revert to Saved". Help: "About Garment
  Designer Demo...", "Garment Designer Demo Help".
- **S held** (side seam): plain click with S, 3 of 6 took one side; with simulated key auto-repeat (as a real
  keyboard sends) 6 of 8; a box with S 1 of 3. It works but not every time (`w-sb.png`, `w-sbr.png`).
- **Undo All Movement Of Selected Points** with the hem (both pieces) selected restored both.
- **Box round the centre front** selects the centre back too, so Add Extension goes on both (the help's advice that
  drag-selecting avoids this is wrong) (`w-ext.png`).
- **Additions on the sleeve:** Add Hem on the wrist line works (old line grey, sides flare out to fold). Add Hem's
  default width is 2-1/2, Global Seam Allowance's 1/2. **Global Seam Allowance 0 removes all allowances** (`w-sl.png`).
- **Zero point changes the shaping chart:** clicking the underarm row count 105, then Ctrl+I: the front chart's top
  line reads 9-1/4 inches, row 65 (was 24-1/4, 170) (`w-z1.png`).
- **Yarn Calculations without Yarn Data:** "Yarn: 7617 stitches" only.
- **Use Average Left/Right Measurements** is live with unequal shoulder depth (Refined, L 3/4, R 1-1/2). On: both
  halves and both sleeves come out the same; the green sloper body stays unequal (`w-all.png`, `w-avg.png`).
- **Window > Close All** with an unsaved sloper asks the same question as Close; No discards it. After that the
  program ignored the keyboard until its window was clicked (Wine, seen once).
- **Exit, Yes** at the sloper question, then OK in Save Sloper As: writes Custom Sizes and the program ends
  (checked with gdread.py; the file was then put back to empty).
- **Skirts:** Waistband Template works on Straight, A-Line, Wrap, Six-Gore, Slit; Waist Darts on all of those but
  Six-Gore; Empire has neither (`w-sk.png`). **Pants:** waistband and darts on Women's, Men's, Children's; Elastic
  With Casing works (`w-pt.png`).
- **Pattern Layout:** seam allowance is included (37-7/8 x 24-3/8 became 40-7/8 x 25-1/2 with 1/2 inch). A dragged
  piece stays where put after closing and reopening the window (`w-p12.png`).
- **Body dart:** a click measures it, dragging its tip reshapes it (`w-d12.png`).
- **Saddle Yoke:** like Saddle: works with Dolman, Error 2 with Drop Shoulder and Square (`w-co.png`).
- **Square sleeve's shapes** are Tapered, Tapered Square Top, Straight (not the Set-In four). Dolman: Slim only.
- **2002 demo (1.1b2), lists read with cb** (`s6/list2002.txt`, `s6/list21.txt` in the work folder): no Princess or
  Empire tops, no Princess dress, no Empire skirt, no Average-Yoke1/2, no Tailored Collar, no Body Double darts, no
  Dressmaking armhole. Pants lists and sleeve styles are the same. It ships with a custom sloper (Custom in Size Group).
