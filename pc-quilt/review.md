# Review notes: `guide.md` for the PCQuilt for Windows demo

## How it was run

DOSBox-X 2026.01.02 with Windows 3.1, 800 x 600, 16 colours; scripts in `tools/`, details and
screen points in `how-to.md`. Screenshots are in `~/work/pc-quilt/shots/` (`w_*` and
`v_*` are from the write stage). Wine 11 was tried for the installer only.

## Sources behind the guide

- Almost all of it was tried in the running program; `explored.md` has it item by item.
- **Maker's manual only** (`~/work/pc-quilt/manual/pcqdemo.txt`, "Users Guide, Demo
  Disk"): Windows 95 and the 386 / 8 MB requirement; floppy install with `a:setup`; Block #2
  "painted but not edited"; blank squares in the two-block quilt with no Block #2; Triangle and
  Drunkard's Path directly in the quilt; the name box not renaming files; the full version's
  features.
- **Program strings only** (`help/exe-strings.txt`): the time-limit message; "Maximum number of
  points is 10"; "Too Many Objects in Block"; no yardage for on-point quilts; "over 500".
- **File formats** are a short form of `format.md`, which marks what was confirmed and what was
  inferred. The guide gives no confidence marks beyond "worked out from the supplied files and
  incomplete".

## Checked again in the write stage

| Claim | Result |
|---|---|
| Opening a quilt with Block #1 empty fills it; with a block there, doesn't | holds (both) |
| F3 / quilt button after opening a quilt | **notes were wrong**: they use Block #1 and #2, not the quilt's blocks (4test) |
| Rotate Block copies into an empty Block #2 | holds (Flip not repeated) |
| Block #2 paint redraws the quilt with the wrong block | **not reproduced**; left out. One redraw did not happen at all (`w_p2`) |
| Mirror Border skips the bottom side | **not reproduced** on a new border; guide says "check all four sides" |
| Time limit with a later date | still starts at 15 February 2027 (and 15 March 2028, stage 1) |
| Corner block shows in all four corners after a redraw | holds |
| Paint on one border piece repeats after a redraw | holds |
| Border button with a ready-made border does nothing | holds |
| Paint on one quilt piece is lost on a redraw | holds |
| Both parts of a Drunkard's Path paint separately | holds |
| F3, F5, F6, Ctrl+A, Ctrl+B by key | work. F2, F4, F7 to F9 not repeated |
| Medallion menu item and its question | new: added |

## Seen once, or thin

- F3 etc. after opening a quilt: checked with F3 and the Block #1 button on one quilt; F2, F4 and
  the other two buttons are taken to behave alike.
- "Name in the palette list lags after the first F6"; PASTEL never reached by F6 (10+ presses in
  all, no full cycle counted carefully in the write stage).
- Snapping rule on grids 1, 2 and 4 to 7: one point each.
- The wine installer failure: one try (stage 1).
- Yardage figures in meters: seen twice, not checked for correctness.
- Block #2's small picture showing different shades from the quilt: seen on this 16-colour
  screen only; may be the display.

## Left out of the guide on purpose

- "Division by zero" after several refused grid numbers, whose OK closed the program (once).
- Color Palette box showing the old palette's swatches after Default Palette (once).
- A Drunkard's arc sticking out on a medallion until redrawn (once).
- The whole fifth column showing the strip colour in a sampler (once; not seen when retried).
- A Delete key doing nothing after a node was dragged in a border (once).

## Not tried

Uninstall; the Quilt Name box in yardage; the web address on the start screen; a 256-colour
screen; Windows 95; the program under Wine; `THREED.VBX` anywhere but `WINDOWS\SYSTEM`; `.pct`
and `.pcd` files (none supplied).

## For a reviewer to retry

1. Mirror Border on a border with shapes in both halves of a unit, drawn with the Line tool.
2. Painting Block #2 with blocks loaded from the library, after a sampler.
3. The "Division by zero": enter 13 several times, then a valid grid.
4. A 256-colour driver, to see whether the dot mixtures and the Block #2 shades go away.
