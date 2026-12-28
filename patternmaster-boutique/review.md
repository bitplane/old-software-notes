# PatternMaster Boutique 2.2 Demo: what the guide rests on

## Tried (2.2 demo, Wine 11, virtual desktop 1024x768)

- Install, welcome menu, measurement screen, every category and part, menus, toolbar, the print
  window, two PostScript printouts, the design sheet DXF. Details and screenshots: `explored.md`
  (read its section O for the corrections).
- Saving: there is none. The DXF stays on disk after a restart, byte for byte, but the demo can
  open nothing, so **no drawing has been opened again in the program**. Pictures in `testdata/` are
  from our script, CadStd (three) and Ghostscript.

## From sources, not tried

- Guide section "The full version": the maker's three movies (frames), the maker's archived web
  pages of 2001-2003, strings in the exe. Sources tagged in `full-version.md`. No manual or help
  file found.
- "The maker's web site names Lisa Shanley as the programmer": the maker's Boutique page.
- Metric seam allowances, "Peter Pan" collar, extra messages: exe strings.
- Measurement instructions: the program's own on-screen text (paraphrased).
- Real Windows was not tried; only Wine.

## Not tried

- The values of the non-default Fit levels on Dresses, Jumpsuits, Sheaths, Pants and Skirts.
- Every combination of options. Greying tables come from operating each control, from one path.
- Print: "No" in the Print box; more than one page (Tile/Piece Select stay greyed).
- Movie buttons were not retried at the write stage (they failed twice before).
- Upper Cargo pocket's effect on the upper size boxes and Flap.
- When, if ever, Flared Gored is live with Drop Waist, or Knife Pleats with Empire.
- Empire/Drop Waist skirt panel: controls and pieces seen, Gathers/Gored not examined closely;
  only Drop Waist + Flared has a test drawing. Its Waist to Hem and Pleats lists not opened.
- Buttocks/Abdomen: only Very Round compared.

## Seen only once: a reviewer should retry

- The new dress skirt panel (each silhouette drawn once) and the stale-skirt effect after
  changing Length.
- Dress Darts/Lengths table; the dress necklines that grey silhouettes.
- Zoom Window/Show/Hide Sloper greying on screens other than Blouses.
- The four accessory messages other than "sash length".
- "After changing silhouette every collar is greyed" on dresses and jumpsuits.
- Pants: greyed lengths and waistlines per silhouette.
- The Wine printer-registry advice (one setup, one printer).

## Changed at the write stage

See `explored.md`, section O. Largest: a whole dress skirt panel had been missed, and a fourth
way to crash the program (pocket Flap with empty boxes). The explore stage's skirt drawing faults
were mostly this stale state after Drop Waist. The "Sash Overflow" crash did not recur and is not
in the guide.
