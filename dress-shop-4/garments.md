# Garments and their options (explore stage B1)

Measurement set used throughout: "Sample Ten" (built-in Size 10, Crotch Length 31.5), inches,
no sewing options or accessories changed. Screenshots are in the work folder
`~/work/dress-shop-4/shots/`: `FAMILY_ITEM_o.png` is the option page with the model,
`FAMILY_ITEM_pN.png` the pattern view after N presses of Next Piece.

## How the option pages behave

- Picking a garment from a list shows its option page under the lists; the model is redrawn
  and the box above the model gets the garment's name. **[tried]**
- **Radio buttons are blank when a page opens**, although choices are in force (defaults,
  or earlier picks). A button you click stays filled until you leave the page. Read the
  model, or the label on the pattern piece. The one exception seen: the Fitted Vest page
  opened with "Jewel Neck" and "1 dart" filled. **[tried]**
- After going to another page and back, the lists read "Select Skirt" etc. again and the last
  option page is shown. **[tried]**
- Defaults **[src]** (`TitleClothes.htm`, `Frame5.htm`): first entry of every group except:
  Sleeve Length = Full Length, Shirtwaist Skirt Style = Straight, Culottes Skirt Style =
  Straight, Tiered = 2 tiers, Princess pants Style = Loose; Waistband = No. Some garments
  force another value (below).
- Choices are held per setting, not per garment, so they carry over to the next garment
  picked. They are reset when changing to or from the Dress list, between Skirt and Pants,
  and between Blouse and Outerwear **[src]**.

## Option groups and choices

Page names are the program's own `M*.htm` files.

| Group | Choices |
|---|---|
| Length (skirts, dresses) | Default, Floor, Ankle, Ballerina, Midi, Knee, Mini, Micromini |
| Closure / Closure Style (skirts, pants) | None, Front Button, Front Zipper, Back Button, Back Zipper, Side Zipper (Box Pleat, Knife Pleat, 6-Gore, Wrap have no None) |
| Closure (tops, dresses) | None, Front Button, Front Zipper, Back Button, Back Zipper, Side Zipper |
| Waistband | Yes, No |
| Finish (skirts, dresses) | Square Hem, Kick Pleat, Dbl. Inverted Box Pleat |
| Front Darts / Back Darts (Straight skirt) | Elastic - no dart, 1 dart, 2 darts; each with a "Depth Adjust" box (0) |
| Front Darts / Back Darts (pants) | Elastic - no dart, 1 dart, 2 darts, Princess line |
| Sleeve Style | Sleeveless, Straight with dart, Straight no dart, Shirtmaker, Gathered |
| Sleeve Length | Short Sleeve, Elbow Length, 3/4 Length, Full Length |
| Cuffs | Hem, Stand. Square, Elastic, French Sqr., French Ptd. |
| Neckline (tops, dresses) | Jewel Neck, Vee Neck, Wide Vee Neck, Square Neck, Boat Neck, Scoop Neck, Ballerina, Sweetheart, Bateau |
| Collar | None, Turtleneck, Standard, Peter Pan, Mandarin square, Mandarin rounded |
| Shirt Tail | Square tucked, Square untucked, Curved bottom |

## Skirts (Select Skirt, 9) — all picked **[tried]**

Order in the list: No Skirt, A-Line, Box Pleat, Circle, Flared, Knife Pleat, 6-Gore Skirt,
Straight Skirt, Tiered, Wrap. Pieces are as Next Piece steps through them; every cycle that
moves ends with a view "No accessories selected." and then starts again. Sizes are "Total
fabric height x width" in inches from the piece label.

| Garment (name shown) | Option groups on its page | Pieces (label, H x W), sub-line | Model / notes |
|---|---|---|---|
| Straight skirt | Skirt Length, Closure (with None), Front Darts + Depth Adjust, Back Darts + Depth Adjust, Finish, Waistband | Front Left 29x11, Back Left 29x12; "Default length, Elastic waist" | plain narrow skirt |
| A-line skirt | Length, Closure Style (with None), Waistband, Finish | Front Left 27x15, Back Left 26x16; "Default length, One dart" | 2 darts chosen elsewhere is cut to 1 **[src]** |
| Box pleat skirt | Length, Closure Style (no None), Waistband, Finish | Front Left 28x22, Back Left 28x18; "Default length" | model shows front buttons (closure forced) |
| Circle skirt | Length, Skirt Options (1/2 Circle 1 seam, 1/2 Circle 2 seams, 3/4 Circle 1 seam, 3/4 Circle 2 seams, Full Circle, Full Circle 1 seam), Waistband | one piece only, "Circle Skirt, Front Left", 70x36; "Half circle - Default length" | model shows a front zipper (closure forced **[src]**). **Next Piece leaves the same view** (also no accessories view), pressed twice with 10 s waits |
| Flared skirt | Length, Closure Style (with None), Waistband, Finish | Front Left 27x19, Back Left 23x20; "Default length, Fitted waist" | |
| Knife pleat skirt | Length, Closure Style (no None), Waistband, Finish | Front Left 27x23, Back Left 27x10; "Default length" | closure forced |
| 6-Gore Skirt | Length, Closure Style (no None), Waistband, Finish | Front Left 27x22, Back Left 27x22, each view shows two gores; "Default length, Pleated" | closure forced |
| Tiered skirt | Length, Skirt Options (2 tiers, 3 tiers, 4 tiers), Finish, Waistband | one view only, "Tiered Skirt, Front Left" 31x29 with both tier rectangles; "2 Tiers Default length" | Next Piece leaves the same view |
| Wrap skirt | Length, Closure Style (no None), Wrap (Wrap in front, Wrap in back), Waistband, Finish | Front Left 29x11, Front Right 29x21 ("Elastic waist"), Back Left 27x13 ("Fitted waist", one dart) | |

No message box came up while picking any skirt.

## Pants (Select Pants, 9) — all picked **[tried]**

Order in the list: No Pants, Baggy Pants, Culottes, Fitted Pants, Jeans, Leggings, Loose
Pants, Princess Line Pants, Semi-Fitted Pants, Warm-ups. Picking a pant after a skirt resets
the choices. Sizes are H x W in inches.

| Name shown | Option groups on its page | Pieces at defaults | Notes |
|---|---|---|---|
| Baggy Pants | Pant Length (9), Waistband (6), Cuff (Straight, Elastic) | Front Left 45x17, Back Left 45x21; "Full length, Elastic waist" | |
| Culottes | Length (7: no Shorts / Shorty Shorts), Closure (6), Waistband (6), Skirt Style (Straight, A-Line, Flared) | Front Left 46x18, Back Left 46x19; "Default length, Elastic waist" | model looks like a long divided skirt |
| Fitted pants | Pant Length (9), Closure (6), Front Darts (4), Back Darts (4), each dart group with Depth Adjust, Finish (None, Cuff), Waistband (Yes, No), Body Depth ("Total Body Depth" box, 0) | Front Left 45x17, Back Left 45x20; "Full length, Elastic waist" | |
| Jeans | as Fitted | Front Left 45x17, Back Left 45x20 | |
| Leggings | Length (Ankle length, Calf, Knee, Thigh) only | Front Left 44x16, Back Left 44x19; "Ankle length, Elastic waist" | |
| Loose pants | as Fitted | Front Left 45x17, Back Left 45x21 | |
| Princess Pants | Pant Length (9; "Pedal Pusher"), Closure (6), Pant Style (Loose, Semi-Fitted, Fitted), Finish (None, Cuff), Waistband (No Waistband, Elastic) | "Princess Line Loose Pants, Front" (two pieces in one view) 42x21 "Full length, Princess Line"; "Loose Pants, Back Left" 45x21 | |
| Semi-fitted | as Fitted | picked straight after Princess Line: "Princess Line Semi-fitted, Front" 42x21, "Semi-fitted, Back Left" 45x20 | **the princess-line front carried over** |
| Warmups | as Baggy | picked after that: "Princess Line Warmups, Front" 45x20, "Warmups, Back Left" 47x19 | carried over again |

The full pant length names: Full length, Capri, Toreador, Ped Pusher (or Pedal Pusher), Knee,
Bermuda, Jamaica, Shorts, Shorty Shorts. The waistband list of Baggy, Warm-ups and Culottes:
"No Waistband, 1 dart", "No Waist, 2 darts", "Fitted Waist, 1 dart", "Fitted Waist, 2 darts",
"Elastic / no waistband", "Elastic with waistband".

**Carry-over trap [tried, seen again in stage B2 with Warm-ups]:** after Princess Line Pants, the Semi-Fitted and Warm-up fronts came
out princess-line although nothing was chosen on their pages (Fitted, Jeans and Loose, picked
before it, had ordinary "Front Left" pieces). Choosing "1 dart" etc. under Front Darts, or
picking a skirt or dress and coming back, should clear it **[src]**.

## Dresses (Select Dress, 9)

Order in the list: No Dress, A-Line, Blouson, Princess, Sheath, Shift, Shirt Dress,
Shirtwaist, Tent Dress, Wrap-Around. Picking a dress drops any skirt, pants or top and
resets the choices. The option page is taller than the frame: scroll it for the lower groups.

Piece cycle of a sleeveless dress: Front Left, Back Left, "No sleeve selected.", "<name>,
Neckline and Armhole Facings", "No accessories selected.". All defaults are Sleeveless,
Jewel Neck, no collar, no closure, "Default length". H x W in inches.

| Name shown | Option groups | Pieces at defaults | Notes |
|---|---|---|---|
| Sheath | Sleeve Style, Sleeve Length, Cuffs, Neckline, Collar, Finish, Dress Length, Closure, Waist Darts | Front Left 44x12 (bust dart at side + 2 waist darts), Back Left 46x12 (2 darts), Facings 14x26 | fitted |
| Shift | Sleeve Style, Sleeve Length, Cuffs, Neckline, Collar, Finish, Dress Length, Closure | Front Left 44x12 (1 waist dart), Back Left 47x12 (1 dart), Facings 14x27 | |
| Shirt dress | as Shift | Front Left 44x12, Back Left 47x15 (no darts), Facings 14x28 | loose, straight |
| Shirtwaist | Sleeve Style, Sleeve Length, Cuffs, Neckline, Collar, Closure, Skirt Style (11), Skirt Length, Dart Options (No dart, Side dart) | "Shirtwaist, Front Left" 22x12, "Back Left" 24x12 ("Neckline: jewel"), no sleeve, facings 14x27, then "Straight Skirt, Front Left" 29x11 and "Back Left" 29x12, no accessories (8 views) | bodice plus a separate skirt |
| Wrap-Around (label "Wrap Dress") | Sleeve Style, Sleeve Length, Waist Darts, Cuffs, Finish, Dress Length (no Neckline, Collar, Closure) | Front Left 44x24, Back Left 46x12, "Wrap Dress, Neckline and Armhole Facings" 21x27 | crossed V front |

| A-Line | Sleeve Style, Sleeve Length, Cuffs, Neckline, Collar, Finish, Dress Length, Closure | Front Left 44x16, Back Left 44x17, "A-Line Dress" Facings 14x27 | flared from under the arm, no darts on the pieces (the model draws two) |
| Blouson | as A-Line | Front Left 55x12, Back Left 57x13 (each with casing lines at the waist), Facings 14x28 | gathered at the waist on the model |
| Princess | as A-Line, but Neckline has only Jewel, Vee, Square, Scoop, Sweetheart | "Princess Dress, Front Left" 44x15 and "Back Left" 46x15, **two panels in each view**, Facings 14x26 | |
| Tent Dress | as A-Line plus Dart Options (No dart, Side dart) and flare boxes ("Flare Angle", pivot) lower down | Front Left 44x20, Back Left 45x22, Facings 14x28 | very wide hem |

All nine dresses picked **[tried]**, no message box at defaults. 

## Blouses (Select Blouse, 7) — all picked **[tried]**

Order in the list: No Blouse, Bodice, Casual Shell, Fitted Shirt, Oversized Shirt, Princess
Bodice, Shell, Unfitted Shirt. A blouse can be worn with a skirt or pants. Defaults are
Sleeveless, Jewel Neck, no collar, no closure. Piece cycle: Front Left, Back Left, "No sleeve
selected.", Neckline and Armhole Facings, "No accessories selected.". Sizes H x W in inches.

| Name shown | Option groups | Pieces at defaults |
|---|---|---|
| Basic bodice (list: Bodice) | Sleeve Style, Sleeve Length, Cuffs, Neckline, Collar, Dart Options (Waist only, Waist & Side, Side only, Waist & French, French only), Closure, Fit (Include wear ease, Sloper fit (no ease)) | Front Left 20x12 (side and waist darts), Back Left 19x10 (shoulder and waist darts), Facings 14x26; ends at the waist |
| Casual Shell | Sleeve Style, Sleeve Length, Cuffs, Neckline, Collar, Dart Options (No dart, Bust dart), Closure, Shirt Tail (Square tucked, Square untucked, Curved bottom) | Front Left 29x11, Back Left 31x12, Facings 14x27 |
| Fitted shirt | Sleeve Style, Sleeve Length, Cuffs, Neckline, Collar, Waist Darts (1 dart, 2 darts), Closure | Front Left 29x12 (bust dart, 2 waist darts), Back Left 30x12, Facings 14x26 |
| Oversized shirt | Sleeve Length (No Sleeve, Short, Elbow, 3/4, Full: no Sleeve Style), Closure, Neckline, Cuffs, Shirt Tail, Collar | Front Left 29x12, Back Left 29x12, Facings 13x28 (straight-sided, dropped shoulder) |
| Princess (list: Princess Bodice) | Sleeve Style, Sleeve Length, Cuffs, Neckline, Collar, Closure | "Princess Bodice, Front Left" 20x14 and "Back Left" 19x13, two panels in each view, Facings 14x26 |
| Shell | Sleeve Style, Sleeve Length, Cuffs, Neckline, Collar, Closure | Front Left 29x12 (bust dart), Back Left 30x12, Facings 14x26 |
| Unfitted shirt | Sleeve Style, Sleeve Length, Cuffs, Neckline, Collar, Dart Options (No dart, Bust dart), Closure, Shirt Tail | Front Left 29x12, Back Left 31x13, Facings 14x28 |

Blouse piece labels add a "Neckline: jewel" line.

## Outerwear (Select Outerwear, 9) — all picked **[tried]**

Order in the list: No Outerwear, Boxy Jacket, Cape, Double Breast Blazer, Double Breast Boxy,
Fitted Blazer, Fitted Vest, Overcoat, Pea Coat, Unfitted Vest. Jacket piece cycle: Front
Left, Back Left, Sleeve, "<name>, Neckline and Armhole Facings", "No accessories selected.".
Sleeve labels read "Fabric width = ..", "Fabric height = ..", "Sleeve type: Straight With
Dart", "Sleeve length: full length". Sizes H x W in inches.

| Name shown | Option groups | Pieces at defaults |
|---|---|---|
| Boxy Jacket | Neckline (Jewel, Vee, Scoop, Basic Notched Lapel, Low Notched Lapel), Closure (Button, Zipper), Sleeve (1 piece, 2 piece), Sleeve Length (4), Finish (Square, Curved), Collar (6), Dart Options (No dart, Bust dart), Kick Pleat (Square Hem, Kick Pleat, Dbl. Inverted Box Pleat) | Front Left 29x14, Back Left 32x12, Sleeve (Straight With Dart), Facings 29x20 |
| Cape | Length (Waist, Knee, Ankle), Closure (None, Button, Zipper), Neckline (Jewel, Vee, Scoop) | Front Left 24x25, Back Left 24x21; no sleeve or facings |
| Dbl.Breast Fitted (list: Double Breast Blazer) | Neckline (5), Waist Darts (1, 2), Sleeve (1, 2 piece), Finish (Square, Curved), Kick Pleat (3), Collar (6), Sleeve Length (4); no Closure | "Double Breasted Blazer" Front Left 29x15, Back Left 31x12, Sleeve, Facings 29x20 |
| Dbl. Breast Boxy | as above with Dart Options (No dart, Bust dart) instead of Waist Darts | "Double Breasted Boxy Jacket" Front Left 29x15, Back Left 32x12, Sleeve, Facings 29x20 |
| Fitted Blazer | as Dbl.Breast Fitted plus Closure (Button, Zipper) | Front Left 29x14, Back Left 31x12, Sleeve, Facings 29x20 |
| Fitted vest | Neckline (10, including the two lapels), Collar (6), Waist Darts (1, 2), Finish (Square, Points), Closure (No Buttons, Front Buttons, Front Zipper). Jewel Neck and 1 dart show as filled | Front Left 24x16, Back Left 26x11, Facings 15x27 (4 views) |
| Unfitted vest | as Fitted vest with Dart Options (No dart, Bust dart) for Waist Darts | Front Left 24x16, Back Left 27x12, Facings 16x28 |
| Overcoat | Neckline (Jewel, Vee, Square, two lapels), Closure (Zipper, Single Breasted, Double Breasted), Dart Options, Finish (Square, Curved), Kick Pleat (3), Collar (no Turtleneck), "Shaping Controls" (Flare Angle 0, Offset From Waist 0), Coat Length (Default, Full, Ankle, Calf, Below Knee, Knee, Above Knee, Thigh, 3/4 Length, Jacket), Sleeve (Straight, Raglan) | Front Left 46x15, Back Left 48x15, Sleeve (Straight No Dart), Facings 44x20, no accessories |
| Pea Coat | none: "There are no options for this garment." | Front Left 36x21 ("Neckline: notch lapel"), Back Left 39x16, Sleeve ("Straight No Dart", full length), Facings 36x20, "Pea Coat, Accessories" 9x6 (a pocket piece) |

## Forced messages and forced choices **[tried]**, each seen once

Every box is titled "Microsoft Internet Explorer" and has only OK.

| What was done | Message | What happened |
|---|---|---|
| Shell, Short Sleeve chosen, then Sleeve Style "Straight with dart" | "NOTE: There will be no sleeve dart for sleeves elbow length or shorter." | choice kept (`m1`) |
| then Cuffs "Elastic" | "NOTE: The Straight Sleeve with Dart cannot have an elastic cuff." | (`m2`) source sets Hem **[src]** |
| then Sleeve Style "Shirtmaker" (length still short) | "NOTE: This sleeve comes only in full length." | model gets a full sleeve (`m3`) |
| then Cuffs "Elastic" | "The shirtmaker sleeve cannot have an elastic cuff." | (`m4`) another cuff is drawn |
| Boxy Jacket, "Basic Notched Lapel", then Collar "Peter Pan" | "A lapel neckline must use a standard collar." | lapel stays, standard collar (`n_msg, n_after`) |
| Loose Pants, "Shorty Shorts", then Finish "Cuff" | "Sorry, no cuffs on shorty shorts." | model shows plain shorts (`n_shorty`) |
| Shirtwaist, Skirt Style "Box Pleat" with no closure | "This skirt type must have some form of closure." | front buttons added (`n_swmsg, n_swafter`) |

The sleeve-dart note is shown once per session only **[src]**. Forced without a message:
pleated, wrap and 6-Gore skirts get a front button closure, circle and tiered skirts a front
zipper **[src]**, seen on the model for box pleat and circle.

## Combining garments

- A blouse plus a skirt: both on the model, both names in the two boxes above it. Pattern
  view order with Shell + A-Line: Shell Front, Shell Back, "No sleeve selected.", Facings,
  "No accessories selected.", A-Line Front, A-Line Back, "No accessories selected.", then
  round again. **[tried]** (`c_both, k0-k7`)
- Outerwear plus pants: jacket and shorts shown together. **[tried]** (model only, `n_shorty2`)
- A dress drops skirt, pants and blouse **[tried]**: the boxes read the dress name and "none".
  The reverse (a skirt or pants after a dress drops the dress) is in the code **[src]**.
- "No Skirt" etc. removes that half (**[tried]** "No Skirt").
- The two check boxes left of the names are for the fabric page **[help]**.

## Slow redraws

A large piece can take more than 15 s to appear after Next Piece (baggy pants, overcoat),
so a press can seem to do nothing. Tiered Skirt (two presses with 35 s waits) and Circle
Skirt (two with 10 s) stayed on their one view.

## Does the choice survive closing the program? No **[tried]**

Shirtwaist with Box Pleat skirt and front buttons was chosen, both program windows closed and
the program started again: the boxes read "none", and picking Shirtwaist gave the default
straight skirt with no buttons (`r_start, r_sw`). Measurements were still there.

## PRINT on the garment page **[tried]**

The bottom-right PRINT opens the IE Print box ("Only the selected frame" preset) and prints
the current option list alone, one page: no model, and no choice marked.
`../testdata/garment-options-shirtwaist.ps`.

## Not tried (open)

- Skirts: Length, Front/Back Darts, Depth Adjust, Waistband, Finish, tiers, circle amounts,
  Wrap front/back (other than the model defaults).
- Pants: lengths other than Shorty Shorts, darts, Waistband, Body Depth, culottes skirt style.
- Tops and dresses: Wide Vee to Bateau necklines, collars (except the lapel case), closures
  (except the forced one), Shirt Tail, Dart Options, Bodice Fit, dress Length, flare boxes.
- Outerwear: Sleeve 2 piece, Curved / Points finish, Kick Pleat, Coat Length (Raglan on the
  Overcoat was tried later, stage 6: it works),
  cape options, the lapels' pattern pieces.
- Most option groups were therefore **not** tried on every family; the groups and choices
  in the tables above are from the screen (top of each page) and the page source.
- "Sorry, that item is not available." never appeared: the lists offer only Lite garments.
