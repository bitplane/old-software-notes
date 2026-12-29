# Sétra Piste 5 demo 5.05: what has been explored

## For the writer (after the second explore pass, 29 December 2026)

**Tried end to end:** plan axis -> .pis -> terrain from XYZ -> long profile -> levels into .pis -> typical
cross-section -> superelevation (automatic) -> project cross-sections -> exports DXF, TRF v3/v4, terrain profiles,
terrain points (all hold real data) -> long-profile drawing as print preview. .pis and .typ reopened after restart.

**Later (finish and write stages): Implantation tried; guide.md and review.md written; see the end of this file.**

**Open (not tried; take from the help and say so), most useful first:** Sorties > Edition (Imprimer, Composer: volumes
and tables), Implantation (Polygonale, Points en Avant, Tangentes), Dessin of plan / cross-sections / combined;
Importer (TRF, Tabulations, IGN); TPL/.seg; Gestion profils, Inverser, Projet > Terrain, Table de dévers,
Digitalisation, options; Modification, Interrogation, Déport d'axe, Volumes, Paramètres cubiques; semi-automatic
and manual superelevation, Vérifier, Ajuster.

**Traps found in pass 2:**
- Keep .PIS, .APL, .PEL together: opening a .PIS without its .APL gives a Visual Fortran run-time error
  ("severe (36): attempt to access non-existent record").
- Profile type editor > Imprimer crashed the program (page fault) in this setup, which has no printer (seen once).
- "Dessiner" with plotter dxf_ascii only showed a print preview (printer button greyed); no DXF file appeared.
  For a DXF use Fichier > Exporter > Fichier DXF.
- In the zone dialog of Calcul > Projet, Return presses Ok and closes the dialog: leave the line with Tab.

**Demo limits (help, "Les limites du module" of the plan; manual for the rest), demo / full:** points 64/512;
distances and bearings 32/256; transition tables 4/32; lines, circles, links 32/256; axes 4 (15 elements)/32 (122);
zones per axis 32/32; imposed profiles 224/224; tabulated profiles 50/9999; intersection points 100/100.
Long profile: points 64/512, axis 34/273 elements. TPL triangulation 1000/65000 points (manual).
Demo and full-version files are not compatible (manual). None of the limits was tested.

**Traps:** no Save command for .dap/.dpl (written as you work); Fichier > Importer > Tabulations asks for a NEW .pis
first and overwrites it; TAB ... PIS re-initialises the .pis (help), use TAB with "Avec mise à jour" to keep terrain;
element menus are greyed until points exist; names are 1-6 characters (help).

## Commands typed in the bottom line (plan module), from the help "Les opérateurs spécifiques"
- [x] POI point `POI P1 100 200` - [x] DRO line `DRO D1 P1 P2` - [x] DIS distance `DIS R1 250`
- [x] LIA link `LIA L1 D1 D2 LONG L60 R1 LONG L60` (clothoid-circle-clothoid)
- [x] AXE axis `AXE A1 P1 D1 L1 D2 P3 FIN` -> table, "LONGUEUR DE L'AXE 883.749" (axe.png)
- [x] ZON zone `ZON A1 0 50` - [x] TAB `TAB A1 PIS`: Save dialog "Nouveau projet Piste", confirm creation, box
  "Numéro du premier profil" + "Titre de l'étude" (default = full path of the file), then "Voulez-vous un profil à
  chaque point de tangence" Oui/Non; 23 profiles (tab3.png). Wrong name gives "E004 : Un des labels objets n'existe pas ou nom invalide".
- [ ] ? (file info), CER circle, DEP dependencies, DPA axis offset, EFE erase, FIN quit module, GIS bearing, HIS history,
  IMP print, INT intersections, INV reverse, LIR read command file, LIS list, MAN manual recalculation,
  ORI axis origin abscissa, PRO imposed abscissas, RAC transition table, REM comment, SOM circle from tangents.
- Keywords (help): AUTO, COVE, FIC, FIN, LOC, LONG, PARA, PIS, PRN, PRO, RIPA, SSYM, TOT, ZON. Formulas start with `=`.

## Commands, long-profile module
- [x] POI `POI P1 0 104` - [x] DRO `DRO D1 P1 P2` - [x] DIS `DIS R1 -3000` - [x] PAR `PAR PA1 D1 D2 R1`
- [x] AXE (no name) `AXE P1 D1 PA1 D2 P3 FIN` - [x] TAB (update): menu puts `TAB` in the line with buttons
  "<RC> Compléter", "Création PIS", "Locale"; <RC> opens "Ouvrir un projet Piste"; listing ends at profile 23, 107.099.
  Typing `TAB` straight after opening the module did nothing once (probably lost keystrokes).

## Menus: main window (main_f.png, main_o.png, sub2-5, subd1-2)
- Fichier: [x] Nouveau (Ctrl-N) [x] Ouvrir (Ctrl-O); Fond de plan > Ouvrir, Fermer, Info; Propriétés (greyed);
  Importer > Fichier TRF, Tabulations, [x] Semis de points, Semis IGN; Exporter > Fichier DXF, Fichier TRF,
  Profils Terrain, Points Terrain; Tracés en plan / Profils en long / Projets PISTE / Fonds de plan récents; Quitter (Ctrl-F4)
  - Semis de points (tried): choose the XYZ file, then name the new .SEM, confirm; report "546 points XYZ sauvegardés" with
    Copier, Imprimer, Aperçu, Sauvegarder, Ok.
- Affichage: Barres d'outils
- Outils: Gestion Profils, Inverser, Projet > Terrain, Table de dévers > (Nouvelle, Copier, Modifier, Effacer),
  Digitalisation > (Semis XYZ, Axe par profils, Profil géologique), Configuration des éditions / traceurs / plumes, Options
- ?: Aide, A propos ([x] A propos in the save test)

## Menus: Conception plane (plan_*.png, plan2_*.png)
- Fichier: Nouveau, Ouvrir, [x] Fermer, Fond de plan >, Propriétés, recent lists >, Quitter
- Edition: menu did not drop down (nothing seen)
- Affichage: Barres d'outils, Graduer, Panoramique, Zoom >, Calques, RAZ Console
- Eléments: Point, Gisement, Distance, Table de raccordement, Droite, Cercle, Liaison, Axe
- Modification: Effacer >, Inverser >, Renommer >, Modifier origine d'un axe
- Interrogation: Point, Gisement, Distance, Table de raccordement, Droite, Cercle, Liaison, Axe, Intersection,
  Point terrain, Cote terrain, Courbe de niveau, Distance Point Elément
- Calcul: Recalcul Auto (ticked), Intersection, Profils >, Tabulation >, Déport d'axe >, Implantation d'un cercle
- Outils: Historique des commandes, Liste des commandes, Lire un fichier de commandes, Commentaires, Dépendances,
  Impression d'éléments, Configuration des Editions / Traceurs / plumes, Options
- Right-hand buttons: Eléments, Modification, Calcul, Outils. Toolbar ?PT ?G ?D RAC ?DRO CER ?LIA ?AXE INT PTN CTN CDN ?DPE.

## Menus: Conception longitudinale (lg_*.png)
- Affichage: Barres d'outils, Graduer, Plan comparaison >, Panoramique, Zoom >, Calques, RAZ Console
- Eléments: Point, Distance, Pente %, Droite, Parabole, Axe
- Modification: Effacer >, Inverser >, Renommer >, Modifier origine
- Interrogation: Point, Distance, Pente %, Droite, Parabole, Axe, Profil Terrain, Dist. 2 Points
- Calcul: Recalcul Auto, Profils >, Tabulation > (Locale, Avec création de profils, [x] Avec mise à jour), Déport d'axe >,
  Param. cubique, Volumes >, Abscisses à une cote donnée
- Status: "Fonctionnement en MODE AUTOMATIQUE"; scale Es/Ez = 0.10; pointer S= and Z=.

## Menus: Conception transversale (tr_*.png)
- Opening shows "Informations sur le fichier Piste": Axe en plan, Profil en long, Tabulation, Terrain, Dévers, Projet,
  Perspectives (missing ones red), buttons Analyse, Ok.
- Fichier: ... Propriétés, Exporter >
- Edition: Couper, Copier, Coller, Supprimer, Sélectionner tout, Précédent (PGUP), Suivant (PGDN), Défilement, Aller à >
- Affichage: Tracé en plan, Profil en long, Profils en travers, Perspectives, Barres d'outils, Graduer, Plan comparaison >,
  Début >, Panoramique, Zoom >, Disposition des perspectives >, Calques
- Modification: Point >, Segment >, Fossé Gauche, Fossé Droit, Ligne active, Groupe actif, Profils
- Interrogation: Graphique, Point, Point Terrain, Cote Terrain, Distance, Distance Point Axe, Surface, Renf. min/max,
  Profil, Courbe de niveau, Couche géologique, Fossé Gauche, Fossé Droit
- Calcul: [x] Terrain (opens the terrain module), Dévers, Projet, Perspectives
- Sorties: Edition >, Implantation >, Dessin >
- Outils: Configuration des éditions / traceurs / plumes, Options

## Terrain module, "EDITION DES PROFILS TERRAIN" (te_*.png, interp.png, int3.png, int4.png)
Table ST / ZT / C left and right of the axis, "Commande" line; buttons Valider, Annuler, Fermer. Status line:
"<Double-clic> Saisir ; <Ctrl><Suppr> Effacer le point ; <Ctrl><Espace> Chaussée existante".
- Fichier: Nouveau, Ouvrir, Fermer, Enregistrer, Sauver >, Restaurer >, Importer >, recent lists, Quitter
- Affichage: Barres d'outils, Graduer, Plan comparaison, Panoramique, Zoom, Mode graphique (F5)
- Modification: Point >, Segment >, Supprimer le point, RAZ du profil, Dupliquer >, Chaussée existante
- Interrogation: Point, Distance, Surface
- Outils: Interpoler > ([x] Semis Piste, Entre profils, Semis TPL), Prolonger, Terre végétale, Digitaliser, configurations, Options
  - Semis Piste (tried): pick .SEM; box: Abscisse de début 0, de fin 883.74, Décalage X/Y 0, Distance de recherche 54,
    Distance maximale à gauche 50, à droite 50, Nombre de points par profil 40; report "Profil N° 1 S= 0.00 7 points terrain" ...
    "Interpolation terminée". The profile then shows in Conception transversale (status "Dévers gauche=2.50 % ...").
- [ ] Importer > Semis XYZ, Profils, Géologie, Semis IGN (formats in the help).

## Profils type (.typ) (typ4.png, pf.png, remblai.png, assise.png)
- [x] Ctrl-N > Profils Type: name the file, "Gestion du fichier": name field, Créer, Modifier, Effacer, Fermer;
  Créer asks Nouveau / Copié / Interpolé. Editor buttons: Plate-forme, Déblai, Remblai, Assise, Forme, Base,
  Récup. Chaussée, Dévers, Imprimer, Dessiner, Fermer. <Return> switches Déblai/Remblai view. Fermer asks
  "Voulez-vous sauvegarder les modifications?".
- [x] Plate-forme: rotation point S, H, IJ (Jointif/Disjoint); Chaussée L, D; Terre-plein central (greyed);
  4 Accotement rows H, L, P, E, IP (Constante...); Insérer, Effacer, Visualiser, Ok, Annuler.
- [x] Déblai (12 rows H L P E), [x] Remblai (8 rows + "Fossé de pied de remblai" L P, P1 L0 P2, H1 H2, L P)
- [x] Assise: E under carriageway (P, SG, SD, ID greyed), under shoulder and T.P.C.
- [ ] Forme, Base, Récup. Chaussée, Dévers, Imprimer, Dessiner, copy and interpolate.

## Import and export formats (help, not tried except XYZ)
- XYZ: one point per line, X Y Z with decimal points; integers and words ignored.
- Terrain profiles: header `n s.` (or with x y zp g), then `offset level [C]` pairs, offsets negative left; max 40 points.
- Tabulation: same block form, creates the .pis.
- DXF export: first/last profile, line resolution, slope-symbol spacing, text height, 2D or 3D, ASCII or binary, layers
  per entity (Fichier > Exporter > Fichier DXF, needs project profiles).

## Second pass: what was done (screenshots in shots/)
- [x] Ctrl-O > Profils Type after restart: list "T1", Modifier opens the editor as saved; status "Dévers= -2.50%" (typ_re.png)
- [x] Profile editor Dévers... opens a box "Saisie d'un dévers" (left with Escape). [ ] Forme, Récup. Chaussée, Dessiner
- [x] Calcul > Dévers (dev1.png): "EDITION DES POINTS DE CHANGEMENTS DE DEVERS"; menus Fichier (Sauver, Restaurer),
  Modification (Supprimer Ctrl-DEL, RAZ, Dévers unique), Calculer (Recherche semi-automatique, Recherche auto.,
  Calculer, Vérifier, Ajuster)
- [x] Calculer > Recherche auto: box "Choisir une table de dévers" (ICTAAL L1.. , R60/R80 2, 3, 2x2 voies, T80, T100,
  Relief difficile), then "Longueur de clothoïde" / "Longueur minimum". R80 2 voies, clothoid: 8 points at 0.00,
  266.21, 298.79, 326.21, 462.56, 489.99, 522.56, 883.75; 6.71 % on the curve (dev4.png)
- [x] Save icon: file dialog, confirm creation -> .DVT. [x] Calculer: per-profile listing ending "Dévers stockés par
  zones" (dev7.png); every listing window has Copier, Imprimer, Aperçu, Sauvegarder (text file, tried), Ok
- [x] Calcul > Projet: asks for the .typ, dialog "Construction des profils" (columns "s/n Début PTG PTD s/n Fin PTG PTD",
  "Lignes à construire" 4, Calculer la zone, Calculer tout, Optimisation, Visu. interactive, Profils type, Sauver ->
  .PRO). Zone "0. T1 883.749" -> "Zone N° 1 : 0 erreur(s)" (p7.png). Calculer tout: each profile "calculé avec solution
  de secours / Projet : Talus tronqué à gauche et à droite" (p8.png); view p10.png. [ ] Optimisation, Visu. interactive
- [x] Fichier > Exporter > DXF (f2.png, e1.png): dialog "Transfert au format DXF": first/last profile 1/23, line
  resolution 4, slope-symbol step 10, text height 1, line type Continuous, ASCII/Binaire, 2D (3D greyed), checkboxes per
  layer, Calques button. Report lists the layers, "Transfert DXF terminé" (e4.png)
- [x] Exporter > TRF: name, then "Format du fichier TRF" Version 3 / Version 4; report: 23 tabulation, 23 terrain,
  5 plan elements, 3 profile elements, 23 project, 23 subbase, 7 superelevation zones (e7.png)
- [x] Exporter > Profils Terrain: "167 points écrits" (e9.png). [x] Points Terrain: "183 points écrits"
- [x] Sorties menu: Edition > (Imprimer, Composer); Implantation > (Polygonale, Points en Avant, Tangentes) (so4.png);
  Dessin > (Tracé en Plan, Profil en Long, Profils en Travers, Perspectives greyed, Tracé combiné) (so3.png)
- [x] Dessin > Profil en Long (d1.png): section 1-23, scales S 1000 Z 100, sheet 0.297 x 0.21, plotter dxf_ascii,
  Dessiner greyed until "Pag. auto" (d2.png: 5 sheets, PC 101) is confirmed; preview "Planche numéro 1 sur 5",
  footer "LICENCE LIMITEE" (d3.png); writes .DES

## Finish stage (29 December 2026)
- [x] pairs/plan2 reopened from its 3 files alone: P4 shown (v1.png). types.typ = projet/types.typ (same bytes).
- [x] Sorties > Edition > Imprimer: box "Edition" (Tableau / Colonnes / Imprimer): AXE EN PLAN, PROFIL EN LONG,
  PROFILS TERRAIN NATUREL, PROFILS PROJET, PERSPECTIVES (greyed), LIGNE DEPORTEE, TABULATION, VOLUMES TERRASSEMENT,
  VOLUMES CHAUSSEE, SURFACES, SECTIONS, CUBATURES GEOLOGIQUES, SECTIONS GEOLOGIQUES, EMPRISES; buttons Tout, Par défaut,
  Désélectionner, Editer, Ok, Annuler. Editer -> "Options d'impression": Section, Surlargeur chaussée, Surlargeur emprise,
  Valeurs angulaires (Gisement), Calcul des cubatures (Méthode de GULDEN), Aperçu, Imprimer, Exporter (greyed if more
  than one table ticked), Annuler. Aperçu and Exporter CRASH the program here (page fault; Exporter tried with
  VOLUMES TERRASSEMENT alone and TABULATION alone). No printer in this setup.
- [ ] Sorties > Edition > Composer: not opened.
- [x] Sorties > Implantation > Points en Avant: box (profil début 1, fin 23, Distance de visibilité 200, Pas
  d'avancement 1, Point d'axe décalé Non, Référence des gisements "Profil de référence", Points sur le profil "Aucun").
  Listing per station pair; Sauvegarder -> text. (i1.png, i2.png)
- [x] Tangentes: box (début, fin, Distance maximale à l'axe 10, décalé, points); listing "TANGENTE N° 1 X0 Y0 X1 Y1 LONG
  GIS DEV" then N°, ABSCISSE, DIS AXE, X, Y, DISTANCE, DX, DY. (i4.png)
- [x] Polygonale: box as above with Référence "Second pôle"; Ok greyed until Pôles... -> "Gestion des pôles" (Créer,
  Effacer, Insérer, Modifier, Lire, Imprimer, Ok, Annuler); Lire reads "B1 200.0 250.0" lines. Listing works.
  (i6.png, i7.png, implant_poly.png). A .IMP file (binary) appears beside the .PIS.
- [ ] Not reached (call limit): other imports (TRF, Tabulations, IGN, terrain Importer), drawings Tracé en Plan /
  Profils en Travers / Tracé combiné, TPL/.seg.

## Write stage
- guide.md written; its walkthrough run end to end (C:\essais\walk: 14 profiles, 407.331 m), quit and reopened.
