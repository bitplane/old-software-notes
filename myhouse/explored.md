# myHouse 9.0 demo (French menus): explored list

## For the writer
(29 Dec, second session.) The guide is written: ../guide.md. What was and was not tried: review.md.
**Tried:** walls (rectangle, simple), window, door, manual dimensions, area, primitives, text, column, stairs, roof, furniture, filled rectangle, select/delete/undo, new house, open sample, DXF import, bill of materials (writes .xls!), 3D outside view (works with UseEGL=N), 3D options tabs, ray trace / colour / background / camera boxes, Paramètres 3D, Placer caméra, Créer film (refused), storeys box and new-storey box, layers, wall properties, right-click menu, keyboard mode, option boxes (snap, grid, units, colour, texture, rotation, recent), defaults submenu, Modeler and stair designer opening, About, Quit, Save as.
**Only from the program's help:** polygon and curved walls, Edition > Mur commands, slab holes, chimney, dormer, superstructure, railing, landing, bitmap and photo objects, inside view, film playing, terrain modeller, automatic roof, printing, export.
**Open:** automatic dimension (prompts only, never completed, two sessions), inside view (camera prompt, no view after two clicks), a slab seen in the plan, terrain modeller (its button did nothing on an empty plan).
**Traps found now (correct the older text below):** Esc does not leave keyboard mode (click its button again); Quit and Alt+F4 ask nothing; DXF: scale preset 0.1 (type 1 for cm), click to place (Esc cancels), mirrored in y, CIRCLE and POLYLINE lost, ARC wrong, TEXT crashes even with STYLE.

### Start and first screen
Trial notice (English): "Welcome to this trialware edition of myHouse. This version is timed to run for 30 days, after which time it will expire. You can purchase the full version online at any time. Click Buy now or contact our distributors for localized versions." Bar "30 days left"; buttons "Buy now", "Continue". Then a start box: "Nouveau projet.", "Ouvrir le projet dernier." (list, "Montrer le chemin complet"), "Ouvrir projet.", "Quitter", "?".

### Screen (1024x768, maximised)
Menu bar y=40: Fichier 26, Edition 75, Conception 133, Affichage 200, Options 259, 3D 313, Outils 347, Fenêtre 393, Aide 423 (x).
Toolbar 1 (y=66): new 29, open 59, save 88, print, preview, undo 206, redo 235, cut, copy, paste, ..., storey 485, layers 514, storey layers 543, zoom buttons 585-701, Modeler 747, terrain 776, stair designer 805.
Toolbar 2 (y=98): select 29, wall 71, column 100, window 129, door 158, slab 187, roof 216, stairs 245, symbols 274, railing 303, dimension 333, pencil (primitives) 362.
Toolbar 3 (y=130): outside view 29, inside view 59, film 88. Help "?" (29,162).
A **second, context toolbar stands at the left edge** and changes with the tool. Bottom: storey tabs (NIVEAU-0, "+"), wall height box (300.00), coordinate line "dx: dy: a: d: [cm] [45.00°]", prompt line. Library palettes float at the right.
Units cm; dimensions and areas are shown in m and m². At the default zoom 1 pixel is about 4 cm.

### How each tool is used (exact order of clicks)
Right-click opens a menu (Annuler, Sélectionner suivant, Éléments éligibles, Désélectionner, Mettre á l'avant, Mettre a l'arriere, Copier, Couper, Coller, Supprimer, Propriétés...; spelt so); Annuler or Esc ends a tool. Tools repeat until ended.
- **Wall, rectangle:** Conception > Mur > Rectangle; click one corner; click opposite corner. Four joined walls. (shots/window-door.png)
- **Wall, single:** Conception > Mur > Simple; click start; click end.
- **Window:** Conception > Fenêtre; prompt "Sélectionnez un mur [Enter, Esc]"; click the wall; prompt "Positionnez la fenêtre [Enter, Esc, x, y]", a yellow tip gives d1/d2 (distances to the wall ends); click again. Palette "Window1": Largeur 60.00, Hauteur 60.00, Hauteur d'appui 90.00 (label cut off), Échanger des rebords, Rebord A, Rebord B, Par défaut, Aide.
- **Door:** Conception > Porte; click the wall; click the position. Palette "Door": Largeur 150.00, Hauteur 300.00, Tr.vert. 0.00, Seuil (threshold), Par défaut, Aide; another door type showed 100/210. The left toolbar sets swing and side (as Edition > Porte).
- **Dimension, horizontal:** Conception > Lignes de cotation > Manuelle > Horizontale; click first point; click second ("Second point [...]"); move away, click ("Enter position [...]"). Then "Premier point" again. Verticale the same. Result e.g. "8.18".
- **Dimension, automatic (Partout):** prompt "Select the wall(s) or enter the start pont in an empty area [Enter, Esc, x, y, a, d]" (typo is the program's); after Enter "Sélectionnez le(s) mur(s)". No line finished: open. Help: pick wall, click one end, drag parallel, click.
- **Area:** Conception > Lignes de cotation > Mesure de surface > Dalle automatique; "Click in an area bounded by walls [Shift/Ctrl, Enter, Esc, x, y, a, d]"; click inside a room; dialog "Paramètres des terrains mesurés", tabs Texte, Aire: Texte, Aire (95.85 m²), Surépaisseur, Commentaire, font sizes 45/30/30/30, Nouvelle ligne, "Afficher le commentaire au point de référence", Ordre, Angle 0.00 [°]; buttons OK, Annuler, Aide, Par défaut. OK: the room is tinted and labelled.
- **Line:** Conception > Primitives > Ligne; click start, click end ("Premier point [Shift/Ctrl, Enter, Esc, x, y, a, d]").
- **Rectangle:** Primitives > Rectangle; two opposite corners.
- **Polyline:** Primitives > Polyligne; click each point ("Choisir le point suivant"); right-click > Annuler or Esc ends; drawn segments stay.
- **Circle:** Primitives > Cercle > Origine et rayon; "Enter center point"; click centre; click a point on the circle.
- **Arc:** Primitives > Arc > Origine et rayon; click centre; click start; click end.
- **Text:** Conception > Texte; click the place; window "Editeur de texte": Hauteur 30.00, line spacing 30.00, cut, copy, paste, font, four direction arrows, three alignments, colour; OK, Annuler, Aide, Par défaut. Type, OK. (In Wine the editor sometimes opened hidden behind the main window.)
- **Column:** Conception > Colonne > Rectangle; "Positionnez la colonne [Enter, Esc, x, y, a, d, +, -]"; click. +/- turn it.
- **Stairs:** Conception > Escalier > Marches; click to place; then "Positionnez la main courante [Enter, Esc, x, y, a, d, +, -]" (handrail); right-click/Esc to end.
- **Roof:** Conception > Toit > Toit; palette "Roof": pick shape; Dim-x 2031.75, Dim-y 1531.75, Dim-z 250.00, Tr.vert. 300.00, Proportional; "Positionnez le symbole"; click. Left toolbar: roof, chimney, dormer, superstructure, automatic roof.
- **Furniture:** Conception > Symbole > Meuble; palette "Furniture": click a thumbnail (bed: Dim-x 146, Dim-y 207, Dim-z 73, Tr.vert. 0); move, click to place. Other palettes by the left toolbar.
- **Filled area:** Conception > Terrain rempli > Rectangulaire; two corners. Blue hatched patch.
- **Select:** arrow button (29,98), click an object; "Select object(s) or a command [Enter, Shift+Enter, Ctrl+Enter, Ctrl+a, Space, Shift+Space]". Ctrl+A all, Del deletes (no question asked), Alt+Backspace undoes. **Ctrl+Z is not undo** (it is "Vue complète"), Ctrl+S is "Désélectionner tout", not save. Ctrl+E Zoom complet, Ctrl+D Zoom par défaut.
- **New:** Fichier > Nouveau..., box "Nouveau...": "Niveau" (another storey) or "Maison" (new house), OK. No "save changes?" question was seen with Maison.
- **Open:** Fichier > Ouvrir... (74,86), type the full path, Enter. HOUSE2.MYH shows storey tabs F-0..F-3, rooms labelled "BAD 5.10 m²", "EINLIEGER 32.62 m²" (shots/sample-house2.png). Samples in `project\`: HOUSE1-7, INSIDE, LAMP, STAIR1-3 .MYH.
- **Import DXF:** Fichier > Importer... opens "Import" with "DOS file (*.g2d)" preselected; type the .dxf path, Enter. Dialog "Paramètres d'échelle DXF": Délaisser les couleurs, "Dimension importée: W x H [m]", "Echelle (les coordonnées et les dimensions seront multipliées par ce...)" 0.1000000000, OK, Annuler, Aide. It opens greyed: press Enter or click once and wait until the size appears, then OK; then **click in the plan to place** the outline that follows the cursor. See ../testdata/README.md.
- **3D:** toolbar (29,130) or 3D > Vue externe. "Progres 3D" bar, window "3D Vue (1)" with its own toolbar (shots/3d-view-black.png). Under Wine it stayed white above / black below in all modes tried: **describe 3D from myh3d.chm**. Its options button (about 600,43) opens "Options", tabs: Général, Parametres de l'éclairage, OpenGL mode teint, Lignes de contour, Élimination des lignes cachées, Raytracing, Ligne de contour (OpenGL), DirectX teint, DirectX Lignes de contour; Appliquer, OK, Annuler, Aide, Ouvrir, Enregistrez sous.. (shots/3d-options.png).

### Traps
- Save, Save as and Export do not work in the demo; work is lost on closing.
- Menus and prompts are a mix of French and English.
- A DXF with TEXT crashes with "Access violation at address 008B81D4 in module 'myhouse.exe'. Read of address 0000004B."
- The help's notes (not tried): x or y keys type a coordinate while placing; F3 changes the step (45°/5°); F4 sets the origin; F5 absolute/relative origin; numeric +/- rotate symbols; Tab cycles overlapping objects; double-click edits an object.

## Menus: the checklist
French names exactly as shown; English meaning after the dash. `[x]` tried, `[h]` from the help only, `[ ]` open.
Submenus marked ▸. Read off the screen (the exe's resources are packed, so no menu file to read).

### Fichier (File)
- [x] Nouveau... (New) - [x] Ouvrir... Ctrl+F3 (Open) - [x] Fermer (Close)
- [x] Enregistrer... Ctrl+F2 (Save; greyed on a new project) - [x] Enregistrer sous... Shift+Ctrl+F2 (Save as; refused "Version démo!")
- [ ] Imprimer... / Paramètres imprimante... / Aperçu d'impression... Ctrl+P (Print, printer setup, preview; all greyed here)
- [x] Exporter... (refused "Version démo!") - [x] Importer... - [x] Nomenclature... (bill of materials)
- [ ] Fichiers derniers ▸ (recent files) - [x] Quitter Alt+F4 (Quit)

### Edition (Edit)
- [x] Récupérer Alt+BkSp (undo) - [ ] Regroduire Shift+Alt+BkSp (redo; spelt so on screen) - [x] Couper Ctrl+X - [x] Copier Ctrl+C - [x] Coller Ctrl+V - [x] Supprimer Del
- [x] Sélectionner tout Ctrl+A - [ ] Sélectionner suivant Ctrl+N - [ ] Désélectionner tout Ctrl+S
- [ ] Mur ▸ Confondre les murs intersécants (merge crossing walls) · Désunir les murs (disjoin) · Couper (cut) · Créer depuis ligne ou courbe (make from line or curve)
- [ ] Fenêtre ▸ (window) Baie sur le coté droit (opens to the right) · Set frame position : cava left (English left in) · Coté droite de mur · Coté gauche de mur · Axe de mur (frame on right side / left side / axis of wall) · Jour (bare opening) · Miroiter par l'axe de cotation(3D) · Miroiter par l'axe de mur(3D) (mirror)
- [ ] Porte ▸ (door) Porte à battant unique (single swing) · Porte à double battant à sens unique · Porte à double battant bidirectionnelle · Porte en accordéon (folding) · Porte coulissante (sliding) · Porte à double battant · Baie sur le coté droit · Baie sur le coté gauche · Coté droite de mur · Coté gauche de mur · Axe de mur · Jour · Miroiter par l'axe de cotation(2D) · Miroiter par l'axe de mur(2D) · Miroiter par l'axe de cotation(3D) · Miroiter par l'axe de mur(3D)
- [ ] Refresh room shaped object areas (English left in)

### Conception (Design)
- [x] Sélectionner - [x] Mode de clavier (keyboard mode; greyed until a tool is active)
- [x] Mur ▸ (wall) Simple · Rectangle · Polygone · Courbé
- [x] Colonne ▸ (column) Rectangle · Cercle · Polygone
- [x] Fenêtre (window) - [x] Porte (door)
- [ ] Dalle ▸ (slab) Supérieur ▸ (ceiling side) · Arbitraire ▸ · Antérieur ▸; each: Polygonal · Rectangulaire ▸ · Polygon regulaire dans un cercle ▸ · Dalle automatique
- [ ] Percée de dalle ▸ (hole in slab) Polygonal · Rectangulaire ▸ (Arbitraire, Orthogonal) · Polygon regulaire dans un cercle ▸ (Origine et rayon, 3 points) · Dalle automatique
- [ ] Symbole ▸ Salle de bain (bathroom) · Meuble (furniture) · Cuisine · Jardin · Standard · Electronic · an unnamed last entry with only a red icon
- [ ] Bibliothèque de photos ▸ Photo library
- [x] Escalier ▸ (stairs) Marches (flight) · Palier (landing) · Garde-corps (railing)
- [ ] Garde-corps (railing)
- [x] Toit ▸ (roof) Toit · Cheminée (chimney) · Lucarne (dormer) · Superstructure
- [x] Primitives ▸ Ligne · Rectangle · Polyligne · Cercle ▸ (Origine et rayon, 3 points) · Arc ▸ (Origine et rayon, 3 points) · Main levée (freehand)
- [x] Texte - [x] Terrain rempli ▸ (filled area) Polygonal · Rectangulaire · Cercle ▸ (Origine et rayon, 3 points) · Dalle automatique
- [ ] Bitmap object
- [x] Lignes de cotation ▸ (dimensions) Automatique ▸ (Partout = everywhere, Détaillée, Bords d'aperture = opening edges, Axe d'aperture = opening axes, Intérieur) · Manuelle ▸ (Horizontale, Verticale, Arbitraire) · Mesure de surface ▸ (area: Polygonal, Rectangulaire ▸, Polygon regulaire dans un cercle ▸, Dalle automatique)

### Affichage (View)
- [x] Niveau... (storeys) - [x] Folia... Ctrl+F (layers) - [x] Folias des étages... Shift+F (layers of other storeys) - [ ] Grille Ctrl+G ✓ - [ ] Coordonnées de souris ✓ (mouse coordinates) - [ ] Systeme de coordonnées ✓
- [ ] Barre d'outils ▸ Fichier · Edition · Conception · Affichage · 3D · Outils · Aide (all ✓) · Personnaliser...
- [ ] Zoomer aprés chargement ✓ (zoom after loading) - [ ] Zoom + Ctrl+KP_Add - [ ] Zoom - Ctrl+KP_Subtract - [ ] Zoom de fenêtre Ctrl+W - [ ] Zoom complet Ctrl+E - [ ] Zoom précédent Ctrl+L - [ ] Zoom par défaut Ctrl+D - [ ] Définir zoom de fenêtre... - [ ] Vue complète Ctrl+Z - [ ] Réafficher F6

### Options
- [x] Valeurs par défaut ▸ (defaults) Mur... · Toit... · Colonne ▸ · Dalle ▸ · Rafrachir le terrain de forme d'une piece... (spelt so) · Escalier ▸ · Symbole photo... · Parametres de cotation ▸ · Caméra ▸ · Dessin de lignes... · Paramètres de remplissage... · Enregistrer les valeurs de défaut · Charger des valeur de défaut · Restaurer les parametres par défaut. · Restaurer la position des dialogues flottants
- [ ] Générer des murs par des lignes ▸ Dessiner murs et garder lignes (draw walls and keep lines)
- [ ] Ortho - [ ] Extension de frontière (boundary extension) - [x] Raccord... (snap) - [x] Changer la grille... - [x] Changer les unités... - [x] Changer couleur de sélection... - [x] Choix de texture... - [x] Paramètres de rotation... - [x] Fichiers derniers...

### 3D
- [x] Vue externe - [ ] Vue interne - [ ] Voir film - [x] Placer caméra - [ ] Placer caméra QT - [ ] Placer passage QT - [x] Créer film... - [x] Paramètres 3D...

### Outils (Tools)
- [x] Modeler - [ ] Modeleur de terrain - [x] Modeleur d'escalier - [ ] Modeleur de toit automatique ▸ (Polygonal) · (Dalle automatique)

### Fenêtre (Window)
- [ ] Cascade Shift+F5 - [ ] Vis-à-vis Shift+F4 (tile) - [ ] Maximiser - [ ] Fermer - [ ] the list of open storey windows (NIVEAU-0)

### Aide (Help)
- [ ] Index d'aide - [ ] ORDER... - [x] A propos...

Partial marks above: of Mur only Simple and Rectangle; of Colonne and Escalier only the first item; of Toit only Toit; of Primitives not Main levee; of Terrain rempli only Rectangulaire; of Lignes de cotation only Horizontale, Verticale and area by Dalle automatique; of Nouveau only Maison.

Seen late in this run: several copies of the program were running at once (restarts had not ended the earlier one), and the symbol palette showed black in the later screenshots. Do not take the black palette as program behaviour.

Second session, screenshots in shots/: 3d-*.png, storeys-layers, level-and-context-menu, wall-props-keyboard-mode, walk-*. [x] above marks a command opened or completed as review.md says.
