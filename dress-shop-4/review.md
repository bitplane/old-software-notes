# Review notes for `../guide.md`

Where the guide's claims come from, and what a reviewer should do again. Details and screenshot
names are in `explored.md` and `garments.md`; screenshots are in the work folder.

## Tried on the running program

- Install, start, title page, the page order, both help buttons, credits.
- Measurements: the 26 boxes, six of the entry messages, New, Copy, Save, arrows and the unsaved
  warning, the 10-set limit and the eleventh set, standards (values partly: Size 8, Size 10,
  12" doll, Test 24 seen; the rest of the table is computed from the page's code), PRINT to
  PostScript.
- **Saving:** sets written, then seen again after closing the program and after shutting Windows
  down. Pairs in `../testdata/`. Nothing else is saved (garments checked).
- **Metric:** save in cm then reload (wrong, twice, in two stages); draft a straight skirt from
  the wrongly loaded set (65 x 28) and in inches (29 x 11); draft while still in Metric (73 x 27
  cm, right); Metric then English rounds to tenths; `10 11/16`.
- **Printing:** the refusal message from Print It (not worked round, and not to be). Printing
  the measurements, garment option page and design summary works.
- Cookie expiry after a year; a copied-back cookie file is ignored.
- Semicolon in a name (sets lost, seen twice, the second time with two sets). Colon and comma
  once.
- All 43 garments picked once; top plus bottom; dress replacing both; seven forced messages.
- Accessories (two sets of choices, Dbl. Inverted pleat), the page clearing itself.
- Sewing options: values on screen, effects of about ten of them (table in `explored.md`),
  `5/8` in Seam Allowance, reset by Defaults and by taking every garment off.
- Fabrics: samples, colour wheel, own `.jpg` swatches, the "undefined" page.
- Pattern view: Sloper, Grid, Ease, Right/Left, Screen, Quarter, Full, Other, Black & White,
  Page Setup, Adjust Scale, Edit Curve on armhole, sleeve cap and crotch, Design Summary and its
  comment.

## Retried in the writing stage, and what changed

| Claim before | Result |
|---|---|
| Sleeve cap `^` `v` do nothing (once) | the same; the other curves take all arrows |
| Samples shows "undefined" (once) | the same |
| Back hand on welcome closes the window (once) | the same |
| Square Neck gives no collar piece (once) | the same |
| Semicolon destroys sets | the same |
| Raglan is add-on only (`garments.md`) | **wrong**: works on the Overcoat |
| Accessory view titled "Boxy Jacket" | not reproduced; left out of the guide |
| Only Defaults or closing resets sewing options | **wrong**: so does having no garment selected |
| Metric misreads two-digit fractions | narrowed to eight-character entries |
| (new) | Edit Curve numbers carry to other curves unless Next Piece is pressed |
| (new) | Metric works if not saved; round trip rounds to 0.1 |

## In the guide from the code, help or manual only

- **Code (HTML/JavaScript):** most box-measuring texts (a few seen); option resets by list
  changes and that they include accessories (one case, skirt to pants, seen); three of the entry
  messages; "Sorry, that item is not available."; doll-size values; comma as first character;
  closures forced on 6-gore, knife pleat, wrap (box pleat and circle seen); clearing the
  princess-line front through the Skirt list; Shoulder Pad surviving Defaults; the five-character
  limit; cookie field layout beyond what the test files show; many option groups below the fold.
- **Help files:** grid is one inch; sloper is a no-ease garment; decimals in sixteenths for page
  size; Adjust Scale's purpose; Body Depth; belt extra length; swatch sizes, scanning and Save
  Picture As; print pockets with pants selected; only one thigh ease works; Flare Angle and
  Offset From Waist on the Tent Dress; summary prints only the option list without "As laid out
  on screen".
- **Manual:** requirements, "invalid page" cure, marking the body, common mistakes, garment
  descriptions, page setup for pattern printing and taping, test garments, ease chart, what the
  later chapters hold.

## Not tried

- Printing pattern pieces (needs a code), so page tiling on paper, registration marks and the
  printed scale are unchecked.
- Activation with a name and code. Add-on garments.
- Most single option values (see the end of `garments.md`), many sewing boxes' effects, the
  sewing options page in Metric.
- `.gif` swatch on the model; typing in the colour boxes; the fabric web sites.
- Online links, the problem report form, Help Central's glossaries beyond one.
- IE 5.5 or later, and any Windows but 98 SE.

## Seen only once, worth a retry

- Flare Angle -20 broken leg (twice, one sitting).
- Each forced message; the colon fault; the eleventh set; cookie expiry.
- Princess-line carry-over (seen twice, but the cure through the Skirt list not at all).
- Defaults leaving a Kick Pleat behind.
- Circle and tiered skirts staying on one view (two presses each).
- The fitted vest page opening with two buttons filled (not in the guide).

## For the reviewer

Check against the program: the step-by-step list, the Metric advice, the list-change reset rule
(try Blouse to Outerwear, and Skirt to Blouse to Pants, which by the code does not reset), and
the Princess-line cure.
