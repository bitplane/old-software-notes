# GFA Draft 2.0 (French, Atari ST): what has been tried

## For the writer
Version box/strings: "G F A - D R A F T Version 2.0, (c) 1986: Kress & Nagengast, Distribution France: Micro Application, Distribution mondiale: GFA-Systemtechnik, compiled by ST-PASCAL plus". The menus are French; give them in French with a translation.

**Second round (29 Dec), now tried:**
- Window tools all done. Preview is moved by *holding left and dragging*, then left-click fixes, right button leaves. Effacer contenu erases at once, no question. Zoom contenu: "Facteur d'agrandissement fen. 0.01 - 9.99", default 2.00. Rotation (en degrés): "Rotation fenêtre, symbole / Valeurs en degrés", default 45; result appears at the top of the view, drag it into place. Etirer: drag the window's side. Distorsion: drag a corner. Symétrie/horizontale in place. Copier (ticked by default) / Déplacer: drag from inside the window; Copier leaves the original.
- Couper ligne (mode COUPER): click a line (goes dotted), click it again: the whole line is deleted (seen twice). Tronquer ligne (mode TRONQUER): click the part to cut off on the first line, then on the second: both are cut back to where they cross (two clean tests, both agree; lines that only nearly meet gave an odd result, one test). Ajuster extrémités (menu toggle): a new click near an existing end snaps to it (file confirms). Direction préférent. (toggle): lines come out horizontal or vertical. Sélectionner ligne: box "Propriétés ligne" sans / électr. / autres (buttons only opened; effect not found). Repères X / Y: no visible effect found.
- Text: Définitions > Rotation jeu de caract.: buttons 0 90 180 270; Zoom jeu de caractères: "agrandir / réduire" 1/4 1/3 1/2 1 2 3 4. Both tried (90 and 2). Turn the mouse to the spot and type, without clicking first.
- Plans: Image > Sélectionner plan, click an empty plan box: file selector, name, the box shows it; OK. Montrer plans with a plan whose file does not exist: "File not found [Abort]" (once). The ticked Définitions items and saving several plans: not tried.
- Table trac.: Rotation 90 degrés is a ticked toggle; Taille feuille "10 à 658 mm", Valeur X 401.0, Valeur Y 274.0 (the Imprimante one looks the same dialog). Début impression: "Démarrer table trac.", "Interface" Centronics / RS 232, after the plot "Feuille suivante" OK/Annuler (click: Return does nothing). Mode word "HP 7475". RS 232: file empty (first round). Centronics: 7006 bytes of ESC A / ESC K dot graphics arrived at the printer port, not HP-GL (once; cause not found).
- CONFIG.PRG: TABLE TR. > "Instal. Table Tr." opens a selector on \TABLETR\*.* with HP_7475; this disk's folder is PLOTTER, so GEM says it cannot find it. IMPRIMANTE and FIN not opened.
- CONVERT.PRG: selector on \*.*; naming TRISYM.SYM gave "File not found [Abort]". Purpose unconfirmed.
- Once the view ended up 14 mm higher than at start (during line-tool tests; cause not found).

**First round, tried and working:** lines, save/reopen, circle, ellipse, rectangle, both segments, 3-point arc, corner rounding, hatch, dimension, text, line type and width, window select + mirror/rotate 90, symbol store/load, printing to the printer port.

**Writing stage, re-run against the program:** worked example (new drawing, frame, circle, label, save, leave, reopen); circle needs a drag right AND down (sideways only gave nothing, twice); first file selector takes 10-25 s to appear under load; Fin > sans sauvegarde still asks "Sauvegarder fichier courant"; mirror + right button at once removed the part (second time); Ligne de cote gesture = hold on line, move, release, click (works); symbol load from folder ARCHITEC.SYM, CHAISE.SYM, drag, click; hatch and dimension steps; Zoom extrait is a box "Extrait image, agrandir / reduire" 4 3 2 1 1/2 1/3 1/4 (factor choice not completed). Perpendiculaire and Angle/droites: mode ANGLE, box "Entrer valeur en degres" 45, no line obtained with click-move-click.

**Open:** Perpendiculaire, Angle/droites; Image: Déplacer, Rotation 90, Zoom extrait (after choosing), Zoom image complète, Quadrillage set, Echelle changed, Inverser; Fichiers: Supprimer, Renommer; Symboles: Effacer, Renommer, function keys; Imprimante Offset/Densité/Zoom; Etat items; Définitions Couper/Extrait/cursor/marks/mirror/2nd set; CONFIG and CONVERT to the end.

**Correction:** first-round testdata README had RECT, ELLIPSE, SEGCIRC and ARC3 at the clicked positions; the files are about 7 mm to the left (pointer drift). README corrected from the files.

**Traps**
- Cancel in the first file selector drops to the desktop.
- **Right button (held about 1 s) ends a command. After mirror/rotate, left-click first to fix the result: the right button throws the moved objects away** (seen once: the drawing was empty afterwards).
- Circle, ellipse, rectangle, segments and window: *hold* left, drag right and down, release, then left-click to fix.
- Loading a file asks "Sauvegarder fichier courant" (OK / Annuler) first.
- Saving over an existing name keeps the old one as NAME.BAK. Drawings are saved with no extension; the selector's mask is `*.0*`.
- Type symbol names with `.SYM` when loading (without it nothing appeared).
- Return is not "end of text": it draws a character. Typing in LIGNE mode (after a click) does nothing visible.
- Effacer image asks "Effacer image complète" OK / Annuler. Line type and width stay set afterwards.
- Once, after a long session, the view sat 1-2 mm higher than at start (same screen point read 2 mm more; POLY and DIM in testdata have it). Cause not found; a restart put it right. Scroll bars and pouces/mm are candidates.
- Several dialogs have no default button (Type de la position, Démarrer imprimante): Return does nothing, click.
- Driving: a first click after a dialog was sometimes lost.

Screenshots named below are in the work folder's `shots/` and are overwritten by later scripts; the lasting pictures are in `../testdata/`.

## Start and files
- [x] Start: file selector for the drawing name (mask *.0*); new name = empty drawing, area grey until first click.
- [x] Fichiers > Sauvegarder image: selector keeps the last name. 512-byte files here. Reopened after restart.
- [x] Fichiers > Charger image: "Sauvegarder fichier courant" OK/Annuler, then selector.
- [ ] Fichiers > Supprimer fichier (strings: "Supprimer fichier", "Le fichier n'existe pas")
- [ ] Fichiers > Renommer fichier (strings: "Nouveau nom de fichier")

## Screen
Menu bar 1: Desk (GFA-DRAFT), Fichiers, Lignes, Fenêtre, Symboles, Options, Image, Menu (Menu 2). Menu 2: Desk, Imprimante, Table trac., Définitions, Etat, Fin, Menu (Menu 1). Top right: mode word (EDIT, LIGNE, CERCLE, ELLIPSE, RECTANG., SEGMENT, 3-POINTS, SOFTLINE, HACHURE, MESURE, AIDE MES, FENETRE; after output NEC_P6 / HP 7475). Bottom: position type, X-POS, Y-POS, unit (mm or Inch/10); during segments "DEG :" and the angle. Scroll arrows right and bottom (not tried).

## Lignes
- [x] Drawing: left-click start, each further click adds a segment, right button ends.
- [x] Type ligne: box "Définir type ligne", four: solid (default), dashes, spaced dashes, dash-dot.
- [x] Largeur ligne: box "0.3-4.5 mm", "mm: 0.3"; Esc clears, type, OK/Annuler. 1.5 stored in the file.
- [x] Montrer épaisseur ligne: thick lines are drawn thick (menu toggle).
- [x] Ajuster extrémités, Direction préférent., Couper ligne, Tronquer ligne (see For the writer)
- [ ] Sélectionner ligne, Repères X, Repères Y (opened, effect not found)

## Options
- [x] Tracer cercle: hold at centre, drag to radius, release (dotted box), left-click to fix, right to leave. Stored as straight lines + centre.
- [x] Tracer ellipse: hold at centre, drag right and down = half axes (20 x 10 mm tried), release, click.
- [x] Tracer rectangle: hold at upper left, drag to lower right, release, click.
- [x] Segment de cercle: circle as above and click; then hold at the arc's start (a line runs from the centre), drag to the end, the status shows the angle (260°), release, left-click. Arc runs clockwise.
- [x] Segment d'ellipse: same, after an ellipse (270° tried).
- [x] Arc de cercle 3 points: three left-clicks (start, on the arc, end), right button.
- [x] Arrondir angle: box "Rayon pour arrondi angle / Entrer valeur en mm", 5 by default; OK, click one line, then the other.
- [ ] Perpendiculaire/droite, Angle/droites (mode ANGLE; no line obtained) (box "Angle/droites, Entrer valeur en degrés" per the strings)
- [x] Hachurer: box "Espacement et angle hachures" (+-90 degrés, 0.3-4.5 mm; Angle 45, Espacement 3.0), OK; second box "Angle et espacement grille" (-45, 3.0), OK; click a line of the outline; outline goes dotted, "Polygone" OK / cont; OK; click a line again: cross hatching in both directions. (Whether Annuler in box 2 gives single hatching: untried.)
- [x] Ligne de cote: mode AIDE MES; hold on the line, move, release, click. Earlier note: Two clicks on lines drew nothing; in the later 1.5E this is "hold on the line, move, release, click".
- [x] Mesures (dimension): box "limitation ligne de cote" Flèche / Tiret / Aucune; box "Chiffres après virgule" 0-3; click first line (goes dotted), second line (arrow line appears there), then click where the figure goes: "60" for two sides 60 mm apart.
- [x] Text (no menu): in EDIT mode put the cross-hair and type.

## Fenêtre (select first: hold left, drag right and down; dotted box, mode FENETRE)
- [x] Symétrie/verticale: preview in the box; left-click to fix, right to leave.
- [x] Rotation 90 degrés: turned and put at the top of the view, partly off it, not in place.
- [x] Effacer contenu, Zoom contenu, Rotation (en degrés), Etirer/comprimer, Distorsion, Symétrie/horizontale, Copier, Déplacer (see For the writer)

## Symboles
- [x] Sauvegarder symbole: window first, selector *.SYM; saved as NAME.sym.
- [x] Charger symbole: type NAME.SYM; the symbol appears in a dotted box low on the left (where it was stored relative to the origin); left-click fixes it. Moving the pointer alone did not move it (dragging untried).
- [ ] Effacer symbole, Renommer symbole, function keys f1-f5 ("Touches de fonctions pour symboles"; Etat > Touches de fonction)
The disk's symbol folders: ARCHITEC, ELECTRIC, ELECTRON, FLUSSDIA, ORGANIGR, TRACE (*.SYM).

## Image
- [x] Effacer image (asks first).
- [x] Sélectionner plan: "Choix des plans", Plan 1-10, each showing its file name; plan 1 had the loaded drawing. (Only looked at.)
- [x] Couleurs des plans: a number (1) per plan. (Only looked at.)
- [x] Coordonnées: "Type de la position" absolue / relative / distance.
- [x] Echelle: "Définir échelle 1:1 - 1:1000", "Echelle 1: 1". (Not changed.)
- [x] Quadrillage: "Echelle du quadrillage" 2, 4, 5, 8, 10, 16, Annuler. (No grid set.)
- [x] Dimensions : pouces/mm: toggles; status shows Inch/10.
- [ ] Zoom extrait, Déplacer, Zoom image complète, Rotation 90 degrés, Montrer plans, Inverser

## Menu 2 (seen as menus only unless ticked)
- [x] Imprimante > Début impression: "Démarrer imprimante / Arrêt avec touche" OK/Annuler; prints at once with the driver in GFADRAFT.INS (NEC_P6); a 3.5 cm hatched box gave 6970 bytes.
- [ ] Imprimante: Taille feuille (10-658 mm), Rotation 90, Offset XY (-99..99 mm), Densité, Montrer épaisseur, Couleurs des plans, Zoom contenu (0.25-9.99)
- [ ] Table trac.: same list without Densité. Début impression: "Démarrer table trac.", then "Interface" Centronics / RS 232 (HP 7475 driver). RS 232 chosen with Hatari --rs232-out: the file stayed empty (the README asks for XON/XOFF; Centronics untried, and would give the plot in the printer file)
- [ ] Définitions: Supprimer symboles (ticked), Texte, Lignes (ticked: what window operations act on), Couper, Extrait (ticked), Offset curseur (0.25), Curseur, Repères, Rotation / Symétrie / Zoom jeu de caractères, 2ième jeu de caractères
- [ ] Etat: Touches de fonction, Mémoire restante, Echelle, Jeu de caractères
- [ ] Fin: avec sauvegarde image / sans sauvegarde image

## Keys (from READ.ME on the disk)
Control-A to Control-N type characters 224-239; Control-Q puts two arrows on the last line. No desk accessories with windows. For a serial plotter choose XON/XOFF. A printer or plotter not in CONFIG.PRG's list can be described with a text editor after the EXEMPLE files in PRINTER\ and PLOTTER\.

## Programs on the disk
- [ ] CONFIG.PRG: "G F A - D R A F T Configuration", "Version 1.02"; menu bar TABLE TR., IMPRIMANTE, FIN (and a Fuji/Desk title); dialog words "Instal. Imprimante", "Instal. Table Tr.", "Annuler" (strings). Only the menu bar seen; it writes GFADRAFT.INS (not tried).
- [ ] CONVERT.PRG: title "CONVERT.PRG", opens a file selector on *.*; Return on an empty name went back to the desktop. Its strings mention "symbole", so it probably converts symbol files (guess, untried: give it a .SYM from a copy of a folder).
- MICA\ is a different program (MICA.PRG with its own READ.ME and data), not explored.
