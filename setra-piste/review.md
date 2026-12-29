# For the reviewer (Sétra Piste 5 demo 5.05)

## Tried in the program
Plan commands POI DRO DIS LIA AXE ZON TAB; long profile POI DIS DRO PAR AXE TAB; XYZ import and Semis Piste
interpolation; typical section (Plate-forme, Déblai, Remblai, Assise); superelevation (Recherche auto, Calculer);
project sections (Calculer tout); exports DXF, TRF 3/4, terrain profiles and points; long-profile drawing preview;
Implantation (all three); save/quit/reopen of .dap, .PIS, .typ.
The guide's walkthrough was followed from start to finish in a fresh folder, then quit and reopened: it works and its
numbers (407.331 m, 14 sections, 8 change points, 7 %, 7 zones) are what the program showed.

## Only from the manual / help (marked "(help)" in the guide)
Most command forms beyond those above; TPL module; perspectives; section editing; listings formats and Composer;
TRF, Tabulations and IGN import; terrain Profils format, Sauver/Restaurer; other plotters; file-version conversion.

## Not tried
TRF / Tabulations / IGN import; terrain module Importer; drawings Tracé en Plan, Profils en Travers, Tracé combiné;
TPL/.seg; Sorties > Edition > Composer; Gestion profils, Inverser, Projet > Terrain, Table de dévers, Digitalisation;
semi-automatic superelevation, Vérifier, Ajuster; Optimisation, Visu. interactive; demo limits.

## Seen only once
- Aperçu (once) and Exporter (twice: two different tables) in Sorties > Edition > Options d'impression crash (no printer).
- Imprimer in the profile type editor crashed (once). Missing .APL gives Fortran error 36 (once).
- The .IMP file, and the Polygonale pole file read with Lire.

## Worth retrying
Printing and Edition with a printer set up in Wine; DXF drawings with dxf_binaire or a PS "plotter"; why every
section reports "Talus tronqué" although the slopes reach the ground (the guide says only what was seen).
