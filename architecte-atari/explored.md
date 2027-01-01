# L'Architecte / ARCOS: menus and commands

## For the writer
**T** = tried here, **H** = only from `READ.ME` (French manual of the menus on the disk, CP437) or `ARCOS.HLP` (samples, how to
view them), **R** = only from the message file `ARCOS.MSG`, **O** = open. Most T things were seen once or twice.

**What it is.** A French-language architecture CAD for a mono Atari ST, translated from Dutch. Draws plans in mm; every element
has a bottom and top height, so the same plan gives perspectives. Menus: `Acc Plan Elem Comp Acte Vue Prsp Parm Impr Mode`;
one framed drawing area, no toolbar, coordinates or status line. Title blocks in the disk's sample drawings read "ARKEY CAD
programma / ARCADE O.HARRIS" (probably the program's Dutch name and maker: our reading, no version or date in the program).

**Tried:** drawing all element kinds; dimensions and text; keyboard offsets; own components and library ones; Deplacer, Rotation,
Miroir, Copier, Repeter, Supprimer, Haut.Type, point moving; layers (set, hide, show); grid, precision; Diminuer, Totale,
Redessine; perspective, axonometry; save, open after restart, plotter file; a worked plan (below).

**Open:** Acte > Ensemble (failed twice), Brise Comp; Vue > Aggrandir, Echelle; Prsp > Centre, Origine, Sauver vue; Parm > Niv.
act., Taille txt, Hachures, Point auto, Comp 5 Hor, Texte/Cotes/Pt ref o/n, Librairie, Plan direc, Voir comp (toggled, no clear
effect seen); Comp > Dessiner; component types 3, 4, 5; Plan > Metrer; the separate .TOS tools; printer output.

**Traps**
- `DESK1.ACC` hangs the start under EmuTOS (see how-to.md).
- File selector shows **A:** the first time: click **C** (or whatever drive) before naming. Esc clears the preset name.
- Every element ends with **Elem > Fin Elem.**, or it is not stored.
- Points snap to **Precision** (100 mm at start). For exact sizes use **Mode > Dépl. clav** (+Y is up); end it with Return on an
  empty X, then on an empty Y.
- A question box reappears after an error until you click **Non**.
- **Prsp > Angle vue:** pressing Return on the empty box, then abandoning Centre with Mode > Arret, was followed by a Perspect.
  that hung the program (one stray line, menus dead; restart). Seen once; which of the two did it is O.
- Component of type 2: click the origin **and a second point** before drawing (else your clicks go into its header and the
  component comes out empty). Do not pick Comp > Dessiner then ("Il y a un composant actif!").
- Plan > Nouv saves the screen as SURE and clears, no question. Keep a saved plan's library: components live there, not in the plan.

## A worked first plan (ten minutes) — a room, a door opening, a dimension, a text, a perspective
Fresh start of the program. Positions are pixels of the 640x400 screen; they only need to be roughly right. Run from these steps
(1-8 reproduced exactly: walls 5000 x 4000, opening 1000; reopened after restart). Step 10 was run once.
1. **Parm > Haut. elem** (element heights): "Hauteur face inférieure ?" (bottom) `0`, "Hauteur face supérieure ?" (top) `2500`.
2. **Elem > Ligne/Surf** (line / surface); "Type de trait ?" (line type) `1`; click at about (347,340), lower middle: the right
   side of the door.
3. **Mode > Dépl. clav** (keyboard moves): "Distance en X- direction ?" / "... Y- ...", answer the pairs
   `2000,0` `0,4000` `-5000,0` `0,-4000` `2000,0`, then Return on the empty X and on the empty Y.
4. **Elem > Fin Elem.** (end of element). The gap left in the bottom wall is the door.
5. **Parm > Haut. elem**: `0`, `0`.
6. **Elem > Cotations** (dimensions); click below the left corner (180,370); **Mode > Dépl. clav** `5000`,`0`, Return, Return;
   **Fin Elem.** The dimension reads 5000.
7. **Elem > Texte**; click (230,230), then (400,230) to give the direction; "Votre texte ?" (your text) `SEJOUR 20 m2`; **Fin Elem.**
8. **Vue > Redessine** (redraw).
9. **Plan > Sauver** (save): in the selector click drive **C**, Esc, type `SEJOUR`, Return.
10. **Vue > Diminuer** (shrink) twice. **Prsp > Pt. Obs.** (viewpoint): click below the room (320,380), "Hauteur point de vue ?
    (mm)" `5000`. **Prsp > Pt. Vise** (target): click mid-room (320,214), "hauteur point visé ?" `1000`. **Prsp > Perspect.**:
    the walls in perspective with the door gap (`../testdata/SEJOUR_persp.png`). **Prsp > Vue plan** returns to drawing.
11. **Plan > Quitter** (quit), `j`. Start again, **Plan > Ouvrir** (open), drive C, `SEJOUR`.

## Commands
Pictures: `screens/second-round.png` (load library, component placed, component being made, mirror, repeat prompts, height
prompts, repeated lines, point move, precision, angle prompt, perspective), `screens/menus.png`, `screens/file-selector.png`.

### Acc
- [x] L'Architecte: T, nothing visible happened (O).

### Plan
- [x] Sauver (save): T. Selector `*.DES`, preset `NIEUW`; writes NAME.des + NAME.elm. Existing name: "Le fichier existe
  déjà,écrasement ?(J ou N)?" (exists, overwrite, yes/no).
- [x] Ouvrir (open): T, after restart, with its stored view.
- [x] Nouv. Plan (new): T.
- [x] Bibl. Comp (component library): T. Selector `*.DIR`, preset `COMPLIB`; loaded `RPDEMO\RPLIB` (waits several seconds).
  COMPLIB is in use at start (our plans with components opened without loading it). After opening a plan in another folder,
  RPLIB's numbers were unknown until it was loaded again (once).
- [ ] Metrer (quantities): H, asks the project's .DIR and a stored view's name. R: "Nom du fichier de produit ?".
- [x] Quitter (quit): T (round 1), "Voulez-vous arreter ? (J ou N)", j returns to the desktop. H: saves as SURE first.

### Elem (each ends with Fin Elem.)
- [x] Surf/Vol.: T. "Type de trait ? (1-4 / 5-20)", points; close on the first. With heights: a volume (flat top and bottom, H).
- [x] Ligne/Surf: T. Open line; with heights one vertical face per segment (seen in perspective).
- [x] Cotations: T. Two points: arrows and length.
- [x] Texte: T. Position, direction point, "Votre texte ?".
- [x] Cercle Arc: T (round 1). Inside Ligne/Surf: click start, pick Cercle Arc, click centre, click start again = circle (arc:
  end point, H).
- [x] Composants (place): T. "Numéro du composant ?", click the position, click the direction (type 2). Unknown number:
  "Le composant n'existe pas !". R: "[Cliquer et attendre S.V.P]" may appear (click and wait).
  Library numbers seen in RPLIB: 100, 121xx-189xx, 201xx-502xx, 421xx-432xx, 531xx, 9998, 9999. Numbers over 32767 (531xx)
  were not tried with the library loaded. 12401 placed.
- [x] Fin Elem.: T.

### Comp (make your own; written into the loaded library at Finir)
- [x] Debuter (begin): T. "Type de composant (1, 2, 3, 4 of 5) ?", click its origin, **for type 2 a second point**; then draw
  with Elem (heights, types, layers as usual). H: 1 fixed direction, 2 can be turned, 3 turned + stretched in X, 4 + in Y,
  5 drawn flat, placed upright.
- [ ] Dessiner (draw): O. After Debuter it answered "Il y a un composant actif!" (a component is active).
- [x] Finir (finish): T. "Numéro du composant ?", then "Cliquer et attendre S.V.P": Return, click, wait. COMPLIB.ELM/.DIR
  grow at once; the drawing is cleared. Made no. 23 (window: 3000 x 400 outline and an inner volume at 900..2100), placed it.

### Acte (what to act on: Points / Elements (ticked at start) / Ensemble)
Select by clicking a point of the element (an X appears). Repeter, Haut.Type and Supprimer need a second click to confirm.
- [x] Points: T, with Deplacer: moved one vertex of a line.   - [x] Elements: T.
- [ ] Ensemble (window): O, two corners (crosshair lines) then Supprimer deleted nothing, twice. H: window by two points.
- [x] Deplacer (move): T, point, new place (also a placed component).
- [x] Rotation: T, point, centre, point on the new axis: the picked point turns onto the line centre-to-axis.
- [x] Miroir (mirror): T, point, two points of the mirror line: a line moved to its mirror image (no copy kept). A placed
  component instead flipped to the other side of its own origin line (once). R: "Combinaison Copie/miroir? (J/N)", not seen.
- [x] Copier (copy): T, point, destination.
- [x] Repeter (repeat): T. Point, click again, "Déplacement en X-direction ? (mm)", Y, Z, "Angle de rotation ? (degrés)",
  "Facteur de répétition (nombre)?", "Exécution de la commande (J ou N)?". 0,1500,0,0,2,j gave two more copies 1500 apart.
- [x] Supprimer (delete): T, point, click again.
- [x] Haut.Type.: T. Point, click again: "Type de trait ? (1-4 / 5-20) RETURN pour n", "Hauteur face inférieure ?", "...
  supérieure ?", "Numéro du niveau :" (layer); Return keeps each. H/R: also component number.
- [ ] Brise Comp (explode component): H.

### Vue
- [x] Redessine (redraw): T; clears remains of the file selector.  - [x] Vue totale (fit): T.
- [x] Diminuer (zoom out): T, halves the scale (about 18 mm per pixel at a fresh start).
- [ ] Aggrandir (zoom in): H, two corners of a window.  - [ ] Echelle (plot scale): H, R "Echelle 1:?".

### Prsp
- [x] Pt. Obs. / Pt. Vise (viewpoint, target): T, click in plan, then the height.
- [x] Perspect.: T.  - [x] Axono.: T, parallel view from the same two points.  - [x] Vue plan: T (draw only there, H).
- [ ] Angle vue: asks "Angle de vision ? (degrés)", no default shown; see Traps.   - [ ] Centre: O (switched to the plan, waits
  for a click).   - [ ] Origine: H.   - [ ] Sauver vue: H, "Nom de la vue ?".

### Parm (ticked at start: Point auto, Texte, Cotes, Pt ref, Voir comp)
- [x] Cacher niv (hide layer) / Voir niv (show): T, "Numéro du niveau ?"; hidden at once. H: 118 layers.
- [ ] Niv. act. (active layer): R "Numéro du niveau actif ? (RETURN pour n)". New elements were on level 1.
- [x] Dim.Grille (grid step): T, "Intervalle ? (X, ...)", Y.   - [x] Grille o/n: T, dots (1000 mm tried).
- [x] Precision: T, "Précision ? (X, RETURN pour 100)", Y; clicks snap to it.
- [ ] Taille txt: R "Taille du texte? (1 - 20)".   - [x] Haut. Txt.: prompt "Hauteur de référence ? (RETURN pour 50)" seen, kept.
- [x] Haut. elem: T, bottom then top ("(Soit 0)" shows the current value).
- [ ] Hachures, Plan direc, Voir comp: toggled once, no clear effect seen.  [ ] Point auto, Comp 5 Hor, Texte, Cotes, Pt ref,
  Librairie: H.

### Impr
- [ ] Imprimante (printer): tried twice, nothing reached Hatari's --printer file.
- [x] Plotter: T, "Nom du fichier à plotter ?", writes NAME.plt (HP-GL: SP, PU, PA, PD, AA, SI, LB). The worked plan: walls
  SP1, dimension SP3, both texts as LB; heights not in it. H: send ARCOSPEN (pen) or ARCOSPLU (ink) before it.
- No other export seen.

### Mode
- [x] Dépl. clav: T (see worked plan).
- [x] Arret oper (abandon): T, stops a pending operation.

## Samples and tools on the disk
- `RPDEMO\` (RPLIB + REZ, ETAGES, FACADE, PERSP): RPLIB and REZ opened (REZ showed only boxes and title texts with layers as at
  start; H: layers 21, 100, 101, 118, Hachures, Plan direc on, Voir comp off). `FACADES\` (FACADBIB + FACADES): not opened.
  H also names H.V.A.C. and ELECTRON folders, not on this disk. Sample credits (H): Reijenga Postma B.V. (Voorburg), Hans van
  Melick, Ledderhof & Enthoven, Brink Air Heating.
- ARCOSBIB.TOS, ARCOSMAT.TOS, ARCOSUTI.TOS: not run. ARCOS.C/.H: resource source.
